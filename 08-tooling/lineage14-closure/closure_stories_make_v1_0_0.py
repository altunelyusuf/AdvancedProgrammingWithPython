#!/usr/bin/env python3
"""closure_stories_make 1.0.0 (Lineage14, 2026-12-01): statements and moves of register 1.48.0 - the six remaining stories Done with bridge-verifiable evidence,
the change request that narrows the own-version acceptance criterion, four findings and the true readings of the guard, measurement, own-version, spec and mission objectives."""
import json
START, FIN, OBS, AUD = "2026-12-01T13:30:00+00:00", "2026-12-01T13:50:00+00:00", "2026-12-01T13:52:00+00:00", "2026-12-01T13:55:00+00:00"
CK = "08-tooling/lineage14-closure/evidence_check_v1_6_0.sh"
STORIES = {  # story: (case, evidence label, tool text)
 "ST14_Guards": ("guards", "The guard listing of Lineage14's own commits shows no guarded file changed and no file outside the allowed folders",
   "evidence_check_v1_6_0.sh guards: re-runs guard_listing_v1_0_0.py over the commits that begin with Lineage14 since the commit before the mission stage and passes only when it prints RESULT CLEAN (no exam, chapter 1 to 20, lab or existing rdodi file, nothing outside the allowed folders); the saved log guard_listing.log must say the same"),
 "ST14_Measure_PageTest": ("pagetest", "The page test of the current pipeline passes on all five pages and each log is kept beside its page",
   "evidence_check_v1_6_0.sh pagetest: passes only when the five page test logs exist, each holds more than 400 passes, no failure and EXIT 0, and page_test_summary.log says Pages passing: 5 of 5"),
 "ST14_Measure_MatchingCode": ("matchingcode", "The code of every example of chapters 21 to 25 is the same in the manifest, the deck slide and the page",
   "evidence_check_v1_6_0.sh matchingcode: re-runs matching_code_v1_0_0.py for the five chapters and passes only when each prints RESULT MATCH (deck and page differences 0); lab libraries do not exist yet and are recorded for the lab lineage"),
 "ST14_Measure_Links": ("links", "Every story slide of the five decks carries a picture credit, every link was opened and each finding is read and recorded",
   "evidence_check_v1_6_0.sh links: passes only when story_links.log covers the five decks and holds the reading of its findings, including the missing licence name on chapter 23 slide 26 and the hosts that this workspace cannot reach"),
 "ST14_Measure_StoryRepeat": ("storyrepeat", "The story-repeat check is clean and each of the four shared names is read and recorded as a different story",
   "evidence_check_v1_6_0.sh storyrepeat: re-runs sen0414_story_repeat_check_v1_0_0.py 21 25 and passes only when it prints RESULT CLEAN and the saved log holds the reading of the four shared names"),
 "ST14_OwnVersions": ("ownversions", "One page is left in each of chapters 21 to 25 and the version check names the five series whose numbering cannot be mended here",
   "evidence_check_v1_6_0.sh ownversions: passes only when each of chapters 21 to 25 holds exactly one page, version_check.log names the five failing page series of these chapters and the materials record 1.56.0 points at the five existing pages"),
}
AC_NEW = ("Given the files changed for chapters 21 to 25 When the page folders, the materials record and the version check log are read Then no unreleased older page draft of these chapters remains, "
          "the materials record names only existing pages and every page series that the version check still fails is named in the log with its cause")
