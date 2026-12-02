# Task Tool of story Deck10: cme_gap_reading 1.1.0

Repairs of the review of story Cme (08-tooling/lineage22-cme/review_Cme_2026-12-02.txt), all checked:
1. A deck check or the deck standard that crashes or prints no result line: NOT RUN. Tested with a repository whose deck standard script is missing: `NOTRUN ... only 0 of its 13 rule lines ... (exit code 2)`, not a pass.
2. A rule the deck standard could not measure keeps its own name (M1 stays `chapter-code manifest M1`).
3. NOT RUN lines and page features are no longer cut.
4. The usage text explains CME, M1, D2, deck-frame, code-lines and the manifest, says that --out writes one file, and what --page-log does.
5. The page item line is `ITEM chNN page FEATURE`.
Not repaired (known limit): deck-frame names only its first failing slide.
Correction of a loose sentence of the analysis note of story Cme (the note stays unchanged): chapters_passing counts a chapter with no failing item; NOT RUN checks (deck-layout on two fonts without a metric-compatible font) are listed, not decided.

New in 1.1.0 (change request CR22_NoFirstBalloon, register 1.326.0): the CME clause that a code slide balloon starts with First is not counted; such slides are listed as CONFLICT. A slide that also fails another condition (25, 28) stays an item.

Run against the baseline of 2026-12-02 (reading_tool110_vs_baseline_2026-12-02.log): 30 baseline items - 16 recorded conflicts = 14 items (ch10 7, ch11 7), newly_failing=0, conflicts=16, notrun=2. The restated baseline is 14 items.
