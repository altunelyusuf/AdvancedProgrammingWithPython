#!/bin/bash
# evidence_check 1.0.0 (Lineage15, 2026-12-01): command given to the evidence bridge; $1 = decks | sources
cd "$(dirname "$0")" || exit 1
case "$1" in
 decks)  python3 code_slide_standard_count_v1_0_0.py | tail -1 | grep -q "lacking outside ch11: 0" && [ "$(grep -c '=> 6/6' compliance_final_v1_0_0.log)" -eq 24 ] ;;
 sources) [ "$(ls page_logs/ch*_sources_clean_v1_0_0.log | wc -l)" -eq 10 ] && ! grep -l "\[FAIL\]" page_logs/ch*_sources_clean_v1_0_0.log && python3 meta_gap_measure_v1_0_0.py | tail -1 | grep -q "total to remove 0" ;;
 *) exit 2 ;;
esac
