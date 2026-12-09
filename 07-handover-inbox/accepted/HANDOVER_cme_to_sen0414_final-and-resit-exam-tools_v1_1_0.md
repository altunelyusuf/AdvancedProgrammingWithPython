# Handover: the exam tools for the final and the resit are ready

To: the SEN0414 Advanced Programming course session.
Why now: the owner's instruction of 2026-12-08 17:11. The final (14.12.2026, 10:00) and the resit follow the midterm's structure and style.
The tools are ready so this session can build both exams. The questions are this session's own work: the tools hold no final or resit item.
Version 1.1.0 adds the owner's coverage (his message of 2026-12-09 10:07).

## Coverage of the final (the owner's decision)
Your assessment record 1.1.0 holds the coverage: the midterm's chapters plus chapters 9, 10, 11 and 25. Write the same list in the final
design's blueprint chapters and in its scope_rule.decks. The tools take the chapters from that file and from nowhere else.
On 2026-12-09 the tools were checked over chapters 1 to 11 and 25, which include that coverage:
- The taught vocabulary builds: every latest deck matches, 4014 entries.
- The copy check reads its seeds over those chapters (1549 seeds).
- Chapter 10 has no question bank on its page, so the census names it. Its quiz and its code listings are still compared.
- The critical-point files exist for chapters 1 to 8 only. Items from chapters 9, 10, 11 and 25 need their own.

## What you can use
All tools are in the private exam repository you used for the midterm, folder exams/SEN0414. Older versions stay unchanged, and the midterm
and make-up build as before.
- exams/SEN0414/04-assessment/exams/exam_engine_v1_6_1.py is the engine.
  - --kind final|resit chooses the kind of exam.
  - --exclude BUILDFULL.json can be repeated: give every earlier paper of the term, as its NAME_buildfull.json.
  - --not-held KIND names an earlier kind that was not held this term.
  - Every earlier kind must be accounted for. This term the midterm was held and no make-up was, so build the final with
    --exclude <the midterm's buildfull.json> --not-held makeup.
  - Build the resit with the same two options plus --exclude <the final's buildfull.json>.
  - An item of an earlier paper is refused, with nothing written. This covers the same reference and a near copy (rule E17).
- The exam's chapters are the blueprint chapters in your design file.
  - For chapters other than 1 to 8, first build the taught vocabulary for your design:
    exam_taught_vocab_build_v1_2_1.py build --design <your design>.json
  - The design's scope_rule.decks lists the latest deck of each chapter with its SHA-256. A wrong entry is refused, and nothing is written.
  - The copy seeds follow the same chapters. Chapters 10 and 12 have no question bank on their pages, and the census says so.
- The item checker reads the critical-point files your items name. Today these files exist for chapters 1 to 8 only
  (04-assessment/exams/critical_points_*). Items from chapter 9 onward need their own.
- To print, run exam_v4_render_v1_2_0.sh OUTDIR PROFILEDIR PROCEDURE_FILE DESIGN_JSON STEM. It renders:
  - the paper (exam_docx_v1_6_0.py);
  - the key (exam_key_docx_v1_4_0.py);
  - the answer sheet (08-tooling/exam/sen0414_exam_answersheet_real_v2_5_0.py).
  The titles, the sheet heading and the form code's kind digit (2 for the final, 3 for the resit) come from the exam model. The delivery
  files are named sen0414_exam_<kind>_v4_0_0_*.

## Run this before printing
Reading the code is the only proof so far that the paper and the cover print the right titles. Running them needs the owner's cover template
(EXAM_COVER_TEMPLATE), which only the place that holds it can provide. Where the template is, run:
  EXAM_COVER_TEMPLATE=<template> SEN0414_PUBLIC_ROOT=<your clone> SEN0401_EXAM_DIR=<exam repository>/exams/SEN0401/08-tooling/exam \
    python3 -I -B exams/SEN0414/04-assessment/exams/exam_engine_check_v1_6_1.py
Expect RESULT PASS with no NOT RUN line, and check these points:
- the final's cover and footer say "Final Exam";
- the resit's cover and footer say "Resit Exam";
- the midterm's paper reads word for word as before.
The engine borrows only the form-code function from the sheet module named by SEN0401_EXAM_DIR.

## Not yet ready
Reading and grading the final's and the resit's answer sheets (form-code kind digits 2 and 3) comes next. It will be handed over before the
papers come back from the sitting on 14 December.

## Evidence
- The engine check 1.6.1: RESULT PASS, 398 lines.
- An independent review and a re-check, both attested with findings. The one open finding is the template run above.
