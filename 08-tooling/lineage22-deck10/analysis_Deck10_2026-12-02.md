# Analysis of story Deck10 (chapter 10 deck), 2026-12-02

Read from the files: the newest chapter 10 deck (v4.6.2, 41 slides), the chapter 11 deck (v4.9.0), the CME material check 3.0.0 (rules code-slide-goal, no-analogy, slide-source-match), the deck standard 1.3.0 (M1) and the baseline log.

## What the 23 chapter 10 items are
- Manifest M1 (1 item): no chapter-code manifest names deck 4.6.2 (the newest manifest in 03-materials/ch10/page is 1.7.0).
- Code slides on code-slide-goal (18 slides: 6, 9, 10, 13, 14, 15, 18, 20, 21, 23, 24, 25, 28, 30, 34, 35, 36, 37). Every one of them has a goal line already; each fails only the clause "a balloon starting with First".
- Slide 25 also fails slide-source-match (its code is not in the page's Slide source code item). Slide 28 also fails no-analogy (the balloon says a shelf "works like a dictionary").
- 4 page features belong to story Pages.

## Conflict found
The clause "a balloon starting with First" of CME 0.74.0 contradicts the owner's instruction of 2026-12-01 13:04 (recorded in the closed lineages 14 and 16) that the First, Next, Then naming is not wanted; it was removed from 1305 balloons. The owner chose on 2026-12-02 to keep his ruling. Recorded as change request CR22_NoFirstBalloon (register 1.326.0). Consequences:
- 16 of the 18 slides (all but 25 and 28) leave the count; the baseline restated on the same reading is 30 - 16 = 14 items (ch10 7, ch11 7).
- The chapter 11 deck still carries First, Next, Then; its new version (story Deck11) removes them.
- A finding for the CME inbox is written in the Review task of this story (not by a session other than CME's own).

## Work of this story
1. Tool: cme_gap_reading 1.1.0 (the repairs of the review of story Cme) plus the listing of the First clause as a recorded conflict, not an item; run against the baseline, it must give 14 items.
2. Build: deck 4.7.0 of chapter 10 (slide 25 matches the source, slide 28 without the analogy wording) and a chapter-code manifest naming it; nothing else changes.
3. Verify and Review (separate agent, three roles).
