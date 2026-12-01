#!/usr/bin/env python3
"""deck_text 1.0.1 (Lineage 20, 2026-12-01; a NEW file over v1.0.0, which stays unchanged: v1.0.1 flags a comparison word only in lower case, because v1.0.0 flagged the SQL operator LIKE of slide 16.19 as a comparison): one generic tool that sets the text of ONE named shape on listed slides of the SEN0414 decks, and proves nothing else changed.

A plan is a JSON file {"CHAPTER": {"SLIDE": "new text"}}. The tool changes the text of the shape named by --shape (default: goal) on the planned slides only. The shape must hold one
paragraph with one run; that run is replaced and its formatting is kept. Nothing else is written.

  deck_text_v1_0_1.py set PLAN [--shape NAME]                  writes the next patch version of the newest deck of each chapter of the plan (03-materials/chNN); older versions stay
  deck_text_v1_0_1.py compare OLD NEW PLAN [--shape NAME]      slide count, every shape's name, place, size and type, every text, every note and every picture must be equal, except the planned
                                                               shape on the planned slides, whose text must equal the plan exactly. Exit 1 on a difference
  deck_text_v1_0_1.py checks PLAN [--shape NAME]               for every chapter of the plan: fit, layout, reader-notes and material checks give the same result on the new deck and the one before it, the compare above
                                                               passes, and element D3 of the deck standard is read on both (the planned slides must leave its list of slides without explanation). Exit 1 on a failure
  deck_text_v1_0_1.py count CHAPTER [CHAPTER ...]              reads element D3 on the newest deck of each chapter: prints one line per chapter and TOTAL chapters_passing=N slides_without_explanation=M
  deck_text_v1_0_1.py others PLAN [--shape NAME]               compares the newest deck of each chapter of the plan with the one before it: prints TOTAL other_differences=N (a difference that is not a planned text)
  deck_text_v1_0_1.py list PLAN [--shape NAME]                 prints, for each planned slide of the newest decks, its title, the text of the shape and the first line of its code, and marks a text with fewer than 8 words or a comparison word
Run from the repository root. Reads and writes deck files only."""
import glob, json, os, re, subprocess, sys
from pptx import Presentation

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.[a-z]+$", f)[0]))


def decks(n):
    return sorted(glob.glob(f"03-materials/ch{n:02d}/*.pptx"), key=SV)


def next_name(path):
    a, b, c = SV(path)
    return re.sub(r"_v\d+_\d+_\d+\.pptx$", f"_v{a}_{b}_{c + 1}.pptx", path)


def walk(shapes):
    for x in shapes:
        yield x
        if x.shape_type == 6:
            yield from walk(x.shapes)


def target(slide, shape):
    found = [x for x in slide.shapes if x.name == shape and x.has_text_frame]
    return found[0] if len(found) == 1 else None


def setting(plan, shape):
    for ch, slides in plan.items():
        n = int(ch); src = decks(n)[-1]; dst = next_name(src); p = Presentation(src); k = 0
        for sl, text in slides.items():
            box = target(p.slides[int(sl) - 1], shape)
            paras = box.text_frame.paragraphs if box else []
            if len(paras) != 1 or len(paras[0].runs) != 1:
                sys.exit(f"ch{n:02d} slide {sl}: shape {shape!r} is missing or is not one paragraph with one run; nothing written")
            paras[0].runs[0].text = text; k += 1
        p.save(dst)
        print(f"ch{n:02d} {os.path.basename(src)} -> {os.path.basename(dst)}  texts set: {k}")


def facts(slide):
    return [(x.name, x.left, x.top, x.width, x.height, x.text_frame.text if x.has_text_frame else "", x.shape_type) for x in walk(slide.shapes)]


def compare(old, new, plan, shape):
    a, b = Presentation(old), Presentation(new); diffs = []; done = 0
    ch = int(re.search(r"/ch(\d+)/", old).group(1)); want = {int(k): v for k, v in plan.get(str(ch), {}).items()}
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
                if x[0] == shape and i in want and y[5] == want[i]:
                    done += 1
                else:
                    diffs.append(f"slide {i}: text of {x[0]!r} changed beyond the plan: {x[5][:40]!r} -> {y[5][:40]!r}")
        if s.has_notes_slide != t.has_notes_slide or (s.has_notes_slide and s.notes_slide.notes_text_frame.text != t.notes_slide.notes_text_frame.text):
            diffs.append(f"slide {i}: notes differ")
        if [p.image.sha1 for p in walk(s.shapes) if p.shape_type == 13] != [p.image.sha1 for p in walk(t.shapes) if p.shape_type == 13]:
            diffs.append(f"slide {i}: pictures differ")
    for i in want:
        t = target(b.slides[i - 1], shape)
        if not t or t.text_frame.text != want[i]:
            diffs.append(f"slide {i}: planned text is not in the new deck")
    for d in diffs:
        print("DIFF", d)
    print(f"TEXTS {done} of {len(want)} planned")
    print("RESULT", "unchanged apart from the planned texts" if not diffs and done == len(want) else f"{len(diffs)} difference(s)")
    return 1 if diffs or done != len(want) else 0


def run(args, names=()):
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True)
    t = r.stdout + r.stderr
    for nm in names:
        t = t.replace(nm, "DECK").replace(nm.split("/")[-1], "DECK")
    return "\n".join(l for l in t.strip().splitlines() if not re.search(r"\bv\d+_\d+_\d+\b|\d+\.\d+ ?s\b", l) or "FAIL" in l or "REFUSED" in l)


