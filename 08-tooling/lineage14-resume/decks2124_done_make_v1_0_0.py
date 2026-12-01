#!/usr/bin/env python3
"""decks2124_done_make 1.0.0 (Lineage14, 2026-12-01): statements and moves of register 1.44.0 - ST14_Decks_2124_Standard and its three tasks Done with bridge-verifiable evidence, and the new readings of the deck-standard and fit objectives."""
import json, datetime
# stamps follow the register's own latest entries (observations of 1.43.0 are dated 11:30 UTC), so that the newest reading of each objective is the true one
START, FIN, OBS, AUD = ("2026-12-01T11:00:00+00:00", "2026-12-01T11:40:00+00:00", "2026-12-01T11:44:00+00:00", "2026-12-01T11:46:00+00:00")
EXTRA = '''@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/sen0414-ch2125corr-lineage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Ev14_Decks_2124_Standard a backlog:TestEvidence ;
    rdfs:label "The decks 4.3.2 of chapters 21 to 24 meet the deck standard, the checks and the material check, carry two result balloons on every code slide and were read in three roles"@en ;
    backlog:attestsCriterion ex:AC14_Decks_2124_Standard ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasTestId "decks2124" ;
    backlog:hasTestSpec "08-tooling/lineage14-resume/evidence_check_v1_2_0.sh" ;
    backlog:verifiedByTool "08-tooling/lineage14-resume/evidence_check_v1_2_0.sh decks2124: passes only when, for each of chapters 21 to 24, the saved logs of deck 4.3.2 show deck standard 13 of 13 (D3 and M1 included), no overlap, reader notes, story prose, notes, layout and fit clean, a material check with no failure and a three-role reading with no open finding, and the 61 code slides carry exactly two result balloons and no sequence word" .

ex:Harness14_Decks_2124_Standard a backlog:TestHarness ;
    rdfs:label "Check harness for the story ST14_Decks_2124_Standard"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:ST14_Decks_2124_Standard ; backlog:hasHarnessEvidence ex:Ev14_Decks_2124_Standard .
'''
tasks = ["TK14_Decks_2124_Standard_1", "TK14_Decks_2124_Standard_2", "TK14_Decks_2124_Standard_3"]
for t in tasks:
    EXTRA += f'''
ex:Harness_{t} a backlog:TestHarness ;
    rdfs:label "Check harness for the task {t}"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:{t} ; backlog:hasHarnessEvidence ex:Ev14_Decks_2124_Standard .
'''
for t in ["ST14_Decks_2124_Standard"] + tasks:
    EXTRA += f'''
ex:Complete14_{t} a backlog:TransitionEvent ;
    rdfs:label "Done: {t}"@en ;
    backlog:transitionedAt "{FIN}"^^xsd:dateTime ; backlog:transitionedBy backlog:Owner ;
    backlog:transitionedByExecutor ex:Executor_ClaudeCodeSession ; backlog:transitionedItem ex:{t} ; backlog:viaTransition backlog:T_Complete .
'''
for k, v, m in (("DeckStandard", 0, "FAIL conditions of the deck standard check 1.3.0 on the newest decks of chapters 21 to 25: 0 (decks 4.3.2 of chapters 21 to 24 and 4.3.0 of chapter 25 each pass 13 of 13, D3 and M1 included); read with the saved logs."),
                ("FitOverlaps", 0, "Pairs of overlapping text frames and slide-level overlaps printed by the fit and overlap checks on the newest decks of chapters 21 to 25: 0; read with the saved logs.")):
    EXTRA += f'''
ex:Obs14_{k}_2 a backlog:MetricObservation ;
    rdfs:label "{k} after the decks of chapters 21 to 24 reached the deck standard"@en ;
    backlog:observesMetric ex:Metric_Obj14_{k} ; backlog:observationFor ex:Obj14_{k} ;
    backlog:hasObservedValue "{v}"^^xsd:decimal ; backlog:observedAt "{OBS}"^^xsd:dateTime ;
    backlog:hasObservationMethod "{m}" .
'''
open("decks2124_done_extra_v1_0_0.ttl", "w").write(EXTRA)
mv = {"set": [], "add": []}
for t in ["ST14_Decks_2124_Standard"] + tasks:
    mv["set"] += [[f"ex:{t}", "backlog:hasState", "backlog:Done", "iri"], [f"ex:{t}", "backlog:startedAt", START, "datetime"], [f"ex:{t}", "backlog:finishedAt", FIN, "datetime"],
                  [f"ex:{t}", "backlog:lastAuditedAt", AUD, "datetime"], [f"ex:{t}", "backlog:hasEvidence", "ex:Ev14_Decks_2124_Standard", "iri"]]
mv["set"].append(["ex:ST14_Decks_2124_Standard", "backlog:hasExecutionModality", "backlog:Mode_Hybrid", "iri"])
mv["set"].append(["ex:ST14_Decks_2124_Standard", "backlog:hasAuditNote", "Done (2026-12-01): decks 4.3.2 of chapters 21 to 24 pass the deck standard 13 of 13 (explanation beside every code slide, manifests naming the decks), fit, overlap, layout, notes, reader notes and story prose are clean, the material check has no failure, no slide was added, and three roles read them with no open finding; evidence by the check named in Ev14_Decks_2124_Standard.", "text"])
json.dump(mv, open("mv_decks2124_done.json", "w"), indent=1)
