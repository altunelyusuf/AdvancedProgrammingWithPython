#!/usr/bin/env python3
"""deck25_done_make 1.0.0 (Lineage14, 2026-12-01): extra statements and moves that close the story ST14_Deck_25_R and its two tasks with bridge-verifiable evidence."""
import json
EXTRA = '''@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/sen0414-ch2125corr-lineage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:Ev14_Deck_25_R a backlog:TestEvidence ;
    rdfs:label "The chapter 25 deck 4.2.0 meets the deck standard, the checks and the material check, and was read in three roles"@en ;
    backlog:attestsCriterion ex:AC14_Deck_25_R ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasTestId "deck25" ;
    backlog:hasTestSpec "08-tooling/lineage14-resume/evidence_check_v1_0_0.sh" ;
    backlog:verifiedByTool "08-tooling/lineage14-resume/evidence_check_v1_0_0.sh deck25: passes only when the saved logs of deck 4.2.0 show deck standard 13 of 13, no overlap, reader notes, story prose, notes, layout and fit clean, a material check with no failure and a three-role reading with no open finding" .

ex:Harness14_Deck_25_R a backlog:TestHarness ;
    rdfs:label "Check harness for the story ST14_Deck_25_R"@en ;
    backlog:harnessComplete true ;
    backlog:harnessFor ex:ST14_Deck_25_R ;
    backlog:hasHarnessEvidence ex:Ev14_Deck_25_R .
'''
tasks = ["TK14_Deck_25_2_R", "TK14_Deck_25_3_R"]
for t in tasks:
    EXTRA += f'''
ex:Harness_{t} a backlog:TestHarness ;
    rdfs:label "Check harness for the task {t}"@en ;
    backlog:harnessComplete true ;
    backlog:harnessFor ex:{t} ;
    backlog:hasHarnessEvidence ex:Ev14_Deck_25_R .
'''
for i, t in enumerate(["ST14_Deck_25_R"] + tasks):
    EXTRA += f'''
ex:Complete14_{t} a backlog:TransitionEvent ;
    rdfs:label "Done: {t}"@en ;
    backlog:transitionedAt "2026-12-01T08:50:00+00:00"^^xsd:dateTime ;
    backlog:transitionedBy backlog:Owner ;
    backlog:transitionedByExecutor ex:Executor_ClaudeCodeSession ;
    backlog:transitionedItem ex:{t} ;
    backlog:viaTransition backlog:T_Complete .
'''
open("deck25_done_extra_v1_0_0.ttl", "w").write(EXTRA)
mv = {"set": [], "add": []}
def dt(s, p, v): mv["set"].append([f"ex:{s}", p, v, "datetime"])
for t in ["ST14_Deck_25_R"] + tasks:
    mv["set"].append([f"ex:{t}", "backlog:hasState", "backlog:Done", "iri"])
    dt(t, "backlog:startedAt", "2026-12-01T07:35:00+00:00"); dt(t, "backlog:finishedAt", "2026-12-01T08:45:00+00:00"); dt(t, "backlog:lastAuditedAt", "2026-12-01T08:50:00+00:00")
    mv["set"].append([f"ex:{t}", "backlog:hasEvidence", "ex:Ev14_Deck_25_R", "iri"])
mv["set"].append(["ex:ST14_Deck_25_R", "backlog:hasExecutionModality", "backlog:Mode_Hybrid", "iri"])
mv["set"].append(["ex:ST14_Deck_25_R", "backlog:hasAuditNote", "Done (2026-12-01): deck 4.2.0 of chapter 25 (the 4.1.0 deck of the urgent lineage, with the explanation of four code slides and one table overlap corrected); deck standard 13 of 13, overlap, reader notes, story prose, notes, layout and fit clean, material check without failure, three roles read it with no open finding; evidence by the check named in Ev14_Deck_25_R.", "text"])
json.dump(mv, open("mv_deck25_done.json", "w"), indent=1)
