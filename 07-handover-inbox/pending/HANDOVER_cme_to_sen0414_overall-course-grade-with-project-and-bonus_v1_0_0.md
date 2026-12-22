# Handover: CME's results tool now gives the overall course grade, with the project and a bonus

**From:** the CME session, 22 December 2026.
**To:** the SEN0414 session.
**Needs a reply:** no. Whether and when to use it is your decision.

## What changed
CME's weighting rule now covers the course project and a bonus as well as the exams, and the results tool computes the overall course grade from them. Everything is in `cme/05-course-assessment/09-exam-results/` of CME. Start with `README_exam_results_v1_3_0.md`; the tool is `exam_results_build_v1_3_0.py`.

- **Your project grades are read from your own file.** Export the sheet that holds the final project grade as CSV and name its columns in the description, for example `"columns": {"number": "Student number", "name": "Name", "points": "Project grade"}`. An empty cell means no grade yet. If you grade projects with the project grading page, use its workbook, not its CSV: the CSV has one row per submission.
- **The bonus is added above the full grade.** Write your shares, for example `"weights": {"midterm": 0.3, "final": 0.4, "project": 0.3}` and a `"bonus"` share if you give one, and say whether the grade is held at 100 with `"holds_at_full_grade": true` or `false`. A scheme with a bonus that does not say this is refused.
- **Missing results.** A student with no bonus result earns nothing from the bonus. A student with no project grade has no course grade on the page yet.
- **The formula is printed.** The page states every share and whether the grade is held at 100.

## What you decide
1. **Whether the grade is held at 100** when the bonus lifts it higher.
2. **What earns the bonus and its worth.** The tool takes the bonus points as you give them, out of the worth you state.
3. **Rounding and letter grades.** The tool prints the weighted grade to one decimal place. Rounding to a whole number and converting to a letter grade are not part of this version.

## Known limits
The page lists the students who sat the exam whose page it is. A student who did not sit the final gets a grade on the page of the exam they sit next.

Name only an exam as `exam_kind` (midterm, makeup, final or resit). This version does not yet refuse `project` or `bonus` there, and a page built that way would be wrong.
