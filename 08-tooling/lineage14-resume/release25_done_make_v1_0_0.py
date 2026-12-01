#!/usr/bin/env python3
"""release25_done_make 1.0.0 (Lineage14, 2026-12-01): statements and moves of register 1.47.0 - ST14_Release_25_R and its two tasks Done with bridge-verifiable evidence, the readings of the release objectives at true values
and the finding that the older-page-draft objective stands at 30, not 12 (the open story ST14_OwnVersions)."""
import json
START, FIN, OBS, AUD = "2026-12-01T13:00:00+00:00", "2026-12-01T13:20:00+00:00", "2026-12-01T13:23:00+00:00", "2026-12-01T13:25:00+00:00"
S = "ST14_Release_25_R"; tasks = ["TK14_Release_25_1_R", "TK14_Release_25_2_R"]
T = '''@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/sen0414-ch2125corr-lineage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Ev14_Release_25_R a backlog:TestEvidence ;
    rdfs:label "The chapter 25 review record holds 12 verdicts and the release record names every check log of the deck and the page"@en ;
    backlog:attestsCriterion ex:AC14_Release_25_R ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasTestId "release25" ;
    backlog:hasTestSpec "08-tooling/lineage14-resume/evidence_check_v1_5_0.sh" ;
    backlog:verifiedByTool "08-tooling/lineage14-resume/evidence_check_v1_5_0.sh release25: passes only when REVIEW_RECORD_ch25_Lineage14 holds 12 verdict rows (3 roles by 4 conditions), REPORT_Lineage14_ch25_release_and_review names the deck, the page and the folders of the check logs, and those logs and the released files exist" .

ex:Harness14_Release_25_R a backlog:TestHarness ;
    rdfs:label "Check harness for the story ST14_Release_25_R"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:ST14_Release_25_R ; backlog:hasHarnessEvidence ex:Ev14_Release_25_R .
'''
for t in tasks:
    T += f'''
ex:Harness_{t} a backlog:TestHarness ;
    rdfs:label "Check harness for the task {t}"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:{t} ; backlog:hasHarnessEvidence ex:Ev14_Release_25_R .
'''
for t in [S] + tasks:
    T += f'''
ex:Complete14_{t} a backlog:TransitionEvent ;
    rdfs:label "Done: {t}"@en ;
    backlog:transitionedAt "{FIN}"^^xsd:dateTime ; backlog:transitionedBy backlog:Owner ;
    backlog:transitionedByExecutor ex:Executor_ClaudeCodeSession ; backlog:transitionedItem ex:{t} ; backlog:viaTransition backlog:T_Complete .
'''
for k, v, m in (("ReleaseRecords", 5, "Count of reports/REPORT_Lineage14_chNN_release_and_review files (NN 21 to 25) that exist and name the check logs: 5."),
                ("ReviewVerdicts", 60, "Count of verdict rows in the five REVIEW_RECORD_chNN_Lineage14 files: 60 (12 in each)."),
                ("OwnVersions", 30, "Count of 03-materials/chNN/page/sen0414_chNN_page_v*.html files other than the newest, NN 21 to 25: 30 (8, 7, 7, 7 and 1); the first reading was 12 (3, 3, 3, 3, 0) and the later rebuilds added drafts."),
                ("MissionLecture", 0, "Chapters 21 to 25 that pass every objective of goals G14_DeckReads, G14_PageRuns and G14_Released: 0, because the objective on older page drafts (30 against 0) is not at target and the objectives are read over the five chapters together.")):
    T += f'''
ex:Obs14_{k}_2 a backlog:MetricObservation ;
    rdfs:label "{k} after the chapter 25 release"@en ;
    backlog:observesMetric ex:Metric_Obj14_{k} ; backlog:observationFor ex:Obj14_{k} ;
    backlog:hasObservedValue "{v}"^^xsd:decimal ; backlog:observedAt "{OBS}"^^xsd:dateTime ;
    backlog:hasObservationMethod "{m}" .
'''
T += '''
ex:Find14_OwnVersions a backlog:RetrospectiveFinding ;
    rdfs:label "Older page drafts beside the newest pages stand at 30, not at the 12 first read: each rebuild of a page left its predecessor in the folder"@en ;
    backlog:hasFindingScope backlog:Scope_LineageLocal ;
    backlog:hasRemedy "The open story ST14_OwnVersions removes the older page drafts of chapters 21 to 25 and gives each series a version that continues from its own predecessor; the objective is read again after it." ;
    backlog:hasRootCause "The first reading was taken on 2026-11-26 before the code-slide standard and the route of the previous lineage rebuilt the pages of chapters 21 to 24 and before the chapter 25 page was built; no step removed the drafts they replaced, and the objective was not read again until the release of chapter 25." ;
    backlog:relatesToWorkItem ex:ST14_Release_25_R, ex:ST14_OwnVersions .
'''
open("release25_done_extra_v1_0_0.ttl", "w").write(T)
mv = {"set": [], "add": []}
for t in [S] + tasks:
    mv["set"] += [[f"ex:{t}", "backlog:hasState", "backlog:Done", "iri"], [f"ex:{t}", "backlog:startedAt", START, "datetime"], [f"ex:{t}", "backlog:finishedAt", FIN, "datetime"],
                  [f"ex:{t}", "backlog:lastAuditedAt", AUD, "datetime"], [f"ex:{t}", "backlog:hasEvidence", "ex:Ev14_Release_25_R", "iri"]]
mv["set"].append([f"ex:{S}", "backlog:hasExecutionModality", "backlog:Mode_Hybrid", "iri"])
mv["set"].append([f"ex:{S}", "backlog:hasAuditNote", "Done (2026-12-01): the review record of chapter 25 holds 12 verdicts (accept 9, accept with limits 3) and the release record names the deck, the page and every check log, with the faults found and the honest limits, among them that the own-version check fails for the page series; evidence by the check named in Ev14_Release_25_R.", "text"])
mv["add"].append(["ex:Obj14_MissionLecture", "backlog:metricMovableBy", "ex:ST14_OwnVersions", "iri"])  # the only live item that can still move it: the older-draft objective it depends on
json.dump(mv, open("mv_release25_done.json", "w"), indent=1)
