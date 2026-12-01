#!/usr/bin/env python3
"""deck_inshort 1.0.2 (Lineage 17, 2026-12-01; a NEW file over v1.0.1, which stays unchanged: v1.0.2 compares a quoted box in the output of a check by its place and not by its words, because the quote is cut at a fixed width and IN SHORT is two letters longer than IN CODE; v1.0.1 was a NEW file over v1.0.0, which stays unchanged: v1.0.1 sorts the page files by their own version, v1.0.0 stopped on the first page name with a different ending): one generic tool for the lead word of the plain-words boxes of the SEN0414 decks.

The deck standard (sen0414_deck_standard_check v1.3.0, element D4) counts a plain-words box only when its text starts with IN SHORT. The boxes of chapters 1 to 9
are shapes named analogy whose first run reads "IN CODE  "; the words after it are plain explanations. This tool reads the lead as IN SHORT and touches nothing else.

  deck_inshort_v1_0_0.py lead CHAPTER [CHAPTER ...]       writes the next patch version of the newest deck of each chapter (03-materials/chNN), the older versions stay
  deck_inshort_v1_0_0.py compare OLD NEW                   prints every difference between two decks; a plain-words box may differ only by its lead run IN CODE -> IN SHORT;
                                                           slide count, every shape's name, place and size, every text, every note and every picture must be equal. Exit 1 on a difference
  deck_inshort_v1_0_0.py checks CHAPTER [CHAPTER ...]     runs fit, layout, reader-notes and material checks on the newest deck and the one before it (same result expected),
                                                           the compare above, and element D4 of the deck standard on both; exit 1 when a check says more about the new deck
Run from the repository root. Reads and writes deck files only."""
import glob, os, re, subprocess, sys
from pptx import Presentation

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.[a-z]+$", f)[0]))
OLD_LEAD, NEW_LEAD = "IN CODE  ", "IN SHORT  "
NAME = "analogy"


def decks(n):
    return sorted(glob.glob(f"03-materials/ch{n:02d}/*.pptx"), key=SV)


def next_name(path):
    a, b, c = SV(path)
    return re.sub(r"_v\d+_\d+_\d+\.pptx$", f"_v{a}_{b}_{c + 1}.pptx", path)


def boxes(slide):
    return [x for x in slide.shapes if x.name == NAME and x.has_text_frame]


def lead(chapters):
    for n in chapters:
        src = decks(n)[-1]; dst = next_name(src); p = Presentation(src); k = 0
        for s in p.slides:
            for x in boxes(s):
                runs = x.text_frame.paragraphs[0].runs
                if runs and runs[0].text == OLD_LEAD:
                    runs[0].text = NEW_LEAD; k += 1
        p.save(dst)
        print(f"ch{n:02d} {os.path.basename(src)} -> {os.path.basename(dst)}  leads read as IN SHORT: {k}")


def walk(shapes):
    for x in shapes:
        yield x
        if x.shape_type == 6:
            yield from walk(x.shapes)


def facts(slide):
    out = []
    for x in walk(slide.shapes):
        t = x.text_frame.text if x.has_text_frame else ""
        out.append((x.name, x.left, x.top, x.width, x.height, t, x.shape_type))
    return out


