#!/bin/bash
# runs the page test of the current pipeline on one page; log kept beside the page's other test files
N=$1; V=$2; export PAGE_VER=$V CME_REPO=/tmp/cmepin
D=08-tooling/ch$N-page
RESULTS=$D/test_results_v${V}_closure.json python3 -W ignore 08-tooling/sen0414_page_test_v9_44_0.py $N > $D/page_test_v${V}_closure.log 2>&1
echo "ch$N EXIT $?" >> $D/page_test_v${V}_closure.log
