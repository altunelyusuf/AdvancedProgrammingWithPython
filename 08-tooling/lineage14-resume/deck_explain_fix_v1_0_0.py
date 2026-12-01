#!/usr/bin/env python3
"""deck_explain_fix 1.0.0 (Lineage14, 2026-12-01): for a chapter number N, builds the next minor version of the newest deck in which every code slide
whose goal line is shorter than eight words gets the first explanation sentence of the same slide of the chapter's 4.0.0 deck (lead word First/Next/Then removed)
appended to the goal line, so that the explanation sits directly above the code, as the deck standard (D3) asks.
Run from the repository root:  python3 deck_explain_fix_v1_0_0.py N"""
import sys, glob, re
from pptx import Presentation
sv = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.pptx", f)[0]))
n = sys.argv[1]; fs = sorted(glob.glob(f"03-materials/ch{n}/*.pptx"), key=sv); new = fs[-1]; old = [f for f in fs if sv(f) == (4, 0, 0)][0]
a, b, c = sv(new); out = re.sub(r"_v\d+_\d+_\d+\.pptx", f"_v{a}_{b+1}_0.pptx", new)
P = Presentation(new); O = Presentation(old); assert len(P.slides) == len(O.slides); done = skipped = 0
for i, (s, o) in enumerate(zip(P.slides, O.slides), 1):
    nm = [x.name for x in s.shapes]
    if "code" not in nm: continue
    g = [x for x in s.shapes if x.name == "goal"][0]
    if len(g.text_frame.text.split()) >= 8: continue
    ex = sorted([x for x in o.shapes if x.name == "explanation"], key=lambda x: x.top)
    if not ex: skipped += 1; print("no old explanation on slide", i); continue
    t = re.sub(r"^(First|Next|Then):\s*", "", ex[0].text_frame.text.strip()); t = t[0].upper() + t[1:]
    r = g.text_frame.paragraphs[0].runs; r[-1].text = r[-1].text.rstrip(".") + ". " + t
    for x in r[:-1]: pass
    done += 1
P.save(out); print(out, "goal lines extended", done, "skipped", skipped)
