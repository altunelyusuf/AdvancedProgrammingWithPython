#!/usr/bin/env python3
"""page25_done_make 1.0.0 (Lineage14, 2026-12-01): statements and moves of register 1.45.0 - ST14_Page_25_R and its three tasks Done with bridge-verifiable evidence, the readings of the page and material objectives,
and the defect found by the reading (the page A-box objective stands at 1 of 5) as a finding and a planned story for the chapters 21 to 24."""
import json
START, FIN, OBS, AUD = "2026-12-01T11:50:00+00:00", "2026-12-01T12:25:00+00:00", "2026-12-01T12:28:00+00:00", "2026-12-01T12:30:00+00:00"
H = '''@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/sen0414-ch2125corr-lineage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
'''
T = H + '''
ex:Ev14_Page_25_R a backlog:TestEvidence ;
    rdfs:label "The chapter 25 page 9.115.0 has a lambda-free A-box that conforms to the page shapes, the Slide code tab, the run-in-order item, no lambda and no analogy word, passes the page test (414 of 414) and the material check, and was read in three roles"@en ;
    backlog:attestsCriterion ex:AC14_Page_25_R ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasTestId "page25" ;
    backlog:hasTestSpec "08-tooling/lineage14-resume/evidence_check_v1_3_0.sh" ;
    backlog:verifiedByTool "08-tooling/lineage14-resume/evidence_check_v1_3_0.sh page25: passes only when the saved logs show the lambda-free A-box maker with 0 different results, the page A-box conforming under pyshacl, a material check with no failure, the page test with 414 passed and none failed, the run-in-order item, and a three-role reading with no open finding, and the page and the A-box files exist, the page holds the run-in-order item and no lambda and no analogy word" .

ex:Harness14_Page_25_R a backlog:TestHarness ;
    rdfs:label "Check harness for the story ST14_Page_25_R"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:ST14_Page_25_R ; backlog:hasHarnessEvidence ex:Ev14_Page_25_R .
'''
tasks = ["TK14_Page_25_1_R", "TK14_Page_25_2_R", "TK14_Page_25_3_R"]
for t in tasks:
    T += f'''
ex:Harness_{t} a backlog:TestHarness ;
    rdfs:label "Check harness for the task {t}"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:{t} ; backlog:hasHarnessEvidence ex:Ev14_Page_25_R .
'''
for t in ["ST14_Page_25_R"] + tasks:
    T += f'''
ex:Complete14_{t} a backlog:TransitionEvent ;
    rdfs:label "Done: {t}"@en ;
    backlog:transitionedAt "{FIN}"^^xsd:dateTime ; backlog:transitionedBy backlog:Owner ;
    backlog:transitionedByExecutor ex:Executor_ClaudeCodeSession ; backlog:transitionedItem ex:{t} ; backlog:viaTransition backlog:T_Complete .
'''
S = "ST14_PageAbox_2124"; ST = [S + "_1", S + "_2"]
T += f'''
ex:{S} a backlog:Story ;
    rdfs:label "Write the page A-box of the newest page of chapters 21 to 24 and check it against the page shapes"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:decomposesInto ex:{ST[0]}, ex:{ST[1]} ;
    backlog:hasAcceptanceCriterion ex:AC14_PageAbox_2124 ;
    backlog:hasApplicableConcern backlog:Concern_Data ;
    backlog:hasIdentifier "{S}" ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ;
    backlog:hasScoreabilityReason "Scored at planning, when the packages and sprints are cut." ;
    backlog:memberOfContainer ex:Backlog14, ex:P14_Ch25 ;
    backlog:notYetScoreable true ;
    backlog:pursuesObjective ex:Obj14_PageAbox ;
    backlog:responsible ex:Executor_ClaudeCodeSession ;
    backlog:satisfiesDeliverable ex:Del14_Page_21, ex:Del14_Page_22, ex:Del14_Page_23, ex:Del14_Page_24 ;
    backlog:standsAlone true ;
    backlog:hasState backlog:Proposed ;
    backlog:hasRationale "Defect found on 2026-12-01 when the chapter 25 page was finished and the page objectives were read on the newest pages of chapters 21 to 25: only the chapter 25 page has a page A-box of its own version; the newest pages of chapters 21 to 24 (9.111.0, 9.112.0, 9.113.0 and 9.114.0) have none, because the pages were rebuilt after their A-boxes were written." .

ex:AC14_PageAbox_2124 a backlog:AcceptanceCriterion ;
    rdfs:label "Page A-boxes of the newest pages of chapters 21 to 24: acceptance"@en ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasGherkinText "Given the newest pages of chapters 21 to 24 with their page test results When the page A-box builder runs on each with the page's own version and the result is checked against the page shapes under pyshacl Then each chapter has a page A-box file of the version of its newest page and every one conforms, with the pages themselves unchanged" ;
    backlog:satisfiedByArtifact "03-materials/ch21 to ch24/page (four page A-box files) and the saved shape-check logs" .

ex:{ST[0]} a backlog:ExecutionTask ;
    rdfs:label "Build the page A-box of each newest page with the page A-box builder"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ; backlog:belongsToLineage ex:Lineage14 ; backlog:hasIdentifier "{ST[0]}" ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ; backlog:hasTaskType backlog:Task_Implementation ;
    backlog:memberOfContainer ex:It14_6 ; backlog:responsible ex:Executor_ClaudeCodeSession ; backlog:hasState backlog:Proposed .
ex:{ST[1]} a backlog:ExecutionTask ;
    rdfs:label "Check each page A-box against the page shapes and save the logs"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ; backlog:belongsToLineage ex:Lineage14 ; backlog:hasIdentifier "{ST[1]}" ;
    backlog:dependsOn ex:{ST[0]} ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ; backlog:hasTaskType backlog:Task_Verification ;
    backlog:memberOfContainer ex:It14_6 ; backlog:responsible ex:Executor_ClaudeCodeSession ; backlog:hasState backlog:Proposed .

ex:RE14_{S} a backlog:RefinementEvent ; rdfs:label "Refinement of {S}"@en ; backlog:belongsToLineage ex:Lineage14 ; backlog:groomsForIteration ex:It14_6 ; backlog:refines ex:{S} ;
    backlog:refinedAt "2026-12-01T12:31:00"^^xsd:dateTime ; backlog:addressesConcern backlog:Concern_Data ;
    backlog:hasRefinementOutcome "Acceptance criterion and typed tasks written; the story fits one iteration; it supports the objective on page A-boxes." .
ex:PE14_{S} a backlog:PlanningEvent ; rdfs:label "Planning of {S} into iteration 6"@en ; backlog:belongsToLineage ex:Lineage14 ; backlog:plannedAt "2026-12-01T12:32:00"^^xsd:dateTime ;
    backlog:plannedInto ex:It14_6 ; backlog:plansItem ex:{S} ; backlog:producesTask ex:{ST[0]} ; backlog:producesTask ex:{ST[1]} .

ex:Find14_PageAbox a backlog:RetrospectiveFinding ;
    rdfs:label "The page A-box objective stands at 1 of 5 after the chapter 25 page: the pages of chapters 21 to 24 were rebuilt after their A-boxes"@en ;
    backlog:hasFindingScope backlog:Scope_LineageLocal ;
    backlog:hasRemedy "The story {S} writes the page A-box of the newest page of chapters 21 to 24 with the page's own version and checks it against the page shapes; it is planned into iteration 6." ;
    backlog:hasRootCause "The page A-box files of chapters 21 to 24 carry the versions of the pages first built (9.107.0 to 9.111.0); later rebuilds (the code-slide standard and the route of the previous lineage) produced newer pages without a new A-box, and no objective read the match of versions before today." ;
    backlog:relatesToWorkItem ex:ST14_Page_25_R, ex:{S} .
'''
for k, v, m in (("PageLambda", 0, "Sum of page_occurrences printed by the material check (no-lambda) on the newest page of chapters 21 to 25: 0 (page_objectives_measure_v1_0_0.py)."),
                ("CodeParses", 0, "Frames counted as failed by the material check (code-parses) on the newest page of chapters 21 to 25: 0 of the frames of the five pages (page_objectives_measure_v1_0_0.py)."),
                ("PageAnalogies", 0, "Words Everyday picture and analogy in the visible text of the newest page of chapters 21 to 25: 0 (page_objectives_measure_v1_0_0.py)."),
                ("RunInOrder", 5, "Newest pages of chapters 21 to 25 that open the run-in-order item and passed feature P8 of the page test: 5 (page_objectives_measure_v1_0_0.py)."),
                ("PageAbox", 1, "Chapters 21 to 25 whose page A-box of the same version as the newest page conforms to the page shapes under pyshacl: 1 (chapter 25 only; chapters 21 to 24 have none of the version of their newest page)."),
                ("PagesPassing", 5, "Chapters 21 to 25 whose newest page has a test-results file of its version with 0 failed features: 5 (page_objectives_measure_v1_0_0.py)."),
                ("MaterialConditions", 0, "FAIL conditions of the material check on the newest deck and page of chapters 21 to 25: 0 (deck_objectives_measure_v1_0_0.py).")):
    T += f'''
ex:Obs14_{k}_2 a backlog:MetricObservation ;
    rdfs:label "{k} after the chapter 25 page"@en ;
    backlog:observesMetric ex:Metric_Obj14_{k} ; backlog:observationFor ex:Obj14_{k} ;
    backlog:hasObservedValue "{v}"^^xsd:decimal ; backlog:observedAt "{OBS}"^^xsd:dateTime ;
    backlog:hasObservationMethod "{m}" .
'''
open("page25_done_extra_v1_0_0.ttl", "w").write(T)
mv = {"set": [], "add": []}
for t in ["ST14_Page_25_R"] + tasks:
    mv["set"] += [[f"ex:{t}", "backlog:hasState", "backlog:Done", "iri"], [f"ex:{t}", "backlog:startedAt", START, "datetime"], [f"ex:{t}", "backlog:finishedAt", FIN, "datetime"],
                  [f"ex:{t}", "backlog:lastAuditedAt", AUD, "datetime"], [f"ex:{t}", "backlog:hasEvidence", "ex:Ev14_Page_25_R", "iri"]]
mv["set"].append(["ex:ST14_Page_25_R", "backlog:hasExecutionModality", "backlog:Mode_Hybrid", "iri"])
mv["set"].append(["ex:ST14_Page_25_R", "backlog:hasAuditNote", "Done (2026-12-01): chapter 25 page 9.115.0 built from the deck 4.3.0 manifest (17 examples, recorded with reasons), a lambda-free A-box 1.0.1 (64 inputs equal), a page A-box that conforms to the page shapes, the run-in-order item, no lambda or analogy word, page test 414 of 414, material check without failure, three roles read it with no open finding; evidence by the check named in Ev14_Page_25_R.", "text"])
mv["add"].append(["ex:Obj14_PageAbox", "backlog:metricMovableBy", f"ex:{S}", "iri"])
json.dump(mv, open("mv_page25_done.json", "w"), indent=1)
