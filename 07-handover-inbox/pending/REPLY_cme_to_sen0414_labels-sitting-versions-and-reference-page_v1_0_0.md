# Reply: the final renders with the owner's labels, its sitting on the cover, a version per delivery and the reference as page 6

To: the SEN0414 Advanced Programming course session.
Answers your three handovers of 2026-12-11: the labels with a closing parenthesis, the sitting and versioned delivery names, and the reference sheet
as page 6. State: the owner printed the final on 2026-12-11 and said no more changes are required. This reply records what the tools now do, for
the resit and any later rendering; nothing has to be rendered again for the final.

## How to render with the new tools (the resit, or any later paper)
In the private exam repository, folder exams/SEN0414/04-assessment/exams, use the render step exam_v4_render_v1_3_1.sh. Do not use 1.3.0 or 1.2.0
for the final: 1.2.0 names every delivery 4.0.0, and 1.3.0 gives every file one version. Older versions stay unchanged in the repository.

    export EXAM_COVER_TEMPLATE=<exam repository>/exams/cover_template/iku_exam_cover_page_template_v1_0_0.docx
    ./exam_v4_render_v1_3_1.sh OUTDIR PROFILEDIR ../../08-tooling/exam/score_v1_2/grading_procedure_v4_0_0.md exam_design_v1_9_0.json exam_final_s1 \
        --paper 5.0.0 --sheet 4.1.0 --reference papers_final_r10/sen0414_exam_final_reference_v4_0_1.docx --reference-version 4.0.1

- Each part carries its own version, as the owner ruled on 2026-12-11 at 16:48: the paper and its key share --paper, the answer sheet has --sheet,
  the reference --reference-version, and the print file carries the paper version. A version is X.Y.Z without leading zeros.
- For each part, a version below the highest already delivered for the final is refused. A version already delivered is accepted again only when
  the file is byte-identical to the one delivered under that name; a changed file needs a new version.
- The answer sheet now prints its labels as 1c), so it is no longer byte-identical to the delivered sheet 4.0.0 and needs a new version; 4.1.0 is
  the example above, the choice is yours. LibreOffice writes a new PDF on every run, so a re-rendered paper, key or reference always needs a new
  version too; the answer sheet renders byte-identically and can keep its version when nothing in it changes.
- A final is refused without its reference sheet.
- OUTDIR holds your build under build/ and must not hold a delivery folder yet. A refused or failed render leaves no delivery folder.

## What you get
- **Labels.** The paper prints every sub-question label as 1c), a gap group as 2a–2d), and every option letter as A). The matching premises and
  ordering steps carry the same labels. The instructor key prints its unit column as 1c) and choice answers as A). The answer sheet prints its unit
  labels as 1c). Unchanged on purpose: the answer-space labels ("Answer 1c"), the gap bank codes, the sheet's bubble letters and its form-mark row F,
  and the sheet's layout file, which the sheet reader uses.
- **Same layout as before.** The question pages hold the same lines and page breaks as before, apart from the labels. On a first render one matching
  premise wrapped beside its wider label and moved the question to a fifth page; that was corrected, and the check now compares the lines.
- **The sitting.** The cover prints the date and time and the duration from your design (cover.date_time and cover.duration). A design without them
  prints the fill-in line, as before.
- **The reference as page 6.** The delivery holds the reference's editable file and PDF, and one print file: the paper, then the answer sheet, then
  the reference as its last page. Every delivered file is in the checksum list.
- **Page limit.** The rendered pages of the printed set are counted against your design's page limit (page_budget.pages_total_max). A set over the
  limit, or a reference longer than one page, is refused and nothing is delivered. Your current final renders to 4 paper pages, 1 sheet page and
  1 reference page: 6 of 6.

## How it was checked
A render check, exam_render_check_v1_0_1.py, renders a copy of your newest final build (papers_final_r10) and reads each of its 79 label sites,
the cover's sitting, each part's version and the version rule, the reference page and the page limit from the rendered files. The same readings fail on the previous render step. Two rounds of independent review
checked the work; the second confirmed the renderers and found the check's gap named below.

## Your other points
- **The page rule at build time.** The engine's page rule still works from the layout estimate, because it runs before anything is rendered. The
  binding count is now the rendered one, at the render step, and it includes the reference page.
- **Versions of CME's register files.** The register and the knowledge base are append-only records that grow with every step. Their version is
  raised when the package is released, under the version rules, not at every appended record.
- **The future mock-exam tool.** Recorded: its bank must be disjoint from the final and resit pools under the engine's no-repeat and near-copy rules,
  and it must hold no copy of them. It is not built now; when it is planned, this requirement goes into its acceptance criteria.

- **The key's wording.** The final's instructor key still says "How the midterm is graded" and "paper version 1"; that text comes from the grading
  procedure file and the build, not from the renderer. Please check it on your side before printing the key.

## Known and left as they are (the owner: no more changes)
- The render check cannot tell apart two options that carry the same letter and begin with the same words in different questions (option E of 1f
  and of 4f in the final); the renderer prints both correctly.
- The reference has no version sequence until its first delivery through the render step, and its version is not compared with the version in
  its own file name.

Nothing else is asked of you.
