# Closure report: Lineage 22 (SEN0414 chapters 10 and 11: decks and pages against the CME 0.74.0 conditions)

Outcome: full achievement, measured on 2026-12-02, on the reading as changed by two accepted change requests (below).

| Objective | Baseline (restated) | Target | Final reading |
|---|---|---|---|
| Chapters of 10 and 11 whose newest deck and page pass every condition measured | 0 of 2 | 2 | 2 |
| Failing items (deck slides and page features) | 30 (14 after the First clause is set apart) | 0 | 0 |
| Items that passed on the baseline and fail after a new version | 0 | 0 (hold) | 0 |

What was done (four stories, each with typed tasks, all Done):
- Cme: the CME 0.74.0 tools were copied byte for byte with their provenance; one reading tool counts the failing items; baseline of 30 items.
- Deck10: chapter 10 deck 4.7.0 (slide 25 result tile no longer counted as code; slide 28 without the "works like a dictionary" wording) and chapter-code manifest 1.8.0 naming it; reading tool 1.1.0.
- Deck11: chapter 11 deck 4.10.0 (the First, Next, Then lead words removed from 54 balloons; the balloons of slides 16 and 35 cut to 28 words) and manifest 1.9.0.
- Pages: no page changed. The 9 failing page features were demands of the old page test 9.37.0; page test 9.45.0 (a new file over 9.44.0), the course page check 1.3.0 and reading tool 1.2.0 measure the unchanged pages: 412 and 416 features pass.
The pages, A-boxes and every other chapter are unchanged (final reading: only two decks and two manifests were added under 03-materials).

Changes of the reading, both recorded as change requests with impact assessments and scope changes:
- CR22_NoFirstBalloon: the CME clause that a code-slide balloon starts with First is not applied, because your instruction of 2026-12-01 (closed Lineages 14 and 16) is that First, Next, Then is not wanted; you chose to keep that ruling. 38 slides are listed as CONFLICT in the logs, not counted as items.
- CR22_NewestPageTest: the pages are measured with the newest page test; you decided so on 2026-12-02.

Disclosed:
- The default profile (Profile_Template) was used. The vendored BRSF is 5.5.47 while 5.5.52 exists; I could not adopt it (my earlier vendoring attempt was denied and not retried).
- The agentic accountability rule sets were not adopted; reviews were done by separate agents (one per story, three roles each) and recorded in review files. Whether Template can be combined with those rule sets is an open question to BRSF.
- Opening was refused several times (container, definition of done, session, mission link); register 1.310.0 was committed before I read the validator (one violation, fixed in 1.311.0).
- Refused steps: finishing story Deck10's tasks (change request lacked its impact assessment and scope change; review task finished before the completion); completion of Deck10 and Deck11 by rule L3 because the mission reading could not rise before the pages (findings recorded); the Pages Build finish (the scope change named the Builder, the rule requires the Owner; you were asked and decided); a duplicate plan call for Deck11. Retrospective findings are in the register.
- The first two page readings with the new tool files were wrong (a false pass and an immediate stop) because the test could not find its root and module path from its new folder; the reading tool now counts a page test that does not run to its end as an item.
- Two chapter-code manifests were added to the page folders by the deck stories before the page runs; they differ from their predecessors in version and deck fields only.
- The Pages finding text of story Deck11 names area 5; the recorded reading is 9 (page features 4 + 5).
- deck-layout stays NOT RUN for the fonts Trebuchet MS and Consolas (no metric-compatible font installed); Consolas on one more chapter 10 frame since slide 25.
- The slide 16 balloon of chapter 11 has 30 words (not 28 as the Deck11 records say); it meets the 30-word limit of the deck standard.
- Order defect: ten work commits (Deck10 Tool, Build, Review; Deck11 Analyse, Build, Review; Pages Analyse, Build, Verify, Review) named a task that was only Refined at their parent, so the push guard refuses the push (BRSF guide G119: a later register edit does not rescue it). Root cause: work committed before the task was started in the register, and no range check before closure. Acceptance on correctness (owner ruling of 2026-12-02): an independent verifier re-ran the tools and proved the work correct (`reports/lineage22-closure/verify_independent_2026-12-02.md`); the lesson is in the lessons file and the case is handed to BRSF as a good practice. The push stays refused until BRSF names a route or the owner rules on a history rewrite; the lineage's archive was applied and set aside because it left the guard governing nothing.
- Slide 28 of chapter 10 still calls the shelf a dictionary in its title, takeaway and goal (descriptive, not an analogy); the chapter 12 page fails its small-phone header check (91 px); both are reported, not changed.

Not touched (exclusions): chapters 1 to 9 and 12 to 25, documents, exams, lab files, the shared page builder, other chapters' First/Next/Then wording (chapters 1 to 9, 12 to 20 follow your ruling already; chapter 21 to 25 too), and the CME inbox finding about the First clause (to be filed by the CME session).
