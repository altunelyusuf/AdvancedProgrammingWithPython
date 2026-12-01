#!/usr/bin/env python3
"""deck_inshort_analyse 1.0.0 (Lineage 17, 2026-12-01): says, for each given chapter, which plain-words boxes (shapes named analogy) its newest deck holds, how each starts,
and how many key concepts of the chapter research stand on a slide with such a box - the figure element D4 would give if the lead read IN SHORT.
  deck_inshort_analyse_v1_0_0.py CHAPTER [CHAPTER ...]        Run from the repository root. Reads files only."""
import glob, importlib.util, re, sys
from pptx import Presentation

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.pptx", f)[0]))
spec = importlib.util.spec_from_file_location("chk", "08-tooling/sen0414_deck_standard_check_v1_3_0.py"); m = importlib.util.module_from_spec(spec)
argv, sys.argv = sys.argv, ["x"]
try: spec.loader.exec_module(m)
except SystemExit: pass
sys.argv = argv
tot = cov = nb = 0
for n in map(int, sys.argv[1:]):
    d = sorted(glob.glob(f"03-materials/ch{n:02d}/*.pptx"), key=SV)[-1]; p = Presentation(d)
    S = [m.Slide(i, s, p.slide_width, p.slide_height, len(p.slides)) for i, s in enumerate(p.slides, 1)]
    _, concepts = m.research_concepts(f"{n:02d}")
    marked = [s for s in S if any(x.name == "analogy" and x.has_text_frame for x in s.shapes)]
    leads = {}
    for s in marked:
        for x in s.shapes:
            if x.name == "analogy" and x.has_text_frame:
                l = x.text_frame.text.split("  ")[0]; leads[l] = leads.get(l, 0) + 1
    got = [l for l, k in concepts if any(k in m.norm(s.text) for s in marked)]
    tot += len(concepts); cov += len(got); nb += len(marked)
    print(f"ch{n:02d} {d.split('/')[-1]}: plain-words boxes {len(marked)} on slides {[s.i for s in marked]}; leads {leads}; key concepts {len(concepts)}, on those slides {len(got)}")
print(f"TOTAL boxes {nb}; key concepts {tot}; on slides with a plain-words box {cov}")
