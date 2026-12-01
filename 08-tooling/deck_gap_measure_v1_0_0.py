#!/usr/bin/env python3
"""deck_gap_measure 1.0.0 (Lineage16, 2026-12-01): one generic reader of the newest SEN0414 decks, reused to take the baseline and to verify each story.

  deck_gap_measure_v1_0_0.py count            per chapter 1..25: slides, code slides, numbered balloons, balloons that start with First, Next or Then,
                                              credit lines that do not name their source, and whether the materials record names the deck; then the sums
  deck_gap_measure_v1_0_0.py compare OLD NEW  what changed between two deck files: slides, code, notes and result balloons must be equal, and a balloon may differ
                                              only by its lead word (First/Next/Then) taken off; prints every difference and exits 1 when one is found
Run from the repository root. It reads files only."""
import glob, os, re, sys
from pptx import Presentation

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.pptx", f)[0]))
LEAD = re.compile(r"^\s*(First|Next|Then),\s*")
VAGUE = re.compile(r"see the .{0,30}file page|file page", re.I)


def newest(n):
    fs = sorted(glob.glob(f"03-materials/ch{n:02d}/*.pptx"), key=SV)
    return fs[-1] if fs else None


def record_text():
    fs = sorted(glob.glob("03-materials/sen0414_materials_v*.ttl"), key=lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.", f)[-1])))
    return open(fs[-1]).read()


def shapes_named(slide, name):
    return [x for x in slide.shapes if x.name == name and x.has_text_frame]


def count():
    rec = record_text(); tot = dict(slides=0, code=0, balloons=0, lead=0, vague=0, named=0)
    for n in range(1, 26):
        d = newest(n)
        p = Presentation(d); code = bal = lead = vague = 0
        for s in p.slides:
            names = [x.name for x in s.shapes]
            code += 1 if "code" in names else 0
            for x in shapes_named(s, "balloon"):
                bal += 1
                lead += 1 if LEAD.match(x.text_frame.text) else 0
            for x in shapes_named(s, "credit"):
                vague += 1 if VAGUE.search(x.text_frame.text) else 0
        named = 1 if os.path.basename(d) in rec else 0
        print(f"ch{n:02d} {os.path.basename(d)} slides={len(p.slides)} code={code} balloons={bal} lead={lead} vague_credit={vague} named_in_record={named}")
        for k, v in (("slides", len(p.slides)), ("code", code), ("balloons", bal), ("lead", lead), ("vague", vague), ("named", named)):
            tot[k] += v
    print("TOTAL slides=%(slides)d code=%(code)d balloons=%(balloons)d lead=%(lead)d vague_credit=%(vague)d named_in_record=%(named)d" % tot)


def compare(old, new):
    a, b = Presentation(old), Presentation(new); diffs = []
    if len(a.slides) != len(b.slides):
        diffs.append(f"slide count {len(a.slides)} -> {len(b.slides)}")
    for i, (s, t) in enumerate(zip(a.slides, b.slides), 1):
        key = lambda sl, nm: [x.text_frame.text for x in shapes_named(sl, nm)]
        for nm in ("code", "result balloon", "title"):
            if key(s, nm) != key(t, nm):
                diffs.append(f"slide {i}: {nm} text differs")
        na = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        nb = t.notes_slide.notes_text_frame.text if t.has_notes_slide else ""
        if na != nb:
            diffs.append(f"slide {i}: notes differ")
        ba, bb = key(s, "balloon"), key(t, "balloon")
        if len(ba) != len(bb):
            diffs.append(f"slide {i}: balloon count {len(ba)} -> {len(bb)}")
        else:
            for x, y in zip(ba, bb):
                cut = LEAD.sub("", x, count=1)
                if y != x and y.strip().lower() != cut.strip().lower() and y.strip() != (cut[:1].upper() + cut[1:]).strip():
                    diffs.append(f"slide {i}: balloon changed beyond its lead word: {x[:50]!r} -> {y[:50]!r}")
        pa = sorted(x.name for x in s.shapes); pb = sorted(x.name for x in t.shapes)
        if pa != pb:
            diffs.append(f"slide {i}: shapes differ {set(pa) ^ set(pb)}")
    for d in diffs:
        print("DIFF", d)
    print("RESULT", "unchanged apart from the lead words" if not diffs else f"{len(diffs)} difference(s)")
    return 1 if diffs else 0


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "count":
        count()
    elif len(sys.argv) == 4 and sys.argv[1] == "compare":
        sys.exit(compare(sys.argv[2], sys.argv[3]))
    else:
        sys.exit(__doc__)
