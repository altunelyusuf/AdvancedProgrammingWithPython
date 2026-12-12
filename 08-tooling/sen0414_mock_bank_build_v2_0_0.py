#!/usr/bin/env python3
"""Builds the SEN0414 mock-final page from practice papers that CME's exam engine assembles against the final's own design.

  python3 -I -B sen0414_mock_bank_build_v2_0_0.py --pool <practice items json, the final's item form, in named sets>
          --runs <program fixtures json> --cme <CME clone> --design <exam design json in the CME clone> --exclude <buildfull json> ...
          --papers N --template <page template> --blueprint <blueprint json> --reference <reference json>
          --page <page html> --page-version X.Y.Z

Version 2.0.0 (2026-12-12), the Owner's finding of that day that the practice paper of page 1.x did not prepare for the final: its parts
came mostly from the chapter pages' question banks, with four options, one chapter each, and direct questions on the midterm chapters.
This version reads no question bank and assembles no paper itself. What it does, in this order; exit 0 only if every check passes:
  1. Programs. Every item with a program is run in a fresh folder holding the starting files its fixture names (the folder state its
     comment line describes); the output must equal the fixture's expected output, and for a predict item the keyed option must be that
     output. A gap item is run with its keyed bank entries in its gaps.
  2. Papers. CME's exam engine (exam_engine_v*.py, the newest in the CME clone's SEN0414 exams folder) builds N papers from the pool,
     one per seed 1..N, against the design given, with every --exclude build (the midterm and the final as held), so that its rules hold
     for every paper exactly as for the final: the item validator on every item (no memorisation item, five alternatives, cited course
     points, taught vocabulary), the design's chapter quotas, answer types, points, cross-chapter and Bloom minimums, and the identity and
     near-copy rule against the excluded builds. A build that fails a rule, or whose selection does not meet the design exactly, refuses
     the page; so do fewer than N different papers. The engine is only run; nothing of the excluded builds is written anywhere.
  3. Writes the page: the template with the papers, the items in the page's own form, the blueprint and the reference embedded, and the
     page's version where the template marks it; the version must equal the one in the page's file name.
The engine runs with the kind resit, the only kind of CME's exam model after the final that excludes the final's build; the kind's
labels (form code, sheet title) are not carried into the page. Generic: any course with an exam design and a pool in this form can use it."""
__version__ = "2.0.0"
import argparse, glob, json, os, re, subprocess, sys, tempfile

def newest(pattern):
    files = glob.glob(pattern)
    def key(p):
        m = re.search(r"_v(\d+)_(\d+)_(\d+)\.\w+$", p)
        return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)
    return sorted(files, key=key)[-1] if files else None

