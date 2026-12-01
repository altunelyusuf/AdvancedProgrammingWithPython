#!/bin/bash
# evidence_check 1.0.0 (Lineage15, 2026-12-01): command given to the evidence bridge; $1 = decks | sources
cd "$(dirname "$0")" || exit 1
case "$1" in
 decks)  python3 code_slide_standard_count_v1_0_0.py | tail -1 | grep -q "lacking outside ch11: 0" && [ "$(grep -c '=> 6/6' compliance_final_v1_0_0.log)" -eq 24 ] ;;
 sources) [ "$(ls page_logs/ch*_sources_clean_v1_0_0.log | wc -l)" -eq 10 ] && ! grep -l "\[FAIL\]" page_logs/ch*_sources_clean_v1_0_0.log && python3 meta_gap_measure_v1_0_0.py | tail -1 | grep -q "total to remove 0" ;;
 lambda) cd ../.. && python3 - <<'PY'
import re,glob,sys
sv=lambda p:[int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.",p)[0]]
n=0
for c in range(1,25):
    h=open(sorted(glob.glob(f"03-materials/ch{c:02d}/page/sen0414_ch{c:02d}_page_v*.html"),key=sv)[-1],encoding="utf8").read()
    h=re.sub(r"kappa lambda mu","kappa mu",h)   # the name of the Greek letter in a list of letter names (chapter 22)
    n+=len(re.findall("lambda",h,re.I))
sys.exit(1 if n else 0)
PY
 ;;
 *) exit 2 ;;
esac
