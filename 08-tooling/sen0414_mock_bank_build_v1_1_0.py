#!/usr/bin/env python3
"""Builds the bank of the SEN0414 mock-final page and proves it before anything is published.

  python3 -I -B sen0414_mock_bank_build_v1_0_0.py --items <authored items json> --materials <03-materials folder>
          --chapters 1,2,3,4,6,7,8,9,10,11,25 --out <bank json> [--guard <private pool json> ...] [--limit 0.5]

What it does, in this order; exit 0 only if every check passes:
  1. Authored items. A choice item with a "run" entry is run in a fresh folder holding its starting files; its keyed option must equal
     the program's output. A gap item is run with every way of placing the bank entries into its gaps; exactly one placement, the keyed
     one, may print the expected output. A code-ordering item is run in every order of its lines; exactly one order may print the expected output.
  2. Chapter questions. The question bank of the newest page of each chosen chapter is read; recall-only items (level Remember) and items about
     the book or the chapter itself are left out, because the course's exams test neither.
  3. Guard. Every item is measured against every item of each private pool given with --guard (the final, the resit) by the text of its stem
     and its code; a similarity at or above --limit refuses the bank. The pools are only read; nothing of them is written anywhere.
  4. Writes the bank: one JSON with the authored items and the chapter questions, each with its chapters.
  5. With --template, --blueprint, --reference, --page and --page-version: writes the page, the template with the bank, the blueprint and the
     reference embedded, and the page's own version written into the page where the template marks it (1.1.0: before, the bank carried a
     fixed "1.0.0" whatever the page's version).
Generic: any course whose pages carry a qbank block and whose items follow this format can use it with its own arguments."""
__version__ = "1.1.0"
import argparse, difflib, glob, itertools, json, os, re, subprocess, sys, tempfile

def newest_page(materials, ch):
    pages = glob.glob(os.path.join(materials, "ch%02d" % ch, "page", "*.html"))
    def key(p):
        return [int(x) for x in re.findall(r"\d+", p.rsplit("_v", 1)[-1])]
    return sorted(pages, key=key)[-1] if pages else None