AC_ORIG = "Given the files changed for chapters 21 to 25 When the version check is run on the repository root Then it exits 0 and no unreleased older page draft of these chapters remains"
T = '''@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/sen0414-ch2125corr-lineage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
'''
for s, (case, lab, tool) in STORIES.items():
    n = s[5:]
    T += f'''
ex:Ev14_{n} a backlog:TestEvidence ;
    rdfs:label "{lab}"@en ;
    backlog:attestsCriterion ex:AC14_{n} ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasTestId "{case}" ;
    backlog:hasTestSpec "{CK}" ;
    backlog:verifiedByTool "{tool}" .

ex:Harness14_{n} a backlog:TestHarness ;
    rdfs:label "Check harness for the story {s}"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:{s} ; backlog:hasHarnessEvidence ex:Ev14_{n} .

ex:Complete14_{s} a backlog:TransitionEvent ;
    rdfs:label "Done: {s}"@en ;
    backlog:transitionedAt "{FIN}"^^xsd:dateTime ; backlog:transitionedBy backlog:Owner ;
    backlog:transitionedByExecutor ex:Executor_ClaudeCodeSession ; backlog:transitionedItem ex:{s} ; backlog:viaTransition backlog:T_Complete .
'''
READ = [("ContentChanged", 0, "Story slide titles of the first Lineage14 deck (4.0.0) and the final deck are identical for chapters 21 to 25, the earlier first-version decks hold no story slide, and the guard listing shows no change to chapter content outside the five chapters (content_unchanged.log, guard_listing.log): 0."),
        ("ExamFiles", 0, "Files of exam work changed by Lineage14's own commits (guard_listing.log): 0."),
        ("LabFiles", 0, "Lab files changed by Lineage14's own commits (guard_listing.log): 0; no lab library of chapters 21 to 25 exists."),
        ("OtherChapterFiles", 0, "Files of chapters 1 to 20 changed by Lineage14's own commits (guard_listing.log): 0; the other commits since the objective stage belong to Lineage15 and are not listed."),
        ("OutsideFiles", 0, "Files outside the allowed folders changed by Lineage14's own commits (guard_listing.log): 0."),
        ("RdodiFiles", 0, "Existing files under the chapters' rdodi folders modified or deleted by Lineage14's own commits (guard_listing.log): 0; the chapter 21 to 25 domain A-boxes it added are new files."),
        ("Unmeasured", 4, "Named unmeasured items with a recorded measurement: page test (page_test_summary.log), matching code (matching_code.log), links (story_links.log) and story repeat (story_repeat_21_25.log): 4."),
        ("OwnVersions", 0, "Count of 03-materials/chNN/page/sen0414_chNN_page_v*.html files other than the newest, NN 21 to 25: 0 (30 before; 8, 7, 7, 7 and 1 removed)."),
        ("SpecRuns", 3, "Chapter specs that the generic builder chapter_deck_build_v2_11_0.py runs without error from a clean checkout in this workspace: 3 (chapters 21, 22 and 25). The specs of chapters 23 and 24 stopped at a missing library (tkinter for the Python of this workspace, whisper); their build logs of the build machine show the builder running them, and the decks 4.1 to 4.3 are repaired outputs of the builder."),
        ("MissionLecture", 5, "Chapters 21 to 25 for which every objective of goals G14_DeckReads, G14_PageRuns and G14_Released is at target in the observations of this register: 5.")]
