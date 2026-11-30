#!/usr/bin/env python3
"""deck_dump 1.0.0: prints every slide of a chapter deck for writing its content file. Usage: deck_dump_v1_0_0.py DECK.pptx > dump.txt
Code slides (a shape named 'code') print the code, explanations, takeaway, result texts and notes; other slides print every text and table."""
import sys
from pptx import Presentation
p = Presentation(sys.argv[1])
for i, s in enumerate(p.slides, 1):
    code = [sh for sh in s.shapes if sh.name == "code"]
    print("=== %d%s" % (i, " [CODE]" if code else ""))
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip() and sh.name not in ("slide number",):
            t = sh.text_frame.text.replace("\n", " ⏎ ")
            print("  %s: %s" % (sh.name[:14], t if sh.name == "code" else t[:260]))
        if getattr(sh, "has_table", False) and sh.has_table:
            print("  TABLE", [[c.text[:70] for c in r.cells] for r in sh.table.rows])
    if s.has_notes_slide: print("  NOTES:", s.notes_slide.notes_text_frame.text[:200])
