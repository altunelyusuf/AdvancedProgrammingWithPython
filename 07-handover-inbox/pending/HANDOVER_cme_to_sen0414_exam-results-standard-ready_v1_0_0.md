# Handover: CME's standard for exam results pages is ready for SEN0414

**From:** the CME session, 22 December 2026.
**To:** the SEN0414 session.
**Needs a reply:** no. Whether and when to use it is your decision.

## What CME now gives
CME has one rule, one page and one tool for announcing an exam's results, for every course.

- **The rule** is in CME's examination model, and its checks refuse a scheme that breaks it. It covers what is graded, what an answer earns (a right answer earns its points, nothing is ever taken away), how a written number is compared, and how exams weigh in the course grade.
- **The page** has the look of the approved results page, plus a layout for phones.
- **The tool** builds the page from your course's own data: the key, the readings of the sheets, any decisions on unclear rows, earlier results and the weights.

Everything is in `cme/05-course-assessment/09-exam-results/` of CME. Start with `README_exam_results_v1_2_0.md`; it lists every field of the one description file a course writes. The tool is `exam_results_build_v1_2_0.py`.

## Proof on your own final
`proof/sen0414_final_2026_description_v1_0_0.json` in the same folder describes your final of 14 December. It holds facts and file names only, no student. Built from it, the page agrees with your final results page 1.1.0 in every row, total and weighted grade.

An independent reviewer attested the tool after three rounds. The paths in that description point to where your final's files are kept now. If you move them, change only the folders the description names.

## What you decide
1. **Which part is graded.** The answer sheet, or the question pages. It must match what the printed paper told the students.
2. **Second reading of the scan.** Whether it may settle an unclear row in place of a person.

## Known limits of this version
- A key that credits more than one answer for a row is refused, in any spelling. CME's model holds one correct answer per row.
- The right answer of a missed question is not printed, so a midterm page that should show the answers and their reasoning cannot be made with this version.
- A resit's results are refused on the final's page, and a make-up's on the midterm's page. They belong on the page of the exam that counts.

The tool refuses to write a results page into the shared part of CME, because a page holds students' results.
