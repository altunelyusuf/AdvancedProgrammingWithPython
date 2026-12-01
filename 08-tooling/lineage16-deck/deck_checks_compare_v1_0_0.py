#!/usr/bin/env python3
"""deck_checks_compare 1.0.0 (Lineage 16, 2026-12-01): runs the deck checks on the newest deck of a chapter and on the version before it, and says whether
the two give the same result. A new version is accepted when no check says more about it than about the version before.

  deck_checks_compare_v1_0_0.py CHAPTER [CHAPTER ...]     (a chapter is its number, 1..25)

Checks, each read as its complete output: deck_fit_check, deck_layout_check, sen0414_reader_notes_check, cme_material_check (with its page, --taught lambda),
and deck_gap_measure compare. Exit 0 when every chapter gives the same result, 1 otherwise. Run from the repository root."""
import glob, re, subprocess, sys

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.", f)[0]))


def run(args, names=()):
    """The complete output of a check, with the names of the compared files and the timing lines taken out so that two decks can be compared."""
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True)
    t = r.stdout + r.stderr
    for nm in names:
        t = t.replace(nm, "DECK").replace(nm.split("/")[-1], "DECK")
    return "\n".join(l for l in t.strip().splitlines() if not re.search(r"\bv\d+_\d+_\d+\b|\d+\.\d+ ?s\b", l) or "FAIL" in l or "REFUSED" in l)


def main(chs):
    bad = 0
    for n in chs:
        d = sorted(glob.glob(f"03-materials/ch{n:02d}/*.pptx"), key=SV)
        old, new = d[-2], d[-1]
        pages = sorted(glob.glob(f"03-materials/ch{n:02d}/page/*.html"), key=SV)
        checks = {"fit": ["08-tooling/deck_fit_check_v1_0_0.py"], "layout": ["08-tooling/deck_layout_check_v1_0_0.py"],
                  "notes": ["08-tooling/sen0414_reader_notes_check_v1_0_0.py"],
                  "material": ["08-tooling/cme_material_check_v1_0_2.py"]}
        line = []
        for k, c in checks.items():
            extra = ([pages[-1], "--taught", "lambda"] if k == "material" and pages else [])
            a, b = run(c + [old] + extra, (old, new)), run(c + [new] + extra, (old, new))
            same = a == b
            bad += 0 if same else 1
            line.append(f"{k}={'same' if same else 'DIFFERENT'}")
        cmp = run(["08-tooling/deck_gap_measure_v1_0_0.py", "compare", old, new])
        ok = cmp.splitlines()[-1].startswith("RESULT unchanged")
        bad += 0 if ok else 1
        line.append(f"compare={'unchanged' if ok else 'CHANGED'}")
        print(f"ch{n:02d} {old.split('/')[-1]} -> {new.split('/')[-1]}: " + " ".join(line))
    print("RESULT", "same results for every chapter" if not bad else f"{bad} difference(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main([int(x) for x in sys.argv[1:]]))
