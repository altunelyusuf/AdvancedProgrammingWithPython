#!/bin/bash
# evidence_check 1.6.0 (Lineage14, closure stories, 2026-12-01): cases guards, pagetest, matchingcode, links, storyrepeat, ownversions.
# Each case recomputes from the files; it does not read the builder's report. Run from the repository root (the bridge's workspace).
cd "$(dirname "$0")/../.." || exit 1
C=08-tooling/lineage14-closure
case "$1" in
 guards)
  python3 $C/guard_listing_v1_0_0.py c4e8d4b "Lineage14" '^(03-materials/ch2[1-5]/|08-tooling/|07-lineage/|mv_|release25_done_extra|VERSION|MANIFEST|PUBLISH|03-materials/sen0414_materials)' '^(04-assessment|05-projects|06-quality|03-materials/ch(0[1-9]|1[0-9]|20)/|08-tooling/ch(0[1-9]|1[0-9]|20)-)' | grep -q "^RESULT CLEAN" || exit 1
  grep -q "^RESULT CLEAN" $C/guard_listing.log && grep -q "lineage commits: [0-9]" $C/guard_listing.log
  ;;
 pagetest)
  for p in "21 9_111_0" "22 9_112_0" "23 9_113_0" "24 9_114_0"; do set -- $p; f=08-tooling/ch$1-page/page_test_v${2}_closure.log; [ -f $f ] && [ "$(grep -c '\[FAIL\]' $f)" -eq 0 ] && [ "$(grep -c '\[PASS\]' $f)" -gt 400 ] && tail -1 $f | grep -q "EXIT 0" || exit 1; done
  f=08-tooling/lineage14-opening/ch25_page_9_115_0/page_test.log; [ "$(grep -c '\[FAIL\]' $f)" -eq 0 ] && [ "$(grep -c '\[PASS\]' $f)" -gt 400 ] && tail -1 $f | grep -q "EXIT 0" || exit 1
  grep -q "Pages passing: 5 of 5" $C/page_test_summary.log
  ;;
 matchingcode)
  n=0
  for s in "21 chapter_code_ch21_v1_1_0 SEN0414_Ch21_*_v4_3_2 9_111_0" "22 chapter_code_ch22_v2_2_0 SEN0414_Ch22_*_v4_3_2 9_112_0" "23 chapter_code_ch23_v1_2_0 SEN0414_Ch23_*_v4_3_2 9_113_0" "24 chapter_code_ch24_v1_2_0 SEN0414_Ch24_*_v4_3_2 9_114_0" "25 chapter_code_ch25_v1_3_0 SEN0414_Ch25_*_v4_3_0 9_115_0"; do set -- $s
   python3 $C/matching_code_v1_0_0.py 03-materials/ch$1/page/$2.json $(ls 03-materials/ch$1/$3.pptx) 03-materials/ch$1/page/sen0414_ch$1_page_v$4.html | grep -q "^RESULT MATCH" && n=$((n+1)); done
  [ $n -eq 5 ]
  ;;
 links)
  [ "$(grep -c '^== SEN0414_Ch2' $C/story_links.log)" -eq 5 ] && grep -q "READING OF THE FINDINGS" $C/story_links.log && grep -q "story slides 6; without licence credit \[\]" $C/story_links.log && grep -q "ch23 slide 26" $C/story_links.log && grep -q "ch24 slide 12" $C/story_links.log && grep -q "github.com" $C/story_links.log
  ;;
 storyrepeat)
  python3 08-tooling/sen0414_story_repeat_check_v1_0_0.py 21 25 | grep -q "^RESULT CLEAN" || exit 1
  L=08-tooling/lineage14-measure/story_repeat_21_25.log
  [ "$(grep -c '^shared name' $L)" -eq 4 ] && grep -q "READING OF THE FOUR SHARED NAMES" $L && grep -q "4 shared names, 4 read, 4 recorded as different stories" $L
  ;;
 ownversions)
  for c in 21 22 23 24 25; do [ "$(ls 03-materials/ch$c/page/sen0414_ch${c}_page_v*.html | wc -l)" -eq 1 ] || exit 1; done
  [ "$(grep -c '^FAIL 03-materials/ch2[1-5]/page' $C/version_check.log)" -eq 5 ] && grep -q "^exit 1" $C/version_check.log || exit 1
  python3 -c "
import rdflib,re,os,sys
g=rdflib.Graph(); g.parse('03-materials/sen0414_materials_v1_56_0.ttl')
fs=[str(o) for o in g.objects(None,rdflib.URIRef('http://example.org/cme#fileInPart')) if re.search(r'ch2[1-5]/page/',str(o))]
sys.exit(0 if len(fs)==5 and all(os.path.exists(f) for f in fs) else 1)"
  ;;
 *) exit 2 ;;
esac
