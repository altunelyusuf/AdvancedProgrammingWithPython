# Task Build of story Pages: page test 9.45.0, course page check 1.3.0, reading tool 1.2.0

The pages of chapters 10 and 11, their A-boxes and the shared page builder are NOT changed (the 9 failing features are expectations of the outdated page test 9.37.0, see the analysis and CR22_NewestPageTest).
New files in 08-tooling/lineage22-pages:
- sen0414_page_test_v9_45_0.py: a new file over 9.44.0. Changes: (1) concepts named in the page's XMETAIDS (hidden book-structure concepts) get no widget and are not tested in the widget loop, as 9.43.0 did for the example checks; the same exclusion in the two visuals steps; (2) the repository root is found by climbing to the folder that holds 03-materials, and 08-tooling is put on the import path for the diagram audit module (the file lies one folder deeper). No check on a shown concept is changed.
- sen0414_lineage_chapter_check_v1_3_0.py: a new file over 1.2.0; the Page kind runs test 9.45.0 from this folder.
- cme_gap_reading_v1_2_0.py: a new file over 1.1.0; it runs that page check; a page test that does not run to its end (no widgets line in its log) is an item, never a pass; a failing widget is an item.
Found while building (disclosed): the first two reading runs with the new files passed falsely or failed at once because the test could not find its repository root and its diagram audit module; the reading tool's crash detection was added after the first false pass and then caught the second fault.
Results: see controls_9_45_0_2026-12-02.txt and reading_ch10-11_pages_2026-12-02.log: failing_items=0 for chapters 10 and 11; a changed shown example is still failed.
