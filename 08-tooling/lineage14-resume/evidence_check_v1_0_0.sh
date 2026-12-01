#!/bin/bash
# evidence_check 1.0.0 (Lineage14 resumption, 2026-12-01): command given to the evidence bridge; $1 = deck25
cd "$(dirname "$0")/ch25_deck_4_2_0" || exit 1
case "$1" in
 deck25) grep -q "SUMMARY PASS=13 FAIL=0 NOT_MEASURED=0" deck_standard_v1_3_0.log && grep -q "RESULT CLEAN (0 findings)" overlap.log && grep -q "RESULT CLEAN" reader_notes.log && grep -q "RESULT CLEAN" story_prose.log && grep -q "VERDICT: PASS" notes.log && grep -q "RESULT: clean" layout.log && grep -q " 0 frame(s) overflowing" fit.log && ! grep -q "FAIL" material.log && grep -q "0 open findings" three_role_reading.log ;;
 *) exit 2 ;;
esac
