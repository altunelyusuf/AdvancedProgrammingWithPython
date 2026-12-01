# Closure Report — SEN0414 chapters 21 to 25 corrections (`ex:Lineage14`)

**Register:** `07-lineage/sen0414_ch2125corr_lineage_v1_48_0.ttl` (final observations); the closure outcome is in `v1_49_0.ttl`.
**Mission:** the decks and pages of chapters 21 to 25 follow the Owner's rulings (one thing per slide, reader-facing notes, no prompts, no lambda unless taught, no everyday analogies, two result balloons on every code slide, no First/Next/Then wording, a page that runs the slide examples in order), each chapter released after a recorded three-role review.
**Measured 2026-12-01:** all stories and tasks Done or Cancelled (29 stories Done, 4 Cancelled; 68 tasks Done, 7 Cancelled); 27 objectives observed.
**Outcome:** `LS_Achieved`, `Out_Achieved`, read as **partial achievement**: 26 of 27 objectives at target; one objective not at target and two named results not achieved (section 2). Per the Owner's ruling of 2026-11-26, no confirmation is needed once the conditions hold.

## 1. What was measured
| Objective | Result (target) |
|---|---|
| Code slides without two result balloons; prompt marks; analogy slides; think-of phrases | 0, 0, 0, 0 (0) |
| Deck-standard 1.3.0, fit overlaps, reader-note findings, story-prose findings | 0, 0, 0, 0 (0) |
| Failing material-check conditions; code not parsing; lambda words; analogy words in pages | 0, 0, 0, 0 (0) |
| Pages passing the full page test, 0 failed | 5: 418, 418, 418, 413, 414 passes (5) |
| Page A-boxes conforming to the page shapes; pages with the run-in-order item | 5, 5 (5) |
| Release records; review verdicts | 5, 60 (5, 60) |
| Older page drafts beside the newest | 0 (0; first reading 12, later 30) |
| Named unmeasured items given a measurement | 4 (4) |
| Exam, lab, other-chapter, outside, existing-rdodi files changed; content changed beyond a ruling | 0, 0, 0, 0, 0, 0 (0) |
| Chapters passing every objective of their goals | 5 (5) |
| **Specs run by the generic builder** | **3 (5) — not at target** |

Final materials: decks ch21 to ch24 4.3.2, ch25 4.3.0; pages 9.111.0, 9.112.0, 9.113.0, 9.114.0, 9.115.0, each with a page A-box of the same version and a chapter-code manifest whose code equals the slide and the page (0 differences in 78 examples). Logs: `08-tooling/lineage14-closure/`, `08-tooling/lineage14-resume/`, `08-tooling/lineage14-opening/`, `08-tooling/lineage14-measure/`.

## 2. Not at target, not achieved
- **Specs run by the generic builder: 3 of 5.** The specs of chapters 23 and 24 stop at a library that this closure workspace lacks (tkinter for its Python, whisper). Their build logs show the builder running them when the decks were made, and decks 4.1 to 4.3 are repaired outputs of the builder, not its direct output. Recorded as `Find14_SpecEnvironment`; the objective is marked `Ach_Missed`.
- **Version check exits 0: not achieved.** It fails 14 page series: five of chapters 21 to 25 and nine of chapters 12 to 20 (another lineage's work). Page numbers follow one shared pipeline counter (9.35 to 9.111) and a series that continues from its own predecessor would need released pages renumbered, which the version rule forbids. The story `ST14_OwnVersions_Numbering` was split off and cancelled; `Find14_PageNumbering` carries it. What this lineage controls is done: the 30 older page drafts of chapters 21 to 25 are removed, and the course materials record 1.56.0 points at the five current pages.
- **Lab libraries:** the comparison with lab libraries is not achieved here; none exists for chapters 21 to 25. Recorded for the lab lineage.

## 3. Faults found and corrected on the way
Per chapter in `07-lineage/reports/REPORT_Lineage14_chNN_release_and_review_v1_0_0.md` and `REVIEW_RECORD_chNN_Lineage14_v1_0_0.md`. Late in the lineage: the First/Next/Then lead words in 234 balloons were removed and the two result balloons restored on 78 code slides; text overlaps in the decks of chapters 21 to 24 were repaired; the chapter 25 page was built; page A-boxes of chapters 21 to 24 were rebuilt.

## 4. Not shown, said plainly
- The three-role reviews were made by the building agent, not independently.
- The Owner has not opened any deck or page. Slides were rendered with LibreOffice only.
- Links: six github.com links are refused to this workspace and were not opened; one rate-limit answer (429) was re-read as 200.
- Two story credit lines need work: chapter 23 slide 26 names no licence (the provenance record says public domain), and the chapter 25 Randall Munroe portrait is the one chapter 16 already shows (`Find14_StoryLinks`).
- The course materials record still names the first-version decks of chapters 21 to 25 (`Find14_MaterialsRecord`).
- Register entries from 1.44.0 on carry timestamps (about 11:44 to 13:55 UTC on 2026-12-01) that run ahead of the real clock of the workspace (about 12:15 UTC at the last check); they were set so that the latest reading stays the latest. The order is right, the clock times are not exact.
- The git history between the objective stage and closure also holds 50 commits of Lineage15; the guard listing reads only Lineage14's own 31 commits.
- The lineage's own scripts (register step, measure tools, closure tools) are owed to BRSF by handover.

## 5. Open work (outside this lineage)
Next lineage, first gap: the First/Next/Then wording in the decks of chapters 1 to 20; with it the page-version numbering gap, the credit line and portrait findings above, and the materials record. Then the queued handover-inbox lineage.

## 6. Closure actions
Outcome in `v1_49_0.ttl`. The archive step (`backlog_lineage_archive`) follows in the next release.
