# Closure Report — SEN0414 chapters 1 to 25 under the rulings of 2026-11-27 (`ex:Lineage15`, urgent)

**Register:** `07-lineage/sen0414_ch2125corr_lineage_v1_40_0.ttl` (the closure outcome and the closure report record `ex:ClosureReport15`).
**Mission:** every chapter page and deck of SEN0414 meets the rulings of 2026-11-27 and 2026-11-24 (a Slide source code tab that runs the slide code in order, open exam answers, exam questions about the subject, no metadata question, no lambda unless taught, the chapter 11 code-slide standard, notes that address the reader).
**Outcome:** `LS_Achieved`, `Out_Achieved`, read as **partial achievement**: all 13 objectives are at target for chapters 1 to 24; the chapter 25 page is not part of this result.

## 1. What was measured (2026-12-01)
| Objective | Result (target) |
|---|---|
| Chapters whose page and deck meet all rulings | 24 (24) |
| Pages with the Slide source code tab; with open exam answers | 24; 24 (24) |
| Lambda constructs in the newest pages | 0 (0) |
| Code slides lacking the chapter 11 standard | 0 of 533 (0) |
| Notes addressing a presenter, chapters 1 to 8 | 0 (0) |
| Source metadata a rebuild still needs cleaned | 0 (0), read as the acceptance criterion states it |
| Files changed outside the named areas; content, exam bank, lab files, Lineage14 files | 0 (0) |

## 2. Not achieved, and why
- The chapter 25 page: its story was cancelled because that page is the work of Lineage14 (`ST14_Page_25`), which resumes next. Chapter 25's deck carries the standard.

## 3. Readings recorded as they are
- The source-metadata objective's label counts files that name the book terms (523); that count cannot be reproduced (634 tracked files name them today because earlier source versions are kept). The acceptance criterion was measured instead: 33 items for the clean-up before, 0 after.
- The lambda objective was read on the Owner's answer of 2026-12-01 as a construct of the language, not the name of the Greek letter in a chapter 22 list (change request `CR15_LambdaReading`, baseline 371 restated to 369).
- The CME material check's code-in-page condition still fails for chapters 4, 5, 12 and 20, as it did on their earlier pages (escape sequences in code); the earlier pages of chapter 4 were not re-run.

## 4. Lessons
- Observation names must be checked for collision before they are written: two of the new observations merged into earlier ones in register 1.37.0 and were repaired in 1.38.0.
- A measurement wording that counts a word as written can miss the ruling's meaning; read the objective's query against a sample before the work starts.
- Page data copied forward carries what the sources no longer have; clean sources, not the built page, and delete the keys, not blank them.
