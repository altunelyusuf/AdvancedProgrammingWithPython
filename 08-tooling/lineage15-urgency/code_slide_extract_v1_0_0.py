#!/usr/bin/env python3
"""code_slide_extract 1.0.0 (Lineage15): prints, for each code slide of a deck, what an author needs to write its goal, balloons and watch-out: number, title, code, existing explanations, result texts and the first words of the notes. Usage: code_slide_extract_v1_0_0.py DECK.pptx"""
import sys
from pptx import Presentation
p = Presentation(sys.argv[1])
for i, s in enumerate(p.slides, 1):
    if not any(sh.name == "code" for sh in s.shapes): continue
    t = next((sh.text_frame.text for sh in s.shapes if sh.name == "title"), "")
    print("=== %d | %s" % (i, t))
    for sh in s.shapes:
        if sh.name == "code": print("  CODE: " + sh.text_frame.text.replace("\n", " ⏎ ")[:420])
    for sh in s.shapes:
        if sh.name in ("explanation", "result balloon", "takeaway") and sh.has_text_frame: print("  %s: %s" % (sh.name[:5].upper(), sh.text_frame.text[:260]))
    res = [sh.text_frame.text.replace("\n", " / ")[:60] for sh in s.shapes if sh.has_text_frame and sh.name.startswith(("Rounded", "TextBox")) and sh.name != "title"]
    if res: print("  RESULT: " + " | ".join(res)[:300])
    print("  NOTES: " + (s.notes_slide.notes_text_frame.text[:230].replace("\n", " ") if s.has_notes_slide else ""))
