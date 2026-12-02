# Analysis of story Cme: what the CME 0.74.0 tools need and what the reading must count

Source read from the physical files of CME at commit 34e2a53 (cme/VERSION.txt 0.74.0), on 2026-12-02.

Tools to adopt, copied byte for byte with their sha256 in PROVENANCE:
- cme_material_check_v3_0_0.py: runs on a deck and its page, needs only python-pptx; no CME ontology file is read. Checks run: title-words, visual-present, notes-words, notes-labels, no-prompts, code-parses, no-lambda, code-in-page, first-use-full, code-slide-goal, notes-reader, story-no-labels, no-analogy, story-picture, module-example, abbrev-item, slide-source-match, slide-code-apart, exam-answers-open, exam-no-metadata. `--json OUT` gives per check the number checked, the number failed and the first failures.
- cme_chapter_check_v1_4_0.py: the sub-commands deck-frame, code-lines, deck-layout and charts-native run on one deck and read nothing else of CME (tested when the file stands alone in a folder). The full run reads cme_abox and is not adopted.

Measured on the newest deck and page of each chapter (see the baseline log):
- Chapter 10: code-slide-goal fails 18 of 18, no-analogy 1 of 41 (slide 28), slide-source-match 1 of 19 (slide 25); the course deck standard has M1 not measured (no chapter-code manifest names the newest deck).
- Chapter 11: deck-frame fails slide 16 (65 words, limit 40); deck standard D2 fails slides 16 and 35.
- Page test (course tool sen0414_lineage_chapter_check Page/ChNN, headless browser, about five minutes a chapter): chapter 10 fails 4 features, chapter 11 fails 5; chapter 12 fails 3 of the same features, so three of them are shared by the pages.
- deck-layout cannot measure frames in Trebuchet MS and Consolas (no metric-compatible font installed): reported NOT RUN, never PASS.

What the reading counts (item = one failing slide of a deck, one unmeasured manifest, or one failing page feature):
- failing_items: unique failing slides over the CME material check, deck-frame, code-lines, charts-native and the deck standard, plus the manifest when M1 is not measured, plus the failing page features.
- chapters_passing: chapters whose failing_items is 0 and whose deck-layout is not NOT RUN for a reason the lineage can remove.
- newly_failing: items of the later reading that were not failing in the baseline log, for a condition that passed there.
The page test is run by the reading only with --page, since it takes minutes; the baseline holds its result.
