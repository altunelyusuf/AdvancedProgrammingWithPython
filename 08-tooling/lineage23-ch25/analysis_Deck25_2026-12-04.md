# Analysis of story Deck25: what the chapter 25 deck lacks and what the new deck holds

Read from the physical files on 2026-12-04: deck `SEN0414_Ch25_Threads_3e_v4_3_0.pptx` (42 slides), manifest `chapter_code_ch25_v1_3_0.json` (17 examples), the deck builder `08-tooling/chapter_deck_build_v2_11_0.py` and the spec of deck 4.0.0 in `08-tooling/ch25-deck/spec_v4_0_0`.

## What the owner reported, measured
- "Almost no explanations": the concept slides of the old deck (slides 5, 6, 13, 18, 27, 32, 33) each hold one sentence of 22 to 36 words and cover several sub-subjects at once; no slide explains one sub-subject. Measure `concept_slides_ok` = 0 of 17 (tool ch25_teach_check 1.0.1 on the old deck).
- "Source codes contain multiple lines and are hard to understand and execute": the 17 examples have 7 to 18 lines each (all 17 over the limit of 8), 11 of them are test-harness lines (`py(` child programs, `box = [0]`, `repr(`), and examples hold 2 to 8 concepts each. Measure `code_examples_over_limit` = 17, `harness_lines` = 11.
- "The core information is not presented; it must be learned from the flow of the code": the explanation sits in speaker notes and in code balloons, not on a slide of its own per sub-subject.

## The 17 sub-subjects (from the owner's pasted text and the chapter)
Threads and shared memory; the global interpreter lock; I/O-bound and CPU-bound work; creating a thread; start() and join(); daemon threads; race conditions; Lock; deadlock; Semaphore; queue.Queue; Event; ThreadPoolExecutor; Future; as_completed; processes; asyncio. The book's downloader stays as part 2 (project slide and two examples).

## What the new deck 5.0.0 holds (built by the generic builder from the spec in `spec_v5_0_0`)
- One concept slide per sub-subject, before its example: title "Concept: ...", a one-sentence definition (IN SHORT) and rows that name the parts, when to use it and what goes wrong; the full explanation in sentences is in the slide's notes (reader-facing, no presenter directions, no everyday comparison).
- 22 examples, each one sub-subject, at most 8 lines, no test-harness line, every printed value independent of timing; code lines at most 63 characters so that none wraps; one result visualization each (native table or chart) read from the run.
- Every research concept of the chapter (49) keeps a row on a concept slide, so deck standard D4 and D11 hold.
- The five stories, the recorded timings and five-interpreter tables, practice, summary and resources are those of 4.0.0 with their slide numbers recomputed.

## Method
Examples were run twice under Python 3.14.6 and printed identical text before the build. The deck standard 1.3.0, the layout, fit and notes checks and the teaching check are run on the built deck. Items that need the new page (slide-source-match, code-in-page) are left to story Page25.