def run(code, files, dirs):
    with tempfile.TemporaryDirectory() as d:
        for name in dirs or []:
            os.makedirs(os.path.join(d, name), exist_ok=True)
        for name, text in (files or {}).items():
            path = os.path.join(d, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        try:
            r = subprocess.run([sys.executable, "-I", "-B", "-c", code], cwd=d, capture_output=True, text=True, timeout=30)
        except subprocess.TimeoutExpired:
            return None
        return r.stdout.strip() if r.returncode == 0 else "ERROR: " + (r.stderr.strip().splitlines() or ["?"])[-1]

def filled(it):
    code = "\n".join(it["listing"])
    if it["type"] == "blank":
        for k, b in enumerate(it["answer"]):
            code = code.replace("[[%d]]" % (k + 1), it["options_or_blanks"]["bank"][b])
    return code

LEVEL = {2: "Understand", 3: "Apply", 4: "Analyze", 5: "Evaluate", 6: "Create"}

def page_item(ref, it, fx):
    t = it["type"]; o = it["options_or_blanks"]
    p = {"id": ref, "type": "mcq" if t in ("mcq", "predict") else t, "ch": it["chapters"], "level": LEVEL.get(it["bloom"], "Apply"),
         "stem": it["stem"], "why": it["reason"], "points_authored": it["points"]}
    if it["listing"]:
        p["code"] = "\n".join(it["listing"])
    if fx:
        p["run"] = {"files": fx.get("files", {})}; p["dirs"] = fx.get("dirs", [])
    if t in ("mcq", "predict"):
        p["options"] = o; p["answer"] = "ABCDE".index(it["answer"])
    elif t == "blank":
        p["bank"] = o["bank"]; p["answer"] = it["answer"]
    elif t == "cloze":
        p["stem"] = "Fill each gap of the sentence with one entry of the bank."; p["text"] = it["stem"]
        p["bank"] = o["bank"]; p["answer"] = it["answer"]
    elif t == "match":
        p["premises"] = o["premises"]; p["responses"] = o["answers"]; p["answer"] = it["answer"]
    elif t == "order":
        p["steps"] = [s for _, s in sorted(zip(it["answer"], o))]
    return p

def main(argv):
    a = argparse.ArgumentParser()
    for k in ("--pool", "--runs", "--cme", "--design", "--template", "--blueprint", "--reference", "--page", "--page-version"):
        a.add_argument(k, required=True)
    a.add_argument("--exclude", action="append", default=[]); a.add_argument("--papers", type=int, default=40)
    o = a.parse_args(argv)
    if not re.fullmatch(r"\d+\.\d+\.\d+", o.page_version) or ("_v" + o.page_version.replace(".", "_") + ".") not in os.path.basename(o.page):
        print("FAIL --page-version must match the version in the page's file name"); return 1
    pool = json.load(open(o.pool, encoding="utf-8")); runs = json.load(open(o.runs, encoding="utf-8"))
    items = {s["name"] + "/" + it["id"]: it for s in pool["sets"] for it in s["items"]}
    bad = 0
    for ref, it in items.items():                                            # 1. programs
        fx = runs.get(ref)
        if not it["listing"] or it["type"] not in ("mcq", "predict", "blank"):
            continue
        if not fx or "expect" not in fx:
            print("FAIL %s: a program without a fixture" % ref); bad += 1; continue
        out = run(filled(it), fx.get("files"), fx.get("dirs"))
        if out != fx["expect"]:
            print("FAIL %s: prints %r, the fixture expects %r" % (ref, out, fx["expect"])); bad += 1
        elif it["type"] == "predict" and it["options_or_blanks"]["ABCDE".index(it["answer"])] != out:
            print("FAIL %s: the keyed option is not the output %r" % (ref, out)); bad += 1
    print("programs: %d items run, %d failures" % (sum(1 for i in items.values() if i["listing"] and i["type"] in ("mcq", "predict", "blank")), bad))
    if bad:
        return 1
    exams = os.path.join(o.cme, "exams", "SEN0414", "04-assessment", "exams")    # 2. papers by CME's engine
    engine = newest(os.path.join(exams, "exam_engine_v*.py"))
    env = dict(os.environ, CME_COURSE_SEN0401=os.path.join(o.cme, "exams", "SEN0401"))
    course = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    papers, seen = [], set()
    with tempfile.TemporaryDirectory() as work:
        for seed in range(1, o.papers + 1):
            out = os.path.join(work, "s%d" % seed)
            cmd = [sys.executable, "-B", engine, "build", "--pool", os.path.abspath(o.pool), "--design", o.design, "--seed", str(seed),
                   "--out", out, "--stem", "practice", "--kind", "resit", "--not-held", "makeup", "--root", course]
            for x in o.exclude:
                cmd += ["--exclude", x]
            r = subprocess.run(cmd, capture_output=True, text=True, env=env)
            bpath = os.path.join(out, "practice_build.json")
            if r.returncode != 0 or not os.path.exists(bpath):
                print("FAIL seed %d: the engine refused\n%s" % (seed, (r.stdout + r.stderr)[-1500:])); return 1
            b = json.load(open(bpath, encoding="utf-8"))
            if not b.get("ok") or b.get("failed_rules") or b.get("selection_cost") != 0:
                print("FAIL seed %d: rules %s, selection cost %s" % (seed, b.get("failed_rules"), b.get("selection_cost"))); return 1
            paper = json.load(open(os.path.join(out, "practice_paper.json"), encoding="utf-8"))
            qs = [{"question": blk["question"], "title": blk["title"],
                   "parts": [{"ref": i["ref"], "points": i["points"]} for i in blk["items"]]} for blk in paper["blocks"]["A"]]
            sig = tuple(p["ref"] for q in qs for p in q["parts"])
            seen.add(sig)
            papers.append({"seed": seed, "questions": qs,
                           "nearest_to_excluded": max(float(m["other_max_any"]) for m in b["measures"].values())})
    if len(seen) < o.papers:
        print("FAIL only %d different papers of %d" % (len(seen), o.papers)); return 1
    print("papers: %d built by %s against %s, every rule holds, %d different, nearest to an excluded build %.3f"
          % (len(papers), os.path.basename(engine), os.path.basename(o.design), len(seen), max(p["nearest_to_excluded"] for p in papers)))
    used = sorted({p["ref"] for pp in papers for q in pp["questions"] for p in q["parts"]})
    bank = {"page_version": o.page_version, "items_file": os.path.basename(o.pool), "built_by": os.path.basename(__file__),
            "engine": os.path.basename(engine), "design": os.path.basename(o.design),
            "papers": [{"questions": p["questions"]} for p in papers],
            "items": {ref: page_item(ref, items[ref], runs.get(ref)) for ref in used}}
    page = open(o.template, encoding="utf-8").read()                          # 3. the page
    for mark in ("<!--BANK-->", "<!--BLUEPRINT-->", "<!--REFERENCE-->", "<!--PAGEVERSION-->"):
        if mark not in page:
            print("FAIL the template lacks %s" % mark); return 1
    def js(x):
        return json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    page = (page.replace("<!--BANK-->", js(bank)).replace("<!--BLUEPRINT-->", js(json.load(open(o.blueprint, encoding="utf-8"))))
            .replace("<!--REFERENCE-->", js(json.load(open(o.reference, encoding="utf-8")))).replace("<!--PAGEVERSION-->", o.page_version))
    with open(o.page, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("PASS page written: %s (%d items in %d papers)" % (o.page, len(used), len(papers)))
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
