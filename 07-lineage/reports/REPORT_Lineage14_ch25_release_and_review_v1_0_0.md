# Lineage14 — chapter 25 release record and three-role review (2026-12-01)

Released: deck 4.3.0 (`03-materials/ch25/SEN0414_Ch25_Threads_3e_v4_3_0.pptx`, 42 slides, 17 code slides), chapter-code manifest 1.3.0, page 9.115.0, page A-box 9.115.0, domain A-box 1.0.1, lecture file 4.3.0, stories 2.0.0, page data builder 2.31.0, page builder 4.19.0 on template 9.58.0. Reading of "21–25": the five incoming chapters; the early chapters follow after this lineage.

## What was measured (logs in `08-tooling/lineage14-resume/ch25_deck_final/` and `08-tooling/lineage14-opening/ch25_page_9_115_0/`)
| Check | Result |
|---|---|
| Deck checks (standard 13 of 13, fit, layout, notes, overlap, reader notes, story prose) | all clean |
| Material check (deck and page) | 8 of 8 pass, no lambda on the page |
| Page test 9.44.0 on 9.115.0 | 414 pass, 0 fail, widgets 91 of 91 |
| Page shapes | conform |
| Lambda-free A-box | 64 of 64 equal |
| Story-repeat control (`08-tooling/lineage14-opening/story_repeat_1_25_read.log`) | clean, largest overlap 0.098 |
| Three-role readings | deck and page, 0 open findings |
| Own-version check | FAIL for the page series of chapters 12 to 25 (a page version reached by the course page pipeline is not one step of its own); the deck series pass |

## Faults found, and what was done
1. The 4.2.0 and 4.3.0 decks of chapters 21 to 25 carried First, Next and Then in 234 balloons and had lost the two result balloons; both were corrected by one generic tool (`deck_balloons_fix`).
2. The decks of chapters 21 to 24 failed the explanation check D3 on 46 code slides and had text overlaps; goal lines were extended, a goal box of two lines was set, and the overlaps were removed with generic tools; no slide was added.
3. The first page build of chapter 25 failed the lambda check on one playground sample and the code check on a reason text that contained the word Error; both were rewritten.
4. The lambda-free A-box maker 1.0.0 stopped at a lambda inside a program text run by a child process; maker 1.1.0 turns it into a def. One example needs the network and was run again after a pause.
5. The chapter has no book ontology; page data builder 2.31.0 leaves the book block out when the pinned commit has none.
6. The reading of the page objectives found that the pages of chapters 21 to 24 had no page A-box of their own version; it was built and conforms (story `ST14_PageAbox_2124`).

## Honest limits
Owner has not opened deck or page. LibreOffice rendering only. The deck's examples ran on one 2-CPU machine under Python 3.14.6, with no Windows, macOS or free-threaded run. Links were last checked live on 2026-10-14. The own-version check fails for the page series of chapters 12 to 25: page versions follow the page pipeline's numbering, not a step from the chapter's own previous page; this is left to the next lineage as a verified gap. The chapter has no book ontology (the 3rd edition has no chapter 25), so its page embeds none.
