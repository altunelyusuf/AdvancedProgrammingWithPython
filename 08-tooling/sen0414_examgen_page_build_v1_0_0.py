#!/usr/bin/env python3
"""Builds the SEN0414 mock-final page with its exam generator, after the generator's templates have passed their verification.

  python3 -I -B sen0414_examgen_page_build_v1_0_0.py --templates <templates .js> --template <page template .html> --blueprint <json>
          --reference <json> --materials <03-materials> --chapters 1,2,3,4,6,7,8,9,10,11,25 --page <out .html>
          --verify <verifier .py> [--instances 60] [--guard <private pool json> ...] [--repo-url <public repository URL>]

  1. Runs the verifier on the templates (with the guards); stops if it fails. Its summary line is embedded as the page's check record.
  2. Resolves each template's citations from the slides and page sections pinned in the templates: every pinned slide must exist in the
     newest lecture deck of the template's first chapter (not a title, route, summary, practice or resource slide) and every pinned section in
     its newest page, or no page is written; each with a link to the file in the public repository. The external sources come with the template.
  3. Reads the chapter questions of the chosen chapters (as the mock-final bank builder does) for the choice parts of the midterm chapters.
  4. Writes the page: the template with the templates' code, the blueprint, the chapter questions, the citations, the reference and the
     check record embedded. The private pools are only read by the verifier; nothing of them reaches the page."""
__version__ = "1.0.0"
import argparse, glob, json, os, re, subprocess, sys

SKIP = re.compile(r"route|summary|practice|resources|two questions|what current python|changes in", re.I)

def newest(paths):
    return sorted(paths, key=lambda p: [int(x) for x in re.findall(r"\d+", p.rsplit("_v", 1)[-1])])[-1] if paths else None

def slides_of(deck):
    s = [d for d in glob.glob("/root/.claude/skills/synced/*/pptx/scripts/slide_text.py")]
    if not s:
        return []
    txt = subprocess.run([sys.executable, s[0], deck], capture_output=True, text=True).stdout
    out = []
    for block in re.split(r"<!-- Slide number: (\d+) -->", txt)[1:]:
        if block.strip().isdigit():
            num = int(block.strip()); continue
        lines = [l for l in block.strip().splitlines() if l.strip()]
        out.append((num, lines[0] if lines else "", block))
    return out

def best(cands, kws, k=2):
    scored = []
    for key, title, text in cands:
        low = text.lower()
        hits = sum(1 for w in kws if w.lower() in low)
        cnt = sum(low.count(w.lower()) for w in kws)
        if hits:
            scored.append((-hits, -cnt, key, title))
    scored.sort()
    return [(key, title) for _, _, key, title in scored[:k]]

def page_sections(page):
    t = open(page, encoding="utf-8").read()
    m = re.search(r'<script type="application/json" id="data">(.*?)</script>', t, re.S)
    if not m:
        return []
    d = json.loads(m.group(1))
    return [(n["id"], n.get("label", n["id"]), (n.get("label", "") + " " + n.get("body", "") + " " + str(n.get("example", ""))))
            for n in d.get("nodes", [])]

META = re.compile(r"\b(chapter|book|edition|author|practice question|practice project)s?\b", re.I)

def chapter_bank(materials, ch):
    p = newest(glob.glob(os.path.join(materials, "ch%02d" % ch, "page", "*.html")))
    if not p:
        return []
    t = open(p, encoding="utf-8").read()
    m = re.search(r'<script[^>]*id="qbank"[^>]*>(.*?)</script>', t, re.S)
    out = []
    for k, b in enumerate(json.loads(m.group(1)) if m else []):
        text = " ".join([b.get("q", "")] + list(b.get("options", [])) + [b.get("why", "")])
        if b.get("level") == "Remember" or META.search(text):
            continue
        out.append({"id": "B%02d-%03d" % (ch, k), "type": "mcq", "ch": [ch], "stem": b["q"], "code": b.get("code", ""),
                    "options": b["options"], "answer": b["answer"], "why": b.get("why", ""), "concept": b.get("concept", "")})
    return out

