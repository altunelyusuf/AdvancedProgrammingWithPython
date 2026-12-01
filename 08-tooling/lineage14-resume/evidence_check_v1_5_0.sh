#!/bin/bash
# evidence_check 1.5.0 (Lineage14, 2026-12-01): adds case release25 (review record and release record of chapter 25). 1.0.0 to 1.4.0 stay as committed.
cd "$(dirname "$0")/../../07-lineage/reports" || exit 1
case "$1" in
 release25)
  [ "$(grep -c '^| [0-9]* |' REVIEW_RECORD_ch25_Lineage14_v1_0_0.md)" -eq 12 ] || exit 1
  for k in "SEN0414_Ch25_Threads_3e_v4_3_0.pptx" "page 9.115.0" "08-tooling/lineage14-resume/ch25_deck_final/" "08-tooling/lineage14-opening/ch25_page_9_115_0/" "story_repeat_1_25_read.log"; do grep -qF "$k" REPORT_Lineage14_ch25_release_and_review_v1_0_0.md || exit 1; done
  [ -f ../../03-materials/ch25/SEN0414_Ch25_Threads_3e_v4_3_0.pptx ] && [ -f ../../03-materials/ch25/page/sen0414_ch25_page_v9_115_0.html ] && [ -d ../../08-tooling/lineage14-resume/ch25_deck_final ] && [ -d ../../08-tooling/lineage14-opening/ch25_page_9_115_0 ] || exit 1
  ;;
 *) exit 2 ;;
esac
