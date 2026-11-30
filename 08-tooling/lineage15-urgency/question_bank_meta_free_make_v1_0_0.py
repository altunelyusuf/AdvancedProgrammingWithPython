#!/usr/bin/env python3
"""question_bank_meta_free_make 1.0.0 (Lineage15, story ST15_Sources_Clean, 2026-12-01): one generic maker, for any chapter. Writes the next patch version of the chapter's newest question bank without the questions the post-build meta clean (page_meta_clean) drops: those about the book's metadata (practice-section scaffolding, working vocabulary, edition changes, errata) and not about the subject. Every other item is kept as it is, in the same order. Output: the next version file beside the source (only with --write; refuses to overwrite). Usage: question_bank_meta_free_make_v1_0_0.py NN [--write]"""
import glob, json, os, re, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(R, "08-tooling"))
import page_meta_clean_v1_0_0 as M
nn = sys.argv[1]; ch = "ch" + nn
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.json", p)[0]]
fs = sorted(glob.glob(f"{R}/08-tooling/{ch}-page/question_bank_v*.json"), key=sv)
if not fs: sys.exit(ch + " has no question bank")
src = fs[-1]; v = sv(src); dst = src.replace("_v%d_%d_%d.json" % tuple(v), "_v%d_%d_%d.json" % (v[0], v[1], v[2] + 1))
q = json.load(open(src, encoding="utf-8")); keep, drop = [], []
for x in q:
    t = x.get("q", "") + " " + " ".join(map(str, x.get("options") or [])) + " " + x.get("why", "")
    (drop if (x.get("concept") in M.META and M.TXT.search(t)) or (ch, x.get("concept")) in M.EXTRA else keep).append(x)
print(ch, os.path.basename(src), "->", os.path.basename(dst), "kept", len(keep), "dropped", len(drop), [x["q"][:50] for x in drop])
if "--write" in sys.argv:
    if os.path.exists(dst): sys.exit("refusing to overwrite " + dst)
    raw = open(src, encoding="utf-8").read(); indent = 1 if raw.startswith("[\n ") else None
    json.dump(keep, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=indent)
