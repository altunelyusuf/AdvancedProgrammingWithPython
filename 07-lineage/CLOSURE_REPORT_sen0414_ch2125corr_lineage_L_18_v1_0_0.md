# Closure report: Lineage 18 (SEN0414 materials record: the newest deck, page and document of every chapter)

Outcome: full achievement, measured on 2026-12-01.

| Objective | Baseline | Target | Final reading |
|---|---|---|---|
| Chapters 1 to 25 whose deck, page and document entries all name the newest file | 6 | 25 | 25 |
| Deck, page and document entries naming an older file than the newest of their kind | 30 | 0 | 0 |
| Changed lines of the record other than a named file, a page title version, a document source or the record's version statements | 0 | 0 (hold) | 0 |

What was done: three new versions of the materials record (1.58.0 decks of chapters 1 to 9, 1.59.0 pages of chapters 1 to 9 and 11 to 20, 1.60.0 documents of chapters 6 and 9). Each page entry also states the version of its file in its title and each document entry names the source .ttl of its file; those follow the named file. Nothing else in the record changed (0 other changed lines against 1.57.0), the record conforms to its shapes, and the version check gives the same result as before.

Stories: ST_L18_Record_Decks, ST_L18_Record_Pages, ST_L18_Record_Documents, all Done, each with four typed tasks.

Disclosed:
- The scope was first drafted with 21 stale entries; the count from the files was 30 (chapters 12 to 20 pages were also behind), so the specification was corrected before the opening was committed.
- The first Analyse finish was refused because the Definition of Done criteria were still at not yet enforceable; the criteria are now set to measured status before the first task of a story is finished. The first completion of the deck story was refused because the mission objective, which needs all three kinds of entry, could not move with decks alone; a finding on it is recorded, and the retrospective of the deck story decides the refused steps. The page and document stories had no such refusal.
- Profile_Adaptive was used. The vendored BRSF is v5.5.47 while v5.5.48 exists; only box_step, abox and changelog changed there, and the tools used are the same versions.

Not touched (exclusions of the mission): the record has no document entry for chapter 2 although its document file exists; 14 entries still name first-edition slide files that no longer exist; the source statements of page entries still name older page A-boxes; the version check reports 14 failures on pages of chapters 21 to 25 and others that were there before; element D3 of eighteen chapters, reader-notes wording and picture overlaps of the older decks. Each is a measured gap for a separate lineage.
