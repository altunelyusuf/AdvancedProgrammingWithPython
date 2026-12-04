#!/bin/bash
# usage: verify_deck25_v1_0_0.sh DECK MANIFEST  (run from the repository root; prints the verification of the chapter 25 deck from the files)
D=$1; M=$2
echo "# Verification run from the files on $(date -u +%F\ %T)Z: $D $M"
echo "## teaching check"; python3 08-tooling/lineage23-ch25/ch25_teach_check_v1_0_1.py $D $M $PWD/03-materials/ch25/page/sen0414_ch25_page_v9_115_0.html | head -3
echo "## deck standard 1.3.0"; python3 08-tooling/sen0414_deck_standard_check_v1_3_0.py 25 $D $M | tail -3 | cut -c1-200
for c in deck_layout_check_v1_0_0 deck_fit_check_v1_0_0 deck_notes_check_v1_0_0 sen0414_reader_notes_check_v1_0_0 sen0414_story_prose_check_v1_0_0; do echo "## $c"; python3 08-tooling/$c.py $D 2>&1 | tail -3 | cut -c1-220; done
echo "## rulings scan"; python3 - $D <<'P'
import re, sys
from pptx import Presentation
p = Presentation(sys.argv[1])
bad = [(r"^(First|Next|Then)\b", "lead word"), (r"think of|imagine|restaurant|pager|everyday|is like a|are like|as if", "analogy/think-of"), (r">>>", "prompt"), (r"\blambda\b", "lambda")]
n = 0
for i, s in enumerate(p.slides, 1):
    for t in [sh.text_frame.text for sh in s.shapes if sh.has_text_frame] + [s.notes_slide.notes_text_frame.text]:
        for pat, name in bad:
            if re.search(pat, t, re.I | re.M): print("slide", i, name, ":", t[:60].replace("\n", " ")); n += 1
print("ruling hits:", n)
P
echo "## examples run again from the manifest"; /home/claude/venv314_ch25_latest/bin/python - $M <<'P'
import json, sys, io, contextlib, os
m = json.load(open(sys.argv[1])); sys.path.insert(0, "08-tooling/lineage23-ch25/spec_v5_0_0"); ok = 0
for e in m["examples"]:
    buf = io.StringIO(); cwd = os.getcwd()
    try:
        with contextlib.redirect_stdout(buf): exec(compile(e["setup"] + "\n" + e["code"], e["id"], "exec"), {"__name__": "__main__"})
    finally: os.chdir(cwd)
    if buf.getvalue().strip() == e["expected"].strip(): ok += 1
    else: print("DIFF", e["id"], repr(buf.getvalue()[:80]), repr(e["expected"][:80]))
print("manifest examples reproducing their expected text: %d of %d" % (ok, len(m["examples"])))
P
