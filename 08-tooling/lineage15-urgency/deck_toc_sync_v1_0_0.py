#!/usr/bin/env python3
"""deck_toc_sync 1.0.0 (Lineage15): the 'In this part' tables of the part slides list slides by number and title; this sets each row to the CURRENT title of that slide
(shortened as the deck does: more than 40 characters become 38 plus '..'). Usage: deck_toc_sync_v1_0_0.py IN.pptx OUT.pptx   Prints the number of cells changed."""
import sys
from pptx import Presentation
def short(t): return t if len(t) <= 40 else t[:38] + ".."
def titles(prs):
    out = {}
    for i, s in enumerate(prs.slides, 1):
        t = [sh.text_frame.text for sh in s.shapes if sh.name == "title" and sh.has_text_frame]
        out[i] = t[0] if t else ""
    return out
def stale(prs):
    T = titles(prs); bad = []
    for i, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            if getattr(sh, "has_table", False) and sh.has_table and [c.text for c in sh.table.rows[0].cells][:2] == ["Slide", "In this part"]:
                for r in list(sh.table.rows)[1:]:
                    n = r.cells[0].text.strip()
                    if n.isdigit() and int(n) in T and r.cells[1].text.strip() != short(T[int(n)]): bad.append((i, n, r.cells[1].text))
    return bad
if __name__ == "__main__":
    prs = Presentation(sys.argv[1]); T = titles(prs); ch = 0
    for s in prs.slides:
        for sh in s.shapes:
            if getattr(sh, "has_table", False) and sh.has_table and [c.text for c in sh.table.rows[0].cells][:2] == ["Slide", "In this part"]:
                for r in list(sh.table.rows)[1:]:
                    n = r.cells[0].text.strip()
                    if n.isdigit() and int(n) in T and r.cells[1].text.strip() != short(T[int(n)]):
                        runs = [x for pa in r.cells[1].text_frame.paragraphs for x in pa.runs]
                        runs[0].text = short(T[int(n)])
                        for x in runs[1:]: x._r.getparent().remove(x._r)
                        ch += 1
    prs.save(sys.argv[2]); print("cells changed", ch)
