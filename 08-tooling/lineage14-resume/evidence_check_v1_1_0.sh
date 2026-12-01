#!/bin/bash
# evidence_check 1.1.0 (Lineage14, 2026-12-01): command of the evidence bridge; $1 = deck25 (deck 4.3.0). 1.0.0 stays as committed.
cd "$(dirname "$0")" || exit 1
L=ch25_deck_final
case "$1" in
 deck25)
  grep -q "SUMMARY PASS=13 FAIL=0 NOT_MEASURED=0" $L/deck_standard_v1_3_0.log && grep -q "RESULT CLEAN (0 findings)" $L/overlap.log && grep -q "RESULT CLEAN" $L/reader_notes.log && grep -q "RESULT CLEAN" $L/story_prose.log && grep -q "VERDICT: PASS" $L/notes.log && grep -q "RESULT: clean" $L/layout.log && grep -q " 0 frame(s) overflowing" $L/fit.log && ! grep -q "FAIL" $L/material.log && grep -q "0 open findings" $L/three_role_reading.log || exit 1
  python3 -I - <<'P'
import re, sys
from pptx import Presentation
p = Presentation("../../03-materials/ch25/SEN0414_Ch25_Threads_3e_v4_3_0.pptx"); code = bad = lead = 0
for s in p.slides:
    nm = [x.name for x in s.shapes]
    if "code" not in nm: continue
    code += 1; bad += nm.count("result balloon") != 2
    lead += sum(1 for x in s.shapes if x.name == "balloon" and re.match(r"(First|Next|Then),", x.text_frame.text))
sys.exit(0 if code == 17 and bad == 0 and lead == 0 else 1)
P
  ;;
 wording)
  python3 -I - <<'P'
import re, sys, glob
from pptx import Presentation
sv = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.pptx", f)[0])); code = bad = lead = 0
for n in range(21, 26):
    p = Presentation(sorted(glob.glob(f"../../03-materials/ch{n}/*.pptx"), key=sv)[-1])
    for s in p.slides:
        nm = [x.name for x in s.shapes]
        if "code" not in nm: continue
        code += 1; bad += nm.count("result balloon") != 2
        lead += sum(1 for x in s.shapes if x.name == "balloon" and re.match(r"(First|Next|Then),", x.text_frame.text))
sys.exit(0 if code == 78 and bad == 0 and lead == 0 else 1)
P
  ;;
 *) exit 2 ;;
esac