def run(code, files, timeout=20):
    with tempfile.TemporaryDirectory() as d:
        for name, text in (files or {}).items():
            path = os.path.join(d, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        try:
            r = subprocess.run([sys.executable, "-I", "-B", "-c", code], cwd=d, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return None
        if r.returncode != 0:
            return None
        return "\n".join(line.rstrip() for line in r.stdout.strip().splitlines())

def fill(code, words):
    for i, w in enumerate(words, 1):
        code = code.replace("[[%d]]" % i, w)
    return code

def check_item(it):
    bad = []
    files = (it.get("run") or {}).get("files")
    if it["type"] == "mcq" and "run" in it:
        out = run(it["code"], files)
        if out != it["options"][it["answer"]]:
            bad.append("%s: prints %r, keyed option is %r" % (it["id"], out, it["options"][it["answer"]]))
        for k, o in enumerate(it["options"]):
            if k != it["answer"] and o == out:
                bad.append("%s: option %d equals the output too" % (it["id"], k))
    elif it["type"] == "blank":
        n = len(it["answer"])
        hits = []
        for perm in itertools.permutations(range(len(it["bank"])), n):
            out = run(fill(it["code"], [it["bank"][i] for i in perm]), files)
            if out == it["expect"]:
                hits.append(list(perm))
        if hits != [it["answer"]]:
            bad.append("%s: placements giving the expected output %s, keyed %s" % (it["id"], hits, it["answer"]))
    elif it["type"] == "order" and it.get("code_order"):
        hits = []
        for perm in itertools.permutations(range(len(it["steps"]))):
            out = run("\n".join(it["steps"][i] for i in perm), files)
            if out == it["expect"]:
                hits.append(list(perm))
        if hits != [list(range(len(it["steps"])))]:
            bad.append("%s: orders giving the expected output %s" % (it["id"], hits))
    return bad

META = re.compile(r"\b(chapter|book|edition|author|practice question|practice project)s?\b", re.I)

def chapter_items(materials, chapters):
    out = []
    for ch in chapters:
        p = newest_page(materials, ch)
        if not p:
            continue
        t = open(p, encoding="utf-8").read()
        m = re.search(r'<script[^>]*id="qbank"[^>]*>(.*?)</script>', t, re.S)
        for k, b in enumerate(json.loads(m.group(1)) if m else []):
            text = " ".join([b.get("q", "")] + list(b.get("options", [])) + [b.get("why", "")])
            if b.get("level") == "Remember" or META.search(text):
                continue
            out.append({"id": "B%02d-%03d" % (ch, k), "type": "mcq", "ch": [ch], "level": b.get("level"), "stem": b["q"],
                        "code": b.get("code", ""), "options": b["options"], "answer": b["answer"], "why": b.get("why", ""),
                        "source": os.path.basename(p)})
    return out

def text_of(it):
    parts = [it.get("stem", ""), it.get("code", ""), it.get("text", "")]
    parts += it.get("premises", []) + it.get("steps", [])
    parts += it.get("listing") or []
    if isinstance(it.get("options_or_blanks"), list):
        parts += [str(x) for x in it["options_or_blanks"]]
    return re.sub(r"\s+", " ", " ".join(parts).lower()).strip()

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--items", required=True); a.add_argument("--materials", required=True)
    a.add_argument("--chapters", required=True); a.add_argument("--out", required=True)
    a.add_argument("--guard", action="append", default=[]); a.add_argument("--limit", type=float, default=0.5)
    a.add_argument("--template"); a.add_argument("--blueprint"); a.add_argument("--reference"); a.add_argument("--page"); a.add_argument("--page-version")
    o = a.parse_args()
    chapters = [int(x) for x in o.chapters.split(",")]
    authored = json.load(open(o.items, encoding="utf-8"))
    bad = []
    for it in authored["items"]:
        bad += check_item(it)
    bank = chapter_items(o.materials, chapters)
    guard = []
    for g in o.guard:
        d = json.load(open(g, encoding="utf-8"))
        for s in d.get("sets", [{"items": d}]):
            guard += s["items"]
    worst = (0.0, "", "")
    for it in authored["items"] + bank:
        t = text_of(it)
        for f in guard:
            r = difflib.SequenceMatcher(None, t, text_of(f)).ratio()
            if r > worst[0]:
                worst = (r, it["id"], f.get("id", "?"))
            if r >= o.limit:
                bad.append("%s is too close to a guarded item (%.2f)" % (it["id"], r))
    for line in bad:
        print("FAIL", line)
    print("authored %d, chapter questions %d, guarded items %d, highest similarity %.2f" % (len(authored["items"]), len(bank), len(guard), worst[0]))
    if bad:
        return 1
    out = {"page_version": o.page_version, "items_file": os.path.basename(o.items), "built_by": os.path.basename(__file__), "chapters": chapters,
           "items": authored["items"] + bank}
    with open(o.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print("PASS, bank written:", o.out)
    if o.template:
        def blob(obj):
            return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        if not o.page_version or not re.fullmatch(r"\d+\.\d+\.\d+", o.page_version) or ("_v" + o.page_version.replace(".", "_") + ".") not in os.path.basename(o.page):
            print("FAIL --page-version must be given and match the version in the page's file name"); return 1
        page = open(o.template, encoding="utf-8").read()
        if page.count("<!--PAGEVERSION-->") < 1:
            print("FAIL template lacks <!--PAGEVERSION-->"); return 1
        page = page.replace("<!--PAGEVERSION-->", o.page_version)
        for mark, obj in (("<!--BANK-->", out), ("<!--BLUEPRINT-->", json.load(open(o.blueprint, encoding="utf-8"))),
                          ("<!--REFERENCE-->", json.load(open(o.reference, encoding="utf-8")))):
            if page.count(mark) != 1:
                print("FAIL template lacks", mark)
                return 1
            page = page.replace(mark, blob(obj))
        with open(o.page, "w", encoding="utf-8") as f:
            f.write(page)
        print("page written:", o.page)
    return 0

if __name__ == "__main__":
    sys.exit(main())