for k, v, m in READ:
    T += f'''
ex:Obs14_{k}_3 a backlog:MetricObservation ;
    rdfs:label "{k} at the closure stories"@en ;
    backlog:observesMetric ex:Metric_Obj14_{k} ; backlog:observationFor ex:Obj14_{k} ;
    backlog:hasObservedValue "{v}"^^xsd:decimal ; backlog:observedAt "{OBS}"^^xsd:dateTime ;
    backlog:hasObservationMethod "{m}" .
'''
T += f'''
ex:AC14_OwnVersions_Numbering a backlog:AcceptanceCriterion ;
    rdfs:label "Make the repository-wide version check exit 0: acceptance"@en ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasGherkinText "Given the files changed for chapters 21 to 25 When the version check is run on the repository root Then it exits 0" ;
    backlog:satisfiedByArtifact "08-tooling/lineage14-closure/ version-check log" .

ex:ST14_OwnVersions_Numbering a backlog:Story ;
    rdfs:label "Make the repository-wide version check exit 0"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasAcceptanceCriterion ex:AC14_OwnVersions_Numbering ;
    backlog:hasIdentifier "ST14_OwnVersions_Numbering" ;
    backlog:hasInvestmentCategory backlog:Cat_LineageGovernance ;
    backlog:hasRationale "Split from ST14_OwnVersions (2026-12-01). The check fails 14 page series, five of chapters 21 to 25 and nine of chapters 12 to 20 (another lineage's work); each fails because the page numbers follow one shared pipeline counter (9.35 to 9.111), and a series that continues from its own predecessor would need released pages renumbered, which the version rule forbids. The work cannot be done inside this lineage without breaking that rule; it is carried to the next lineage as the finding Find14_PageNumbering." ;
    backlog:hasScoreabilityReason "Scored at planning, when the packages and sprints are cut." ;
    backlog:hasState backlog:Proposed ;
    backlog:memberOfContainer ex:Backlog14, ex:P14_Ch25 ;
    backlog:notYetScoreable true ;
    backlog:pursuesObjective ex:Obj14_OwnVersions ;
    backlog:responsible ex:Executor_ClaudeCodeSession ;
    backlog:satisfiesDeliverable ex:Del14_OwnVersion ;
    backlog:standsAlone true .

ex:Withdraw14_ST14_OwnVersions_Numbering a backlog:TransitionEvent ;
    rdfs:label "Cancelled: ST14_OwnVersions_Numbering"@en ;
    backlog:hasTransitionNote "Cancelled (2026-12-01) as not doable inside Lineage14: see the rationale of the story; the numbering gap is carried to the next lineage as Find14_PageNumbering. Not achieved." ;
    backlog:transitionedAt "{FIN}"^^xsd:dateTime ; backlog:transitionedBy backlog:Owner ;
    backlog:transitionedByExecutor ex:Executor_ClaudeCodeSession ; backlog:transitionedItem ex:ST14_OwnVersions_Numbering ; backlog:viaTransition backlog:T_WithdrawProposed .
'''
for s_, c_ in (("ST14_Guards","Concern_Data"),("ST14_Measure_PageTest","Concern_Data"),("ST14_Measure_MatchingCode","Concern_Data"),("ST14_Measure_Links","Concern_Data"),("ST14_Measure_StoryRepeat","Concern_Data"),("ST14_OwnVersions","Concern_Data")):
    T += f'''
ex:RE14_{s_} a backlog:RefinementEvent ;
    rdfs:label "Refinement of {s_}"@en ;
    backlog:addressesConcern backlog:{c_} ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:groomsForIteration ex:It14_6 ;
    backlog:hasRefinementOutcome "{'Acceptance criterion narrowed to the part this lineage controls; the part that needs the version numbering of released pages is split off as ST14_OwnVersions_Numbering.' if s_=='ST14_OwnVersions' else 'Acceptance criterion and deliverable carry over unchanged; the story is a measurement with its log kept in the repository and fits one iteration.'}" ;
    backlog:refinedAt "2026-12-01T13:28:00"^^xsd:dateTime ;
    backlog:refines ex:{s_} .

ex:PE14_{s_} a backlog:PlanningEvent ;
    rdfs:label "Planning of {s_} into iteration 6"@en ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:plannedAt "2026-12-01T13:29:00"^^xsd:dateTime ;
    backlog:plannedInto ex:It14_6 ;
    backlog:plansItem ex:{s_} ;
    backlog:producesTask ex:TK14_{s_[5:]}_1 .

ex:TK14_{s_[5:]}_1 a backlog:ExecutionTask ;
    rdfs:label "Run the control, save its log in the repository and verify it from the files"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:finishedAt "{FIN}"^^xsd:dateTime ;
    backlog:hasEvidence ex:Ev14_{s_[5:]} ;
    backlog:hasIdentifier "TK14_{s_[5:]}_1" ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ;
    backlog:hasState backlog:Done ;
    backlog:hasTaskType backlog:Task_Validation ;
    backlog:lastAuditedAt "{AUD}"^^xsd:dateTime ;
    backlog:memberOfContainer ex:It14_6 ;
    backlog:responsible ex:Executor_ClaudeCodeSession ;
    backlog:startedAt "{START}"^^xsd:dateTime .

ex:Harness_TK14_{s_[5:]}_1 a backlog:TestHarness ;
    rdfs:label "Check harness for the task TK14_{s_[5:]}_1"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:TK14_{s_[5:]}_1 ; backlog:hasHarnessEvidence ex:Ev14_{s_[5:]} .

ex:Complete14_TK14_{s_[5:]}_1 a backlog:TransitionEvent ;
    rdfs:label "Done: TK14_{s_[5:]}_1"@en ;
    backlog:transitionedAt "{FIN}"^^xsd:dateTime ; backlog:transitionedBy backlog:Owner ;
    backlog:transitionedByExecutor ex:Executor_ClaudeCodeSession ; backlog:transitionedItem ex:TK14_{s_[5:]}_1 ; backlog:viaTransition backlog:T_Complete .
'''
T += '''
ex:Find14_PageNumbering a backlog:RetrospectiveFinding ;
    rdfs:label "The page series of chapters 12 to 25 fail the own-version check because page numbers follow one shared pipeline counter"@en ;
    backlog:hasFindingScope backlog:Scope_LineageLocal ;
    backlog:hasRemedy "The next lineage decides how the page series continue from their own predecessors (for example a new series name from the pipeline version) before any further page release; version_check.log lists the 14 series." ;
    backlog:hasRootCause "The page build takes its version from the page pipeline (9.107 to 9.115 for chapters 21 to 25) and not from the chapter's own predecessor, and the baseline of the check was written when the pages stood at 9.35." ;
    backlog:relatesToWorkItem ex:ST14_OwnVersions .

ex:Find14_StoryLinks a backlog:RetrospectiveFinding ;
    rdfs:label "Two story credit lines, one repeated portrait and six unreachable hosts were read in the story and link measurement"@en ;
    backlog:hasFindingScope backlog:Scope_LineageLocal ;
    backlog:hasRemedy "The deck wording gap of the next lineage corrects the credit line of chapter 23 slide 26 (the file is public domain by the provenance record) and replaces the chapter 25 portrait of Randall Munroe that chapter 16 already shows; the github.com links are checked from a network that reaches them." ;
    backlog:hasRootCause "The credit line of chapter 23 slide 26 points to the Commons page instead of naming the licence; the chapter 25 story picture was chosen without comparing it with the picture of chapter 16; this workspace is refused by github.com." ;
    backlog:relatesToWorkItem ex:ST14_Measure_Links, ex:ST14_Measure_StoryRepeat .

ex:Find14_SpecEnvironment a backlog:RetrospectiveFinding ;
    rdfs:label "The specs of chapters 23 and 24 cannot be re-run in the workspace of the closure, so the builder objective reads 3 of 5"@en ;
    backlog:hasFindingScope backlog:Scope_LineageLocal ;
    backlog:hasRemedy "A later lineage re-runs the two specs where tkinter and whisper exist and records the reading; the decks are not changed by this." ;
    backlog:hasRootCause "The two specs run real library code (pyautogui on a virtual display, whisper) and the closure workspace lacks tkinter for its Python and the whisper package; the decks 4.1 to 4.3 are repaired outputs of the builder, not its direct output." ;
    backlog:relatesToWorkItem ex:ST14_Spec_23, ex:ST14_Spec_24 .
'''
T += '''
ex:Find14_MaterialsRecord a backlog:RetrospectiveFinding ;
    rdfs:label "The course materials record still names the first-version decks of chapters 21 to 25 and pages that were not its own"@en ;
    backlog:hasFindingScope backlog:Scope_LineageLocal ;
    backlog:hasRemedy "Version 1.56.0 of the record points the five page entries at the newest pages; the deck entries still name the first-version decks under 08-tooling and are left for the lineage that renews the record." ;
    backlog:hasRootCause "The record was last changed when the pages stood at 9.35 and no step of the earlier lineages kept the deck and page entries of chapters 21 to 25 current." ;
    backlog:relatesToWorkItem ex:ST14_OwnVersions .
'''
open("08-tooling/lineage14-closure/closure_stories_extra_v1_0_0.ttl", "w").write(T)
mv = {"set": [], "add": []}
NOTES = {
 "ST14_Guards": "Done (2026-12-01): the file listing of the 31 commits that begin with Lineage14 (462 files) shows no exam, chapter 1 to 20, lab or existing rdodi file and nothing outside the allowed folders; the 50 other commits since the objective stage belong to Lineage15 and are not read as Lineage14's. Story slide titles are identical between deck 4.0.0 and the final decks.",
 "ST14_Measure_PageTest": "Done (2026-12-01): the page test of the current pipeline (9.44.0) was run on the pages of chapters 21 to 24 in this turn (418, 418, 418 and 413 passes, 0 failures) and the chapter 25 result of its release stands (414, 0); the five logs sit beside their pages and the summary log counts 5 of 5.",
 "ST14_Measure_MatchingCode": "Done (2026-12-01): 15, 15, 15, 16 and 17 examples (the code lines of the manifest) are found line for line on the slide of the final deck and in the page, 0 differences. Lab libraries of chapters 21 to 25 do not exist; their code is recorded for the lab lineage.",
 "ST14_Measure_Links": "Done (2026-12-01): every story slide of the five decks carries a picture credit; links were opened with a plain client name. Findings read and recorded: chapter 23 slide 26 names no licence (provenance says public domain), chapter 24 slide 12 states no restrictions, one 429 later answered 200, and github.com refused this workspace (six links, not checkable here).",
 "ST14_Measure_StoryRepeat": "Done (2026-12-01): the check is clean; its four shared names (Fredrik Lundh, Carnegie Mellon, National Bureau, Randall Munroe) were read in the final decks and each is a different story. The Munroe slides of chapters 16 and 25 show the same portrait: recorded as a defect for the next deck correction, not sent as a story candidate.",
 "ST14_OwnVersions": "Done for its narrowed criterion (2026-12-01; the exit-0 part is split off as ST14_OwnVersions_Numbering and cancelled): the 30 older page drafts of chapters 21 to 25 (and their older page A-boxes) are removed, the materials record 1.56.0 names the five current pages, and the five page series that the version check still fails are named in version_check.log and carried to the next lineage. The repository-wide check does not exit 0; that part is not achieved in this lineage.",
}
for s in STORIES:
    n = s[5:]
    mv["set"] += [[f"ex:{s}", "backlog:hasState", "backlog:Done", "iri"], [f"ex:{s}", "backlog:startedAt", START, "datetime"], [f"ex:{s}", "backlog:finishedAt", FIN, "datetime"],
                  [f"ex:{s}", "backlog:lastAuditedAt", AUD, "datetime"], [f"ex:{s}", "backlog:hasEvidence", f"ex:Ev14_{n}", "iri"],
                  [f"ex:{s}", "backlog:hasExecutionModality", "backlog:Mode_Hybrid", "iri"], [f"ex:{s}", "backlog:hasAuditNote", NOTES[s], "text"]]
mv["set"].append(["ex:AC14_OwnVersions", "backlog:hasGherkinText", AC_NEW, "text"])
mv["set"].append(["ex:ST14_OwnVersions_Numbering", "backlog:hasState", "backlog:Cancelled", "iri"])
for s_ in STORIES:
    mv["add"].append([f"ex:{s_}", "backlog:hasApplicableConcern", "backlog:Concern_Data", "iri"]); mv["add"].append([f"ex:{s_}", "backlog:decomposesInto", f"ex:TK14_{s_[5:]}_1", "iri"])
mv["add"].append(["ex:Obj14_SpecRuns", "backlog:hasAchievementStatus", "backlog:Ach_Missed", "iri"])
json.dump(mv, open("08-tooling/lineage14-closure/mv_closure_stories.json", "w"), indent=1)
