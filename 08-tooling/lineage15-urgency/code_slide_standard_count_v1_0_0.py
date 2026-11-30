#!/usr/bin/env python3
"""code_slide_standard_count 1.0.0 (Lineage15, 2026-11-30): counts the code slides of the newest deck of each chapter that lack the chapter 11 standard, read from the chapter 11 deck: a line 'Goal:', the three balloons that begin 'First,', 'Next,' and 'Then,', and a 'Watch out:' balloon. 'Predict first:' is counted apart (chapter 11 has it on 11 of its 20 code slides, where the behaviour can be guessed) and is not part of the missing count. Usage: code_slide_standard_count_v1_0_0.py [--json OUT]"""
import glob, json, sys
from pptx import Presentation
def is_code(s): return any(sh.name == "code" for sh in s.shapes)
res = {}
for n in range(1, 26):
    ds = sorted(glob.glob("03-materials/ch%02d/*.pptx" % n), key=lambda p: [int(x) for x in __import__("re").findall(r"_v(\d+)_(\d+)_(\d+)", p)[-1]])
    if not ds: continue
    pr = Presentation(ds[-1]); tot = miss = pred = 0; slides = []
    for i, s in enumerate(pr.slides, 1):
        if not is_code(s): continue
        tx = [sh.text_frame.text for sh in s.shapes if sh.has_text_frame]
        goal = any(t.startswith("Goal:") for t in tx); bal = all(any(t.startswith(k) for t in tx) for k in ("First,", "Next,", "Then,")); wo = any(t.startswith("Watch out:") for t in tx)
        pd = any(t.startswith("Predict first:") for t in tx)
        tot += 1; pred += pd
        if not (goal and bal and wo): miss += 1; slides.append(i)
    res["ch%02d" % n] = dict(deck=ds[-1].split("/")[-1], code_slides=tot, lacking=miss, with_predict=pred, lacking_slides=slides)
tot = sum(v["code_slides"] for v in res.values()); mis = sum(v["lacking"] for k, v in res.items() if k != "ch11")
for k, v in res.items(): print(k, v["code_slides"], "lacking", v["lacking"], "predict", v["with_predict"])
print("code slides", tot, "lacking outside ch11:", mis)
if "--json" in sys.argv: json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
