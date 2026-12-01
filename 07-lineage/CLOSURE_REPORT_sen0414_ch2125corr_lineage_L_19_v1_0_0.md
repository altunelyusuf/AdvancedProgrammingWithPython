# Closure report: Lineage 19 (SEN0414 materials record: no statement about a file that does not exist)

Outcome: full achievement, measured on 2026-12-01.

| Objective | Baseline | Target | Final reading |
|---|---|---|---|
| Statements of the record that are false about a file (missing paths plus document files without an entry) | 17 | 0 | 0 |
| Entries carrying such a statement, plus document files without an entry | 17 | 0 | 0 |
| Changed lines other than file statements, the renewal status of retired decks, the added document entry or version statements | 0 | 0 (hold) | 0 |

What was done: three new versions of the materials record. 1.61.0: the five first-edition deck entries whose files were retired (commits 5a389cb and 1847544) no longer name a file and say they were renewed in the 3rd edition and their file retired; each is still named by the deck that replaces it. 1.62.0: the eleven source statements that named files removed by later cleanup no longer name them (a statement left empty is removed; no other file is put in their place). 1.63.0: the document entry of chapter 2 is added from its newest document file. The record conforms to its shapes, the version check gives the same result as before, and 0 other lines changed against the record at the opening.

Stories: ST_L19_Names_Retired, ST_L19_Names_Sources, ST_L19_Names_Document, all Done, each with four typed tasks.

Disclosed:
- Story two: my diff check (record_names 1.0.0) flagged a line that differed only in its closing punctuation and stopped the Verify run. I repaired the tool as 1.0.1, ran the checks again on the same record version (0 other changed lines), and recorded the retrospective of the story with the finding.
- My story script stopped twice at the Review task on a shell error of its own, after the Verify evidence was recorded; no record was affected and the Review lists were written and committed afterwards.
- Choice made on facts, not on a ruling: a removed source statement is not replaced by another file, because the record would then claim a generation source nobody verified; the retired deck entries are kept, not deleted, because the 3rd-edition decks name them through dcterms:replaces.
- Profile_Adaptive was used. The vendored BRSF is v5.5.47 while v5.5.48 exists; only box_step, abox and changelog changed there, and the tools used are the same versions.

Not touched (exclusions of the mission): the document sources of chapters 1 to 5 are now absent, so the record no longer says what those documents were generated from; the version check still reports 14 failures that were there before (mostly pages of chapters 21 to 25); element D3 of eighteen chapters; reader-notes wording and picture overlaps of the older decks. Each is a measured gap for a separate lineage.