def main():
    a = argparse.ArgumentParser()
    for k in ("templates", "template", "blueprint", "reference", "materials", "chapters", "page", "verify"):
        a.add_argument("--" + k, required=True)
    a.add_argument("--instances", type=int, default=60); a.add_argument("--guard", action="append", default=[])
    a.add_argument("--repo-url", default="https://github.com/altunelyusuf/AdvancedProgrammingWithPython/blob/main/")
    o = a.parse_args()
    root = os.path.dirname(os.path.abspath(o.materials))
    cmd = [sys.executable, "-I", "-B", o.verify, "--templates", o.templates, "--instances", str(o.instances)]
    for g in o.guard:
        cmd += ["--guard", g]
    v = subprocess.run(cmd, capture_output=True, text=True)
    print(v.stdout.strip().splitlines()[-1] if v.stdout.strip() else v.stderr[-400:])
    if v.returncode != 0:
        print("FAIL the templates did not pass their verification; no page is written")
        return 1
    check = v.stdout.strip().splitlines()[-1]
    js = "const G=require(%s);process.stdout.write(JSON.stringify(G.templates.map(t=>({id:t.id,ch:t.ch,kw:t.kw,cite:t.cite||null}))))" % json.dumps(os.path.abspath(o.templates))
    tpls = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
    chapters = [int(x) for x in o.chapters.split(",")]
    decks, pages, slides, sections = {}, {}, {}, {}
    for ch in chapters:
        d = newest([p for p in glob.glob(os.path.join(o.materials, "ch%02d" % ch, "*.pptx")) if os.path.basename(p).startswith("SEN0414_Ch")])
        p = newest(glob.glob(os.path.join(o.materials, "ch%02d" % ch, "page", "*.html")))
        decks[ch] = os.path.relpath(d, root) if d else None
        pages[ch] = os.path.relpath(p, root) if p else None
        slides[ch] = [s for s in slides_of(d) if s[0] > 3 and not SKIP.search(s[1])] if d else []
        sections[ch] = page_sections(p) if p else []
    cites = {"chapters": {}, "templates": {}}
    for ch in chapters:
        cites["chapters"][str(ch)] = {"deck": decks[ch], "deck_url": o.repo_url + decks[ch] if decks[ch] else None,
                                      "page": pages[ch], "page_url": o.repo_url + pages[ch] if pages[ch] else None}
    missing = []
    for t in tpls:
        ch = t["ch"][0]
        pin = t.get("cite")
        if not pin:
            missing.append(t["id"] + " (no pinned citation)"); continue
        stitle = {n: ti for n, ti, _ in slides[ch]}; slabel = {i: la for i, la, _ in sections[ch]}
        bad = [str(n) for n in pin["s"] if n not in stitle] + [i for i in pin["p"] if i not in slabel]
        if bad:
            missing.append(t["id"] + " (not in the newest deck or page: " + ", ".join(bad) + ")"); continue
        sl = [(n, stitle[n]) for n in pin["s"]]; se = [(i, slabel[i]) for i in pin["p"]]
        cites["templates"][t["id"]] = {"slides": [[n, ti] for n, ti in sl], "sections": [[i, la] for i, la in se]}
    if missing:
        print("FAIL citations not resolved for:", "; ".join(missing))
        return 1
    bank = []
    for ch in chapters:
        bank += chapter_bank(o.materials, ch)
    def blob(obj):
        return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = open(o.template, encoding="utf-8").read()
    marks = {"<!--TEMPLATES-->": open(o.templates, encoding="utf-8").read().replace("</script", "<\\/script"),
             "<!--BLUEPRINT-->": blob(json.load(open(o.blueprint, encoding="utf-8"))),
             "<!--BANK-->": blob({"chapters": chapters, "items": bank}),
             "<!--CITES-->": blob(cites),
             "<!--REFERENCE-->": blob(json.load(open(o.reference, encoding="utf-8"))),
             "<!--CHECK-->": blob({"verified": check, "templates_file": os.path.basename(o.templates), "builder": os.path.basename(__file__)})}
    for k, val in marks.items():
        if page.count(k) != 1:
            print("FAIL template lacks", k); return 1
        page = page.replace(k, val)
    open(o.page, "w", encoding="utf-8").write(page)
    print("PASS page written: %s (%d templates, %d chapter questions)" % (o.page, len(tpls), len(bank)))
    for t in tpls[:4] + tpls[-3:]:
        c = cites["templates"][t["id"]]; print("  ", t["id"], "slides", c["slides"], "sections", c["sections"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