def compare(old, new):
    a, b = Presentation(old), Presentation(new); diffs = []; swapped = 0
    if len(a.slides) != len(b.slides):
        diffs.append(f"slide count {len(a.slides)} -> {len(b.slides)}")
    for i, (s, t) in enumerate(zip(a.slides, b.slides), 1):
        fa, fb = facts(s), facts(t)
        if len(fa) != len(fb):
            diffs.append(f"slide {i}: shape count {len(fa)} -> {len(fb)}"); continue
        for x, y in zip(fa, fb):
            if x[:5] != y[:5] or x[6] != y[6]:
                diffs.append(f"slide {i}: shape {x[0]!r} changed name, place or size")
            elif x[5] != y[5]:
                if x[0] == NAME and x[5].startswith(OLD_LEAD) and y[5] == NEW_LEAD + x[5][len(OLD_LEAD):]:
                    swapped += 1
                else:
                    diffs.append(f"slide {i}: text of {x[0]!r} changed beyond the lead: {x[5][:40]!r} -> {y[5][:40]!r}")
        na = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        nb = t.notes_slide.notes_text_frame.text if t.has_notes_slide else ""
        if na != nb:
            diffs.append(f"slide {i}: notes differ")
        pa = [p.image.sha1 for p in walk(s.shapes) if p.shape_type == 13]; pb = [p.image.sha1 for p in walk(t.shapes) if p.shape_type == 13]
        if pa != pb:
            diffs.append(f"slide {i}: pictures differ")
    for d in diffs:
        print("DIFF", d)
    print(f"LEADS {swapped}")
    print("RESULT", "unchanged apart from the IN SHORT leads" if not diffs else f"{len(diffs)} difference(s)")
    return 1 if diffs else 0


def run(args, names=()):
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True)
    t = r.stdout + r.stderr
    for nm in names:
        t = t.replace(nm, "DECK").replace(nm.split("/")[-1], "DECK")
    t = "\n".join(l.split(" - ", 1)[0] if "REFUSED" in l else l for l in t.splitlines())   # a refusal quotes the start of a box, cut at a fixed width: IN SHORT is two letters longer than IN CODE, so a refusal line is compared up to its words (slide and rule), not by the quoted text
    return "\n".join(l for l in t.strip().splitlines() if not re.search(r"\bv\d+_\d+_\d+\b|\d+\.\d+ ?s\b", l) or "FAIL" in l or "REFUSED" in l)


def d4(n, deck):
    r = subprocess.run([sys.executable, "08-tooling/sen0414_deck_standard_check_v1_3_0.py", f"{n:02d}", deck], capture_output=True, text=True)
    return next((l.strip() for l in r.stdout.splitlines() if l.strip().startswith("D4 ")), "D4 not printed")


def checks(chs):
    bad = 0
    for n in chs:
        d = decks(n); old, new = d[-2], d[-1]
        pages = sorted(glob.glob(f"03-materials/ch{n:02d}/page/*.html"), key=SV)
        cs = {"fit": ["08-tooling/deck_fit_check_v1_0_0.py"], "layout": ["08-tooling/deck_layout_check_v1_0_0.py"],
              "notes": ["08-tooling/sen0414_reader_notes_check_v1_0_0.py"], "material": ["08-tooling/cme_material_check_v1_0_2.py"]}
        line = []
        for k, c in cs.items():
            extra = ([pages[-1], "--taught", "lambda"] if k == "material" and pages else [])
            same = run(c + [old] + extra, (old, new)) == run(c + [new] + extra, (old, new))
            bad += 0 if same else 1; line.append(f"{k}={'same' if same else 'DIFFERENT'}")
        r = subprocess.run([sys.executable, __file__, "compare", old, new], capture_output=True, text=True)
        ok = r.stdout.strip().splitlines()[-1].startswith("RESULT unchanged"); bad += 0 if ok else 1
        line.append(f"compare={'unchanged' if ok else 'CHANGED'}")
        before, after = d4(n, old), d4(n, new)
        passed = after.split()[1] == "PASS"; bad += 0 if passed else 1
        line.append(f"D4 {before.split()[1]} -> {after.split()[1]}")
        print(f"ch{n:02d} {os.path.basename(old)} -> {os.path.basename(new)}: " + " ".join(line))
        print("     " + after[:230])
    print("RESULT", "same checks, D4 PASS for every chapter" if not bad else f"{bad} difference(s) or failures")
    return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "lead": lead([int(x) for x in a[1:]])
    elif len(a) == 3 and a[0] == "compare": sys.exit(compare(a[1], a[2]))
    elif len(a) >= 2 and a[0] == "checks": sys.exit(checks([int(x) for x in a[1:]]))
    else: sys.exit(__doc__)
