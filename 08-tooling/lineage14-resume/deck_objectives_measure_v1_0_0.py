#!/usr/bin/env python3
"""deck_objectives_measure 1.0.0 (Lineage14, 2026-12-01): reads the five deck objectives of Lineage14 over the NEWEST deck (and page, for the material check) of chapters 21 to 25.
Balloons      : code slides (a shape named 'code') whose slide carries fewer than two shapes named 'result balloon'   (query of Obj14_Balloons)
DeckPrompts   : occurrences of '>>>' in slide text                                                                    (query of Obj14_DeckPrompts)
PhraseHits    : hits of the phrase scan in slide text and notes                                                       (query of Obj14_PhraseHits)
ReaderNotes   : findings printed by sen0414_reader_notes_check on each deck                                           (query of Obj14_ReaderNotes)
MaterialCond. : FAIL conditions printed by cme_material_check_v1_0_2.py --taught lambda on each newest deck and page  (query of Obj14_MaterialConditions)
Run from the repository root. Prints one line per chapter and the sums."""
import glob, re, subprocess, sys, os
from pptx import Presentation
sv = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.", f)[-1]))
PH = re.compile(r"\b(?:think of|imagine|just like|is like a|are like|as if|picture a)\b", re.I)
T = "08-tooling/"; tot = dict(bal=0, pr=0, ph=0, rn=0, mc=0)
for n in range(21, 26):
    deck = sorted(glob.glob(f"03-materials/ch{n}/*.pptx"), key=sv)[-1]; page = sorted(glob.glob(f"03-materials/ch{n}/page/sen0414_ch{n}_page_v*.html"), key=sv)[-1]
    p = Presentation(deck); bal = pr = ph = 0
    for s in p.slides:
        nm = [x.name for x in s.shapes]
        txt = " ".join(x.text_frame.text for x in s.shapes if x.has_text_frame); nt = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        if "code" in nm and nm.count("result balloon") < 2: bal += 1
        pr += txt.count(">>>"); ph += len(PH.findall(txt)) + len(PH.findall(nt))
    rn = subprocess.run([sys.executable, T + "sen0414_reader_notes_check_v1_0_0.py", deck], capture_output=True, text=True).stdout
    rn = sum(1 for l in rn.splitlines() if re.match(r"\s*slide \d+", l)) if "RESULT CLEAN" not in rn else 0
    mt = subprocess.run([sys.executable, T + "cme_material_check_v1_0_2.py", deck, page, "--taught", "lambda"], capture_output=True, text=True).stdout
    mc = len(re.findall(r"^\s+\S+\s+FAIL", mt, re.M))
    print(f"ch{n} {os.path.basename(deck)} balloons={bal} prompts={pr} phrases={ph} reader_notes={rn} material_fail={mc}")
    for k, v in (("bal", bal), ("pr", pr), ("ph", ph), ("rn", rn), ("mc", mc)): tot[k] += v
print("TOTAL balloons=%(bal)d prompts=%(pr)d phrases=%(ph)d reader_notes=%(rn)d material_fail=%(mc)d" % tot)
