#!/usr/bin/env python3
"""pageabox_done_make 1.0.0 (Lineage14, 2026-12-01): statements and moves of register 1.46.0 - ST14_PageAbox_2124 and its two tasks Done with bridge-verifiable evidence; the page A-box objective read again."""
import json
START, FIN, OBS, AUD = "2026-12-01T12:35:00+00:00", "2026-12-01T12:50:00+00:00", "2026-12-01T12:53:00+00:00", "2026-12-01T12:55:00+00:00"
S = "ST14_PageAbox_2124"; tasks = [S + "_1", S + "_2"]
T = '''@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/sen0414-ch2125corr-lineage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Ev14_PageAbox_2124 a backlog:TestEvidence ;
    rdfs:label "The newest pages of chapters 21 to 24 each have a page A-box of their own version that conforms to the page shapes"@en ;
    backlog:attestsCriterion ex:AC14_PageAbox_2124 ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasTestId "pageabox" ;
    backlog:hasTestSpec "08-tooling/lineage14-resume/evidence_check_v1_4_0.sh" ;
    backlog:verifiedByTool "08-tooling/lineage14-resume/evidence_check_v1_4_0.sh pageabox: passes only when, for each of chapters 21 to 24, a page A-box file of the version of the newest page exists and the saved pyshacl log of that file says Conforms: True" .

ex:Harness14_PageAbox_2124 a backlog:TestHarness ;
    rdfs:label "Check harness for the story ST14_PageAbox_2124"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:ST14_PageAbox_2124 ; backlog:hasHarnessEvidence ex:Ev14_PageAbox_2124 .
'''
for t in tasks:
    T += f'''
ex:Harness_{t} a backlog:TestHarness ;
    rdfs:label "Check harness for the task {t}"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:{t} ; backlog:hasHarnessEvidence ex:Ev14_PageAbox_2124 .
'''
for t in [S] + tasks:
    T += f'''
ex:Complete14_{t} a backlog:TransitionEvent ;
    rdfs:label "Done: {t}"@en ;
    backlog:transitionedAt "{FIN}"^^xsd:dateTime ; backlog:transitionedBy backlog:Owner ;
    backlog:transitionedByExecutor ex:Executor_ClaudeCodeSession ; backlog:transitionedItem ex:{t} ; backlog:viaTransition backlog:T_Complete .
'''
T += f'''
ex:Obs14_PageAbox_3 a backlog:MetricObservation ;
    rdfs:label "PageAbox after the page A-boxes of chapters 21 to 24"@en ;
    backlog:observesMetric ex:Metric_Obj14_PageAbox ; backlog:observationFor ex:Obj14_PageAbox ;
    backlog:hasObservedValue "5"^^xsd:decimal ; backlog:observedAt "{OBS}"^^xsd:dateTime ;
    backlog:hasObservationMethod "Chapters 21 to 25 whose page A-box of the same version as the newest page conforms to the page shapes under pyshacl: 5 (page_objectives_measure_v1_0_0.py)." .
'''
open("pageabox_done_extra_v1_0_0.ttl", "w").write(T)
mv = {"set": [], "add": []}
for t in [S] + tasks:
    mv["set"] += [[f"ex:{t}", "backlog:hasState", "backlog:Done", "iri"], [f"ex:{t}", "backlog:startedAt", START, "datetime"], [f"ex:{t}", "backlog:finishedAt", FIN, "datetime"],
                  [f"ex:{t}", "backlog:lastAuditedAt", AUD, "datetime"], [f"ex:{t}", "backlog:hasEvidence", "ex:Ev14_PageAbox_2124", "iri"]]
mv["set"].append([f"ex:{S}", "backlog:hasExecutionModality", "backlog:Mode_Hybrid", "iri"])
mv["set"].append([f"ex:{S}", "backlog:hasAuditNote", "Done (2026-12-01): the newest pages of chapters 21 to 24 (9.111.0 to 9.114.0) each have a page A-box of their own version, built by the page A-box builder 1.1.14 from the page's test results, and all four conform to the page shapes under pyshacl; the pages are unchanged; evidence by the check named in Ev14_PageAbox_2124.", "text"])
json.dump(mv, open("mv_pageabox_done.json", "w"), indent=1)
