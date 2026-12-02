# Analysis of story Pages (pages of chapters 10 and 11), 2026-12-02

Read from the files: the page test runner of the course (sen0414_lineage_chapter_check_v1_2_0.py, which pins page test 9.37.0), the page tests 9.37.0 to 9.44.0 (their header notes), the pages (chapter 10 page 9.28.0, chapter 11 page 9.35.0, both on template 9.58.0) and the output of four runs (page test logs of 2026-12-02).

## Root cause of the 9 failing features (4 in chapter 10, 5 in chapter 11)
The course runner pins page test 9.37.0. The pages are built to template 9.58.0 and to owner rulings that the later tests 9.38.0 to 9.44.0 carry (test headers):
- 9.39.0: story fact row = the one READ link; the labels WHO, WHERE, WHEN are not printed (owner's rule of storytelling as prose). Test 9.37.0 still demands them: failing feature "story fact row" (both chapters).
- 9.42.0: the top menu has the run-in-order item (nine tabs). Test 9.37.0 demands the eight old labels: failing feature "one top menu" (both chapters).
- 9.43.0: example checks count only the concepts a page shows, leaving out the book-structure concepts the page hides (XMETAIDS). Test 9.37.0 counts them: failing features "edited code really runs" (both chapters) and "New question makes a question that checks correctly" (both chapters), and chapter 11 "written question bank".
So the 9 failing features are 9.37.0 expectations that contradict later rulings; they are not page defects.

## Check with the newest test (9.44.0), same pages, unchanged
Chapter 10: 412 features pass, 0 fail; chapter 11: 416 pass, 0 fail. The run still ends FAIL in both because one widget, w-PracticeQuestions (a book-structure concept that the page hides), times out: the widget loop of the test (around line 826) was not given the XMETAIDS exclusion that 9.43.0 gave to the example checks.

## Work
1. A change request (CR22_NewestPageTest): the page reading uses the newest page test, with the widget loop leaving out the hidden book-structure concepts, as 9.43.0 already does for the example checks.
2. Build: page test 9.45.0 (a new file; ONE change: that exclusion in the widget loop), runner of the course 1.3.0 pinned to it, reading tool 1.2.0 calling it; all under 08-tooling/lineage22-pages.
3. Verify: the pages of chapters 10 and 11 pass completely under 9.45.0; a control chapter (12) passes as before, and a page with a deliberately broken visible widget still fails (the exclusion weakens no check on shown concepts).
4. Review by a separate agent. The pages themselves are not changed.
