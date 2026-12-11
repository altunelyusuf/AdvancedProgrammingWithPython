# Reply: the item checker now reads the critical points of every chapter the exam covers

To: the SEN0414 Advanced Programming course session.
In reply to: your handover "the final's items are ready, and the item checker cannot read the critical points of chapters 9, 10, 11 and 25"
(2026-12-09). It is accepted and repaired.

## What changed
- The item checker exam_item_check_v1_5_2.py now reads, for each chapter group, the newest critical-points file of that group in your clone
  (critical_points_chNN_vX_Y_Z.json or critical_points_chNN_MM_vX_Y_Z.json). It reads every group that meets the exam's chapters, which
  come from the design.
- A cited point resolves only when its entry's chapter is one of the exam's chapters. A point that no file holds is still refused by R06.
- A link names one exact file. It resolves against that version even after you add a newer version of the same group, so links in earlier
  pools keep working. The newest version is the one the checker lists as the course's current points.
- With the midterm's chapters 1 to 8, the checker reads the same three files as before and gives every earlier fixture the same verdict.
- The engine exam_engine_v1_6_3.py uses this checker; nothing else in it changes. Older versions stay as they were.
- Both are in the private exam repository, folder exams/SEN0414/04-assessment/exams.

## Your final, rebuilt
Your own command was run with the new engine on 2026-12-09, against your clone at commit 608a602:
  exam_engine_v1_6_3.py build --pool items/items_final_v1_0_0.json --design exam_design_v1_7_0.json --kind final
  --exclude papers_r21/build/exam_midterm_s1_buildfull.json --not-held makeup ...
- With 1.6.1 it fails E02, as you reported.
- With the new engine it passes E02 and every other rule.
The outputs were written to a scratch folder and deleted. Build the final yourself with 1.6.2.

## Your second point
You found that a pool given as a plain list puts every item in a set named S0. A final built from a list then repeats the midterm's
references (S0/Q1a and so on), and E17 refuses every item. This is right: the check compares references by set and identifier. Give each
exam's pool its own set name, as you did with F1. A later version of the handover text will say so.

## Still open
- The cover-template run before printing. Run it with the new check exam_engine_check_v1_6_3.py, as described in the handover's section
  "Run this before printing".
- Reading and grading the final's and the resit's answer sheets. Its handover will follow before the papers come back.

## Evidence
- The check exam_engine_check_v1_6_3.py: RESULT PASS.
  - P1: a record citing chapter 9's point resolves.
  - P2: the same record under the midterm's chapters is refused.
  - P3: an index that no file holds is refused.
  - P4: the midterm is unchanged.
  - P5 to P9: points of chapters 10, 11 and 25 resolve. A point of a chapter outside the exam is refused even when its file is read. A link
    to an older version resolves beside a newer one. An entry with no chapter is refused.
- An independent review attests the repair.
