#!/usr/bin/env python3
"""materials_record_decks 1.0.0 (Lineage 16, 2026-12-01): writes the next version of the SEN0414 materials record so that the entry of each chapter's deck
(sen0414:Deck_ChNN_3e) names the file of the newest deck of that chapter under 03-materials/chNN.

  materials_record_decks_v1_0_0.py write      write the next minor version beside the newest record (the older versions stay)
  materials_record_decks_v1_0_0.py check      print, for each chapter 1..25, the deck file the record names and the newest deck; exit 1 on a difference

Only the fileInPart of each deck entry and the record's own version statements and comment change. Run from the repository root."""
import glob, os, re, sys

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.", f)[-1]))
REC = lambda: sorted(glob.glob("03-materials/sen0414_materials_v*.ttl"), key=SV)[-1]
DECK = lambda n: sorted(glob.glob(f"03-materials/ch{n:02d}/*.pptx"), key=SV)[-1]
ENTRY = lambda n: re.compile(r"^(sen0414:Deck_Ch%02d_3e a .*?)(cme:fileInPart \")([^\"]+)(\")" % n, re.M | re.S)


def check(text):
    bad = 0
    for n in range(1, 26):
        m = ENTRY(n).search(text)
        named = m.group(3) if m else None
        want = DECK(n)
        ok = named == want
        bad += 0 if ok else 1
        print(f"ch{n:02d} record names {named}  newest {want}  {'ok' if ok else 'DIFFERENT'}")
    return bad


def write():
    old = REC(); text = open(old).read()
    a, b, c = SV(old); new = f"03-materials/sen0414_materials_v{a}_{b + 1}_0.ttl"
    for n in range(1, 26):
        m = ENTRY(n).search(text)
        text = text[:m.start(3)] + DECK(n) + text[m.end(3):]
    v_old, v_new = f"{a}.{b}.{c}", f"{a}.{b + 1}.0"
    text = text.replace(f'owl:versionInfo "{v_old}"', f'owl:versionInfo "{v_new}"', 1)
    text = text.replace(f"materials/{v_old}>", f"materials/{v_new}>", 1)
    text = text.replace("owl:priorVersion <http://example.org/sen0414/materials/%s>" % f"{a}.{b - 1}.0", "owl:priorVersion <http://example.org/sen0414/materials/%s>" % v_old, 1)
    text = text.replace(f'dcterms:identifier "sen0414_materials_v{a}_{b}_{c}"', f'dcterms:identifier "sen0414_materials_v{a}_{b + 1}_0"', 1)
    text = text.replace('rdfs:comment "', f'rdfs:comment "{v_new} (Lineage16, ST_L16_Record_Decks) names the file of the newest deck of each chapter 1 to 25 in its deck entry (fileInPart); the renewalStatus text of those entries describes the first build of each deck. ', 1)
    open(new, "w").write(text); print("wrote", new)
    return new


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "write":
        write()
    elif len(sys.argv) == 2 and sys.argv[1] == "check":
        sys.exit(1 if check(open(REC()).read()) else 0)
    else:
        sys.exit(__doc__)
