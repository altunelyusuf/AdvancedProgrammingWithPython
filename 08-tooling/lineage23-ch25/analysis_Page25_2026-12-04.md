# Analysis of the chapter 25 page 9.115.0 against the owner's complaint (2026-12-04)

Read from the files: 03-materials/ch25/page/sen0414_ch25_page_v9_115_0.html, 08-tooling/course_page_template_v9_53_0.html, 08-tooling/sen0414_page_build_v4_19_0.py, 08-tooling/ch25-page/page_data_v9_115_0.json.

## What is wrong
1. First view: the title is 186 characters long and names the ontology subject ("chapter 25 as the Threads subject of the 2nd edition's multithreading material ..."); the template adds the fixed sentence "Explore with the tree on the left, the subject tabs above, the concept map, the playground, and a subject agent ..." to every chapter's introduction. The teaching check finds 3 metadata terms in the first 3000 characters of the page (subject tab, concept map, subject agent).
2. Lecture tab: it holds the 42 slides of deck 4.3.0; no concept text of the new deck 5.0.x is in it (page_concepts_ok 0 of 17).
3. Lab and chapter code: the 17 long listings of deck 4.3.0 (7 to 18 lines, harness lines), not the 22 short examples of deck 5.0.x.
4. The notice names a stand-in site and 17 examples.

## What stays
Ontology tree, concept map, agents, stories, quiz, resources and the A-box are not changed; the owner asked that meta information is guidance only, so it leaves the first view and does not become content.

## Plan (Build task)
- a copy of the template 9.53.0 as 9.54.0 in 08-tooling/lineage23-ch25 without the fixed metadata sentence (other chapters keep 9.53.0);
- deck 5.0.3 and manifest 2.0.3 (the manifest text no longer speaks of a stand-in site); a page manifest 2.1.0 adds the reason why each example is shown as recorded;
- a lecture export of deck 5.0.3 (59 slides, every code slide linked to a concept of the page);
- page data 9.116.0 derived from 9.115.0: plain title, lecture, 22 Lab examples, chapter code, notice;
- the page built with the builder 4.19.0 and the template 9.54.0; the A-box of the page written for 9.116.0.
## Verify
Teaching check (page_metadata_terms 0, page_concepts_ok 17), page test, CME gap reading, rendering of the first view.
