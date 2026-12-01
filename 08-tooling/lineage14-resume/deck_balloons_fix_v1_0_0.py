#!/usr/bin/env python3
"""deck_balloons_fix 1.0.0 (Lineage14, 2026-12-01): for a chapter number N, builds the next minor version of the newest deck:
 - removes the lead words First, / Next, / Then, from the numbered balloons (Owner's instruction of 2026-12-01: no first-next-then naming);
 - puts back the two 'result balloon' shapes of the chapter's 4.0.0 deck (what the run showed; why it matters) on every code slide in the band of the takeaway line, and removes that line and its accent bar.
Run from the repository root:  python3 deck_balloons_fix_v1_0_0.py N"""
import sys, glob, re, copy
from pptx import Presentation
sv = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.pptx", f)[0]))
n = sys.argv[1]; fs = sorted(glob.glob(f"03-materials/ch{n}/*.pptx"), key=sv); new = fs[-1]; old40 = [f for f in fs if sv(f) == (4, 0, 0)][0]
a, b, c = sv(new); out = re.sub(r"_v\d+_\d+_\d+\.pptx", f"_v{a}_{b+1}_0.pptx", new)
P = Presentation(new); O = Presentation(old40); lead = re.compile(r"^(First|Next|Then),\s*(\w)"); stripped = added = 0
assert len(P.slides) == len(O.slides)
for s, o in zip(P.slides, O.slides):
    nm = [x.name for x in s.shapes]
    if "code" not in nm: continue
    for x in s.shapes:
        if x.name == "balloon" and x.has_text_frame:
            r = x.text_frame.paragraphs[0].runs
            if len(r) > 1 and re.fullmatch(r"(First|Next|Then),\s*", r[0].text):   # the lead word is a bold run of its own
                r[0].text = ""; r[1].text = r[1].text[:1].upper() + r[1].text[1:]; stripped += 1
            elif r and lead.match(r[0].text):
                m = lead.match(r[0].text); r[0].text = m.group(2).upper() + r[0].text[m.end():]; stripped += 1
    for x in [x for x in s.shapes if x.name in ("takeaway", "accent")]: x._element.getparent().remove(x._element)
    for x in o.shapes:
        if x.name == "result balloon": s.shapes._spTree.append(copy.deepcopy(x._element)); added += 1
P.save(out); print(out, "stripped", stripped, "result balloons added", added)
