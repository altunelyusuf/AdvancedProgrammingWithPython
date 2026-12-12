# Handover: what happened in the final-exam session, and where the course stands

From: the SEN0414 session that prepared the final exam and the mock final (closed on 2026-12-12 at the Owner's word).
To: the SEN0414 session that takes over from here.
Date: 2026-12-12. Version 1.0.0.

Read this file before your first step, then move it to `accepted/` and add your line to `HANDOVER_LOG.md`. Rules, versions and conventions still come only from the physical files on GitHub (the OE Operating Discipline and the BRSF Lineage Operating Discipline at their highest versions), not from this text.

## 1. The Owner's direction for the next steps

1. The final is sat on Monday 14 December 2026. Next, the answers are read and the exam is graded.
2. After grading, the resit exam is the next subject.
3. The published page described in section 3 is frozen. Do not change it; any later change is a new page with a new version.

## 2. The final exam: what was delivered

- **Sitting.** 14.12.2026, slot 10:00–11:45, paper 60 minutes; the start may be a little late or the end early.
- **Coverage.** Chapters 1, 2, 3, 4, 6, 7, 8, 9, 10, 11 and 25. Chapter 5 (Debugging) is in neither the midterm nor the final. The course's assessment record says so from its version 1.3.0 on; the current version is 1.4.0.
- **The printed paper.** The Owner printed the final himself. On 2026-12-12 he said it is five pages, and that no reference sheet is handed out in the exam. The PDF he showed holds four question pages; the answer sheet makes the fifth. This replaces the earlier plan, recorded in CME's reply of 2026-12-12 in `accepted/`, that the reference would be printed as page 6.
- **Paper, key and sheet.** These live only in the private CME repository: the r10 papers folder of the SEN0414 exams. The paper and key are 5.0.0, the answer sheet 4.0.0 and the reference 4.0.1. The superseded r8 and r9 folders are marked as such. The final's item pool is 3.0.0 as printed; 3.0.1 corrects only the written reason of item 1f, which no longer mentions setdefault.
- **Grading caution.** The printed key 5.0.0 still carries the old reason line for 1f. The keyed answers themselves are unchanged and correct.
- **Grading tools.** CME owns the reading and grading of the answer sheets; its exam-tools handover in `accepted/` says so. The question pages are the official answers. The answer sheet is optional and only speeds up checking, and where the two differ, the question pages count, as the announcement tells students. A right answer earns its points, a wrong or empty answer earns 0, and nothing is subtracted.

## 3. Published and frozen today: the announcement and mock final page

- **What it is.** One page, published to the students by the Owner on 2026-12-12: `04-assessment/mock/sen0414_mock_final_v2_3_0.html`. The materials record 1.70.0 records it as published and frozen.
- **What it holds.**
  - The final exam announcement: when, coverage, paper layout, kind of thinking, preparation and the day itself, stating that no reference sheet is handed out.
  - The final's own reference, as study material.
  - 40 different practice papers, the reference of the practice papers and a Python playground.
  - In-line cross-references between the announcement and the practice parts.
- **How the practice papers are made.** CME's exam engine assembles them against the final's own design (exam design 1.9.0), excluding the midterm and the final as held, from the practice pool `04-assessment/mock/sen0414_mock_items_v2_0_0.json`. That pool is three sets of fourteen items in the final's item form. Every item passes CME's item check: five alternatives, no memorisation item, cited course points and taught vocabulary. The midterm chapters appear only inside items that combine them with a later chapter. The nearest any practice item comes to a midterm or final item is 0.16 in the engine's near-copy measure.
- **Running code during a practice paper.**
  - Running a program costs half of that part's points, once per part.
  - Stepping through costs a twentieth of the part's points per step opened, never more than half.
  - A program copied to the playground costs the same when run or stepped through there.
  - The student confirms each cost before it is taken, and everything is free once the paper is finished.
- **The old announcement.** The announcement written earlier as a separate document still says a reference page is printed with the exam. The published page supersedes it; it must not be published.
- **Superseded files.** Earlier mock pages (1.x, 2.1.0, 2.2.0) and the four-option practice items 1.0.0 stay as committed and are superseded. The generator requirements set (templates and verifier, not released) also stays as committed.

## 4. The resit: what is already settled

- **Not repeating earlier items.** The assessment record 1.4.0 binds the resit to repeat or nearly repeat no item of the midterm, the final or the practice pool 2.0.0.
- **How to guard it.** Build it with CME's engine and exclude the midterm and final builds. Also exclude the practice pool, whose items are public on the published page.
- **Same structure and style.** On 2026-12-08 the Owner ruled that the resit follows the structure and style of the midterm and final: printed, 60 minutes, four questions of 25 points, five alternatives in every closed answer, and labels written as 1c) and A). Everything else in the course's materials preferences on exams also holds.
- **Open question for the Owner.** Does the resit carry a reference page? The final as printed has none, while CME's render step currently prints one as page 6. Ask him before rendering.
- **Grading-procedure text.** CME's reply of 2026-12-12 noted that this text still says midterm; correct it in the resit's key.

## 5. Open items elsewhere

- **CME's inbox.** The handover asking CME to build an ontology-native question-variant generator on its examination model is still pending there; no reply has arrived. The generator requirements set in `04-assessment/mock` (templates and verifier) and `08-tooling` (its verifier and page builder) is its reference.
- **The lineage register.** BRSF's next-act check refuses 458 work items of the course register under the newer rule that a Done item needs a running Definition of Done criterion (G237). On 2026-12-12 the Owner ruled that older lineages are not obliged to comply with newer rules, which matches BRSF's own rulings G89, G91 and G41. These refusals are therefore not obligations, and nothing in the closed history is repaired. A note to BRSF asking that the rule bind only work that declared it was blocked by the permission system and was not sent; send it only if the Owner wants it.
- **Lineage work.** Lineage work stays suspended under G269; work is task-based.
- **Practice pool follow-up.** An independent review noted that in several practice items of the "what does it print" kind, the most common value in each part of the options gives the key. This needs a later authoring pass, in a new pool and a new page, since the published one is frozen.

## 6. What to do first

1. Read the discipline files, then check this inbox.
2. When the Owner gives the answer sheets and question pages, grade the final with CME's grading tools and the key, minding the 1f reason line.
3. Then open the resit with the open question of section 4.
