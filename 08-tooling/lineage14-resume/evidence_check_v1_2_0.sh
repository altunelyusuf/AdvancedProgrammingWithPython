#!/bin/bash
# evidence_check 1.2.0 (Lineage14, 2026-12-01): adds case decks2124 (decks 4.3.2 of chapters 21 to 24). 1.0.0 and 1.1.0 stay as committed.
cd "$(dirname "$0")" || exit 1
case "$1" in
 decks2124)
  for n in 21 22 23 24; do L=ch${n}_deck_final
   grep -q "SUMMARY PASS=13 FAIL=0 NOT_MEASURED=0" $L/deck_standard_v1_3_0.log && grep -q "RESULT CLEAN (0 findings)" $L/overlap.log && grep -q "RESULT CLEAN" $L/reader_notes.log && grep -q "RESULT CLEAN" $L/story_prose.log && grep -q "VERDICT: PASS" $L/notes.log && grep -q "RESULT: clean" $L/layout.log && grep -q " 0 frame(s) overflowing" $L/fit.log && grep -q "0 pair(s) of text frames overlapping" $L/fit.log && ! grep -q "FAIL" $L/material.log && grep -q "0 open findings" $L/three_role_reading.log || exit 1
  done
  python3 -I - <<'P'
import re, sys, glob
from pptx import Presentation
sv = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.pptx", f)[0])); code = bad = lead = 0
for n in range(21, 25):
    f = sorted(glob.glob(f"../../03-materials/ch{n}/*.pptx"), key=sv)[-1]
    if sv(f) != (4, 3, 2): sys.exit(1)
    for s in Presentation(f).slides:
        nm = [x.name for x in s.shapes]
        if "code" not in nm: continue
        code += 1; bad += nm.count("result balloon") != 2
        lead += sum(1 for x in s.shapes if x.name == "balloon" and re.match(r"(First|Next|Then),", x.text_frame.text))
sys.exit(0 if code == 61 and bad == 0 and lead == 0 else 1)
P
  ;;
 *) exit 2 ;;
esac
