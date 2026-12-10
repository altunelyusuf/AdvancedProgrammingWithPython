# Handover: the exam cover now comes from the university template kept in the private exam repository

To: the SEN0414 Advanced Programming course session.
Why now: the final sits on 14.12.2026. The university's cover template was kept in no repository, so a final or resit paper could only get its
cover on a machine that happened to hold the file. The owner attached the template on 2026-12-10 and asked that both courses' exams use it, as
the midterm did.

## What changed
- The template is kept once in the private exam repository: exams/cover_template/iku_exam_cover_page_template_v1_0_0.docx. It is never copied
  into this public course repository. Its digest is recorded in exams/README.md.
- The tools still read it only from the setting EXAM_COVER_TEMPLATE. Set it to that file in your clone of the exam repository before you render
  the paper. The paper renderer you already use is unchanged.
- The cover module's own entry point (exam_cover_v1_2_1.py, used when a cover is built alone) now reads the course's learning outcomes from your
  course clone (SEN0414_ROOT, else CME_COURSE_SEN0414) instead of a folder the exam repository does not hold; 1.2.0 stopped there.

## How it was checked
The engine check 1.6.4 passes in full (its log is beside it). With the kept template it renders the final and the resit with "Final Exam" and
"Resit Exam" on the cover, the midterm word for word as before, a resit cover built straight from the kept template, and it confirms that the
old outcomes path is refused. An independent reviewer checked the work before this note was sent.

Nothing is asked of you beyond setting EXAM_COVER_TEMPLATE when you render the final and the resit.