def d3(n, deck):
    r = subprocess.run([sys.executable, "08-tooling/sen0414_deck_standard_check_v1_3_0.py", f"{n:02d}", deck], capture_output=True, text=True)
    return next((l.strip() for l in r.stdout.splitlines() if l.strip().startswith("D3 ")), "D3 not printed")


def without(line):
    m = re.search(r"without explanation: \[([^\]]*)\]", line)
    return [int(x) for x in m.group(1).split(",")] if m and m.group(1).strip() else []


def checks(plan, shape, planfile):
    bad = 0
    for ch in plan:
        n = int(ch); d = decks(n); old, new = d[-2], d[-1]
        pages = sorted(glob.glob(f"03-materials/ch{n:02d}/page/*.html"), key=SV)
        cs = {"fit": ["08-tooling/deck_fit_check_v1_0_0.py"], "layout": ["08-tooling/deck_layout_check_v1_0_0.py"],
              "notes": ["08-tooling/sen0414_reader_notes_check_v1_0_0.py"], "material": ["08-tooling/cme_material_check_v1_0_2.py"]}
        line = []
        for k, c in cs.items():
            extra = ([pages[-1], "--taught", "lambda"] if k == "material" and pages else [])
            same = run(c + [old] + extra, (old, new)) == run(c + [new] + extra, (old, new))
            bad += 0 if same else 1; line.append(f"{k}={'same' if same else 'DIFFERENT'}")
        r = subprocess.run([sys.executable, __file__, "compare", old, new, planfile, "--shape", shape], capture_output=True, text=True)
        ok = r.stdout.strip().splitlines()[-1].startswith("RESULT unchanged"); bad += 0 if ok else 1
        line.append(f"compare={'unchanged' if ok else 'CHANGED'}")
        before, after = d3(n, old), d3(n, new)
        left = [i for i in map(int, plan[ch]) if i in without(after)]
        passed = after.split()[1] == "PASS" and not left; bad += 0 if passed else 1
        line.append(f"D3 {before.split()[1]} -> {after.split()[1]}")
        print(f"ch{n:02d} {os.path.basename(old)} -> {os.path.basename(new)}: " + " ".join(line))
        print("     " + after[:230])
    print("RESULT", "same checks, D3 PASS for every chapter" if not bad else f"{bad} difference(s) or failures")
    return 1 if bad else 0


def count(chs):
    passing = missing = 0
    for n in chs:
        deck = decks(n)[-1]; line = d3(n, deck); w = without(line)
        passing += 1 if line.split()[1] == "PASS" else 0; missing += len(w)
        print(f"ch{n:02d} {os.path.basename(deck)}: {line[:200]}")
    print(f"TOTAL chapters_passing={passing} of {len(chs)} slides_without_explanation={missing}")
    return 0


def others(plan, shape, planfile):
    total = 0
    for ch in plan:
        d = decks(int(ch)); r = subprocess.run([sys.executable, __file__, "compare", d[-2], d[-1], planfile, "--shape", shape], capture_output=True, text=True)
        k = sum(1 for l in r.stdout.splitlines() if l.startswith("DIFF"))
        total += k; print(f"ch{int(ch):02d} {os.path.basename(d[-2])} -> {os.path.basename(d[-1])}: other differences {k}")
    print(f"TOTAL other_differences={total}")
    return 0


COMPARE_WORDS = re.compile(r"\b(like|imagine|think of|as if|similar to|just as)\b")


def listing(plan, shape):
    bad = 0
    for ch in plan:
        p = Presentation(decks(int(ch))[-1])
        for sl in plan[ch]:
            s = p.slides[int(sl) - 1]; t = target(s, shape)
            title = next((x.text_frame.text for x in s.shapes if x.has_text_frame and x.name.lower().startswith("title")), "")
            code = next((x.text_frame.text.splitlines()[0] for x in s.shapes if x.name == "code" and x.has_text_frame), "")
            text = t.text_frame.text if t else ""
            body = text.split(":", 1)[-1]
            flag = "" if len(body.split()) >= 8 and not COMPARE_WORDS.search(body) else "  <-- CHECK"
            bad += 1 if flag else 0
            print(f"{int(ch)}.{sl} | {title[:60]} | {text} | code: {code[:50]}{flag}")
    print(f"TOTAL flagged={bad}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]; shape = "goal"
    if "--shape" in a:
        i = a.index("--shape"); shape = a[i + 1]; a = a[:i] + a[i + 2:]
    if len(a) == 2 and a[0] == "set": setting(json.load(open(a[1])), shape)
    elif len(a) == 4 and a[0] == "compare": sys.exit(compare(a[1], a[2], json.load(open(a[3])), shape))
    elif len(a) == 2 and a[0] == "checks": sys.exit(checks(json.load(open(a[1])), shape, a[1]))
    elif len(a) >= 2 and a[0] == "count": sys.exit(count([int(x) for x in a[1:]]))
    elif len(a) == 2 and a[0] == "others": sys.exit(others(json.load(open(a[1])), shape, a[1]))
    elif len(a) == 2 and a[0] == "list": sys.exit(listing(json.load(open(a[1])), shape))
    else: sys.exit(__doc__)
