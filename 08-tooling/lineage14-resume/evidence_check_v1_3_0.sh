#!/bin/bash
# evidence_check 1.3.0 (Lineage14, 2026-12-01): adds case page25 (page 9.115.0 of chapter 25). 1.0.0 to 1.2.0 stay as committed.
cd "$(dirname "$0")" || exit 1
L=../lineage14-opening/ch25_page_9_115_0
case "$1" in
 page25)
  grep -q "different 0" $L/abox_lambda_free_make.log && grep -q "Conforms: True" $L/shacl.log && ! grep -q "FAIL" $L/material.log && grep -q "EXIT 0" $L/page_test.log && ! grep -q "\[FAIL\]" $L/page_test.log && [ "$(grep -c '\[PASS\]' $L/page_test.log)" -ge 414 ] && grep -q "run-in-order item" $L/run_in_order.log && grep -q "0 open findings" $L/three_role_reading.log || exit 1
  [ -f ../../03-materials/ch25/page/sen0414_ch25_page_v9_115_0.html ] && [ -f ../../03-materials/ch25/page/sen0414_ch25_page_abox_v9_115_0.ttl ] && [ -f ../../03-materials/ch25/rdodi/sen0414_ch25_domain_abox_v1_0_1.ttl ] || exit 1
  python3 -I - <<'P'
import re, sys
raw = open("../../03-materials/ch25/page/sen0414_ch25_page_v9_115_0.html", encoding="utf-8").read()
vis = re.sub(r"<(script|style)\b.*?</\1>", " ", raw, flags=re.S)
sys.exit(0 if "runorder" in raw and not re.search(r"\blambda\b[^:\n]{0,40}:", raw) and not re.search(r"\bEveryday picture|\banalog(?:y|ies)\b", re.sub(r"<[^>]+>", " ", vis), re.I) else 1)
P
  ;;
 *) exit 2 ;;
esac
