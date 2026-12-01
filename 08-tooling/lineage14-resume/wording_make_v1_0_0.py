#!/usr/bin/env python3
"""wording_make 1.0.0 (Lineage14, 2026-12-01): statements of register 1.43.0 - change request of the Owner's instruction against First/Next/Then wording,
the finished wording story, the deck 25 story Done on deck 4.3.0, the open defect story for the decks of chapters 21 to 24, and the dated readings of the five deck objectives."""
import json
H = '''@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/sen0414-ch2125corr-lineage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
'''
T = H + '''
ex:CR14_NoSequenceWords a backlog:ChangeRequest ;
    rdfs:label "No First, Next, Then wording in the balloons of the code slides; the two result balloons stay"@en ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasChangeDirection backlog:Direction_Grow ;
    backlog:hasChangeRequestRationale "Owner's instruction of 2026-12-01 13:04 Istanbul (content, not a verbatim quotation): he does not want the First, Next, Then naming; it came from a wrong reading of an earlier conversation and was not corrected in time. The decks of chapters 21 to 25 carried those lead words in 234 balloons (3 on each of 78 code slides) and had lost the two result balloons that the objective on balloons asks for." ;
    backlog:hasDisposition backlog:Disp_Accepted ;
    backlog:requestsChangeTo ex:Scope14 ;
    backlog:supportsObjective ex:Obj14_Balloons .

ex:IA14_NoSequenceWords a backlog:ImpactAssessment ;
    rdfs:label "What removing the sequence words and restoring the result balloons changes"@en ;
    backlog:analyzesRequest ex:CR14_NoSequenceWords ;
    backlog:hasImpactStatement "MEASURED (2026-12-01, read-only): 78 code slides in the newest decks of chapters 21 to 25 (15, 15, 15, 16, 17) carry three numbered balloons whose first word is First, Next or Then, and none carries a result balloon. Changed: the lead words go and the capital letter moves to the next word; the two result balloons of the 4.0.0 decks return in the band of the takeaway line, which goes. Not changed: code, results, notes, slide count, numbering. Chapters 1 to 20 carry the same wording but belong to the closed lineage Lineage15 and to no scope here; they are the first gap of the next lineage." ;
    backlog:hasAuditNote "Alternative weighed: keep the numbered balloons and only drop the words; rejected because the objective on balloons would stay at 78." .

ex:SC14_NoSequenceWords a backlog:ScopeChange ;
    rdfs:label "Balloons of the code slides without sequence words, with the two result balloons"@en ;
    backlog:fulfillsRequest ex:CR14_NoSequenceWords ; backlog:changesScope ex:Scope14 ; backlog:decidedBy backlog:Owner ;
    backlog:admitsItem ex:ST14_Decks_NoSequenceWords ;
    backlog:hasScopeChangeRationale "Owner's instruction of 2026-12-01 13:04 Istanbul: no First, Next, Then naming (content, not a verbatim quotation). One story of the existing scope is admitted; nothing is added to the boundary." .

ex:ST14_Decks_NoSequenceWords a backlog:Story ;
    rdfs:label "Take the First, Next, Then wording out of the code-slide balloons of chapters 21 to 25 and restore the two result balloons"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:decomposesInto ex:TK14_Decks_NoSequenceWords_1, ex:TK14_Decks_NoSequenceWords_2 ;
    backlog:hasAcceptanceCriterion ex:AC14_Decks_NoSequenceWords ;
    backlog:hasApplicableConcern backlog:Concern_Interaction ;
    backlog:hasIdentifier "ST14_Decks_NoSequenceWords" ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ;
    backlog:hasScoreabilityReason "Scored at planning, when the packages and sprints are cut." ;
    backlog:memberOfContainer ex:Backlog14, ex:P14_Ch25 ;
    backlog:notYetScoreable true ;
    backlog:pursuesObjective ex:Obj14_Balloons ;
    backlog:responsible ex:Executor_ClaudeCodeSession ;
    backlog:satisfiesDeliverable ex:Del14_Deck_25 ;
    backlog:standsAlone true .

ex:AC14_Decks_NoSequenceWords a backlog:AcceptanceCriterion ;
    rdfs:label "Balloons of the code slides without sequence words: acceptance"@en ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasGherkinText "Given the newest decks of chapters 21 to 25 When the balloon correction is applied Then none of their 78 code slides has a numbered balloon starting with First, Next or Then, every one carries two result balloons, and the code, results, notes and slide counts are unchanged" ;
    backlog:satisfiedByArtifact "03-materials/ch21 to ch25 (new deck versions) and 08-tooling/lineage14-resume/deck_balloons_fix_v1_0_0.py" .

ex:TK14_Decks_NoSequenceWords_1 a backlog:ExecutionTask ;
    rdfs:label "Build the corrected deck versions with the generic correction tool"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ; backlog:belongsToLineage ex:Lineage14 ; backlog:hasIdentifier "TK14_Decks_NoSequenceWords_1" ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ; backlog:hasTaskType backlog:Task_Implementation ;
    backlog:memberOfContainer ex:It14_6 ; backlog:responsible ex:Executor_ClaudeCodeSession ; backlog:hasState backlog:Proposed .

ex:TK14_Decks_NoSequenceWords_2 a backlog:ExecutionTask ;
    rdfs:label "Verify on the saved files that no sequence word and no missing result balloon remains"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ; backlog:belongsToLineage ex:Lineage14 ; backlog:hasIdentifier "TK14_Decks_NoSequenceWords_2" ;
    backlog:dependsOn ex:TK14_Decks_NoSequenceWords_1 ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ; backlog:hasTaskType backlog:Task_Verification ;
    backlog:memberOfContainer ex:It14_6 ; backlog:responsible ex:Executor_ClaudeCodeSession ; backlog:hasState backlog:Proposed .

ex:Ev14_Decks_NoSequenceWords a backlog:TestEvidence ;
    rdfs:label "No code slide of chapters 21 to 25 has a sequence-word balloon or lacks its two result balloons"@en ;
    backlog:attestsCriterion ex:AC14_Decks_NoSequenceWords ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasTestId "wording" ;
    backlog:hasTestSpec "08-tooling/lineage14-resume/evidence_check_v1_1_0.sh" ;
    backlog:verifiedByTool "08-tooling/lineage14-resume/evidence_check_v1_1_0.sh wording: passes only when the 78 code slides of the newest decks of chapters 21 to 25 each carry exactly two result balloons and no numbered balloon starts with First, Next or Then" .

ex:Harness14_Decks_NoSequenceWords a backlog:TestHarness ;
    rdfs:label "Check harness for the story ST14_Decks_NoSequenceWords"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:ST14_Decks_NoSequenceWords ; backlog:hasHarnessEvidence ex:Ev14_Decks_NoSequenceWords .

ex:Ev14_Deck_25_R a backlog:TestEvidence ;
    rdfs:label "The chapter 25 deck 4.3.0 meets the deck standard, the checks and the material check, carries two result balloons on every code slide and was read in three roles"@en ;
    backlog:attestsCriterion ex:AC14_Deck_25_R ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasTestId "deck25" ;
    backlog:hasTestSpec "08-tooling/lineage14-resume/evidence_check_v1_1_0.sh" ;
    backlog:verifiedByTool "08-tooling/lineage14-resume/evidence_check_v1_1_0.sh deck25: passes only when the saved logs of deck 4.3.0 show deck standard 13 of 13, no overlap, reader notes, story prose, notes, layout and fit clean, a material check with no failure, a three-role reading with no open finding, and 17 code slides with exactly two result balloons and no sequence word" .

ex:Harness14_Deck_25_R a backlog:TestHarness ;
    rdfs:label "Check harness for the story ST14_Deck_25_R"@en ;
    backlog:harnessComplete true ; backlog:harnessFor ex:ST14_Deck_25_R ; backlog:hasHarnessEvidence ex:Ev14_Deck_25_R .

ex:ST14_Decks_2124_Standard a backlog:Story ;
    rdfs:label "Bring the decks of chapters 21 to 24 to the deck standard: an explanation beside every code slide, and no overlapping text"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:decomposesInto ex:TK14_Decks_2124_Standard_1, ex:TK14_Decks_2124_Standard_2, ex:TK14_Decks_2124_Standard_3 ;
    backlog:hasAcceptanceCriterion ex:AC14_Decks_2124_Standard ;
    backlog:hasApplicableConcern backlog:Concern_Interaction ;
    backlog:hasIdentifier "ST14_Decks_2124_Standard" ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ;
    backlog:hasScoreabilityReason "Scored at planning, when the packages and sprints are cut." ;
    backlog:memberOfContainer ex:Backlog14, ex:P14_Ch25 ;
    backlog:notYetScoreable true ;
    backlog:pursuesObjective ex:Obj14_DeckStandard, ex:Obj14_FitOverlaps ;
    backlog:responsible ex:Executor_ClaudeCodeSession ;
    backlog:satisfiesDeliverable ex:Del14_Deck_21, ex:Del14_Deck_22, ex:Del14_Deck_23, ex:Del14_Deck_24 ;
    backlog:standsAlone true ;
    backlog:hasState backlog:Proposed ;
    backlog:hasRationale "Defect found on 2026-12-01 when the chapter 25 deck was checked: the newest decks of chapters 21 to 24 fail the deck standard check D3 (an explanation of at least eight words beside each code slide: 13, 13, 8 and 12 of their code slides lack it) and show text overlaps (2, fit refusal, 3, 1); the same counts are in the 4.1.0 decks of the urgent lineage, so the defect pre-dates the balloon correction." .

ex:AC14_Decks_2124_Standard a backlog:AcceptanceCriterion ;
    rdfs:label "Decks of chapters 21 to 24 on the deck standard: acceptance"@en ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:hasGherkinText "Given the newest decks of chapters 21 to 24 When the deck standard 1.3.0, fit, layout, overlap, notes, reader notes and story prose checks and the material check run Then every one passes, including D3 on all code slides, with no slide added and the code, results and numbered balloons unchanged" ;
    backlog:satisfiedByArtifact "03-materials/ch21 to ch24 (new deck versions) and the saved check logs" .

ex:TK14_Decks_2124_Standard_1 a backlog:ExecutionTask ;
    rdfs:label "Write the explanation of each failing code slide from the slide's own balloons and notes, and place it beside the code"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ; backlog:belongsToLineage ex:Lineage14 ; backlog:hasIdentifier "TK14_Decks_2124_Standard_1" ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ; backlog:hasTaskType backlog:Task_Implementation ;
    backlog:memberOfContainer ex:It14_6 ; backlog:responsible ex:Executor_ClaudeCodeSession ; backlog:hasState backlog:Proposed .
ex:TK14_Decks_2124_Standard_2 a backlog:ExecutionTask ;
    rdfs:label "Remove the text overlaps the fit and overlap checks name"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ; backlog:belongsToLineage ex:Lineage14 ; backlog:hasIdentifier "TK14_Decks_2124_Standard_2" ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ; backlog:hasTaskType backlog:Task_Implementation ;
    backlog:memberOfContainer ex:It14_6 ; backlog:responsible ex:Executor_ClaudeCodeSession ; backlog:hasState backlog:Proposed .
ex:TK14_Decks_2124_Standard_3 a backlog:ExecutionTask ;
    rdfs:label "Run the deck checks and the material check on the four decks, read them in three roles and save the logs"@en ;
    backlog:appliesDefinitionOfDone ex:DoD14 ; backlog:belongsToLineage ex:Lineage14 ; backlog:hasIdentifier "TK14_Decks_2124_Standard_3" ;
    backlog:dependsOn ex:TK14_Decks_2124_Standard_1, ex:TK14_Decks_2124_Standard_2 ;
    backlog:hasInvestmentCategory backlog:Cat_Maintenance ; backlog:hasTaskType backlog:Task_Verification ;
    backlog:memberOfContainer ex:It14_6 ; backlog:responsible ex:Executor_ClaudeCodeSession ; backlog:hasState backlog:Proposed .
'''
for s, tasks in (("ST14_Decks_NoSequenceWords", ["TK14_Decks_NoSequenceWords_1", "TK14_Decks_NoSequenceWords_2"]), ("ST14_Decks_2124_Standard", ["TK14_Decks_2124_Standard_1", "TK14_Decks_2124_Standard_2", "TK14_Decks_2124_Standard_3"])):
    T += f'''
ex:RE14_{s} a backlog:RefinementEvent ; rdfs:label "Refinement of {s}"@en ; backlog:belongsToLineage ex:Lineage14 ; backlog:groomsForIteration ex:It14_6 ; backlog:refines ex:{s} ;
    backlog:refinedAt "2026-12-01T10:45:00"^^xsd:dateTime ; backlog:addressesConcern backlog:Concern_Interaction ;
    backlog:hasRefinementOutcome "Acceptance criterion and typed tasks written; the story fits one iteration; it supports the objectives named in its record." .
ex:PE14_{s} a backlog:PlanningEvent ; rdfs:label "Planning of {s} into iteration 6"@en ; backlog:belongsToLineage ex:Lineage14 ; backlog:plannedAt "2026-12-01T10:50:00"^^xsd:dateTime ;
    backlog:plannedInto ex:It14_6 ; backlog:plansItem ex:{s} ; {" ; ".join("backlog:producesTask ex:" + t for t in tasks)} .
'''
for k, v, m in (("Balloons", 0, "Code slides of the newest decks of chapters 21 to 25 without two result balloons: 0 of 78 (15, 15, 15, 16, 17 code slides); read with deck_objectives_measure_v1_0_0.py."),
                ("DeckPrompts", 0, "Occurrences of the prompt mark in the slide text of the newest decks of chapters 21 to 25: 0; read with deck_objectives_measure_v1_0_0.py."),
                ("PhraseHits", 0, "Hits of the phrase scan in slide text and notes of the newest decks of chapters 21 to 25: 0; read with deck_objectives_measure_v1_0_0.py."),
                ("ReaderNotes", 0, "Findings of the reader-notes check on the newest decks of chapters 21 to 25: 0; read with deck_objectives_measure_v1_0_0.py."),
                ("DeckAnalogies", 0, "Slides carrying the title or marker Everyday picture(s) or ANALOGY in the newest decks of chapters 21 to 25: 0."),
                ("DeckStandard", 4, "FAIL conditions of the deck standard check 1.3.0 on the newest decks of chapters 21 to 25: 4, one in each of chapters 21 to 24 (D3: an explanation beside the code is missing on 13, 13, 8 and 12 code slides); chapter 25: 0 of 13. The manifest check M1 is not measured for chapters 21 to 24 because no chapter-code manifest names their newest decks yet."),
                ("FitOverlaps", 11, "Pairs of overlapping text frames printed by the fit check on the newest decks of chapters 21 to 25: 11 (chapter 22: 8, chapter 23: 3, the others 0); the same pairs are in the 4.1.0 decks, so they pre-date the balloon correction."),
                ("StoryProse", 0, "Findings of the story-prose check on the newest decks of chapters 21 to 25: 0."),
                ("MaterialConditions", 1, "FAIL conditions of the material check on the newest deck and page of chapters 21 to 25: 1 (chapter 25, code in the page: 5 of 17 frames; the page is the story ST14_Page_25_R); chapters 21 to 24: 0; read with deck_objectives_measure_v1_0_0.py.")):
    T += f'''
ex:Obs14_{k}_1 a backlog:MetricObservation ;
    rdfs:label "{k} after the balloon correction and the chapter 25 deck"@en ;
    backlog:observesMetric ex:Metric_Obj14_{k} ; backlog:observationFor ex:Obj14_{k} ;
    backlog:hasObservedValue "{v}"^^xsd:decimal ; backlog:observedAt "2026-12-01T11:30:00+00:00"^^xsd:dateTime ;
    backlog:hasObservationMethod "{m}" .
'''
T += '''
ex:Find14_Decks2124 a backlog:RetrospectiveFinding ;
    rdfs:label "The deck objectives were held at 0 before they could be read; the real readings, taken after the chapter 25 deck, are 4 and 11"@en ;
    backlog:hasFindingScope backlog:Scope_LineageLocal ;
    backlog:hasRemedy "The story ST14_Decks_2124_Standard brings the decks of chapters 21 to 24 to the deck standard (explanation beside every code slide, no overlapping text) and is planned into iteration 6; the objectives are read again after it." ;
    backlog:hasRootCause "The two objectives were written with a held figure of 0 for the four decks of chapters 21 to 24 because the check could not run before a chapter-code manifest existed (the query says so). The urgent lineage then replaced those decks by 4.1.0 decks without running Lineage14's deck standard, so the first real reading found 13, 13, 8 and 12 code slides without an explanation and 11 overlapping text pairs." ;
    backlog:relatesToWorkItem ex:ST14_Deck_25_R, ex:ST14_Decks_2124_Standard .
'''
open("wording_extra_v1_0_0.ttl", "w").write(T)
mv = {"set": [], "add": [], "remove": []}
def dt(s, p, v): mv["set"].append([f"ex:{s}", p, v, "datetime"])
for t in ["ST14_Deck_25_R", "TK14_Deck_25_2_R", "TK14_Deck_25_3_R", "ST14_Decks_NoSequenceWords", "TK14_Decks_NoSequenceWords_1", "TK14_Decks_NoSequenceWords_2"]:
    mv["set"].append([f"ex:{t}", "backlog:hasState", "backlog:Done", "iri"])
    dt(t, "backlog:startedAt", "2026-12-01T10:55:00+00:00"); dt(t, "backlog:finishedAt", "2026-12-01T11:25:00+00:00"); dt(t, "backlog:lastAuditedAt", "2026-12-01T11:35:00+00:00")
    mv["set"].append([f"ex:{t}", "backlog:hasEvidence", "ex:Ev14_Decks_NoSequenceWords" if "NoSeq" in t else "ex:Ev14_Deck_25_R", "iri"])
for st, msg in (("ST14_Deck_25_R", "Done (2026-12-01): deck 4.3.0 of chapter 25; deck standard 13 of 13, overlap, reader notes, story prose, notes, layout and fit clean, material check without failure, 17 code slides with two result balloons and no sequence word, three roles read it with no open finding; evidence by the check named in Ev14_Deck_25_R."),
                ("ST14_Decks_NoSequenceWords", "Done (2026-12-01): the 78 code slides of the newest decks of chapters 21 to 25 carry two result balloons each and no First, Next or Then balloon; evidence by the check named in Ev14_Decks_NoSequenceWords.")):
    mv["set"].append([f"ex:{st}", "backlog:hasExecutionModality", "backlog:Mode_Hybrid", "iri"]); mv["set"].append([f"ex:{st}", "backlog:hasAuditNote", msg, "text"])
mv["add"].append(["ex:Obj14_Balloons", "backlog:metricMovableBy", "ex:ST14_Decks_NoSequenceWords", "iri"])
mv["add"].append(["ex:Obj14_MaterialConditions", "backlog:metricMovableBy", "ex:ST14_Page_25_R", "iri"])
mv["add"].append(["ex:Obj14_DeckStandard", "backlog:metricMovableBy", "ex:ST14_Decks_2124_Standard", "iri"]); mv["add"].append(["ex:Obj14_FitOverlaps", "backlog:metricMovableBy", "ex:ST14_Decks_2124_Standard", "iri"])
json.dump(mv, open("mv_wording.json", "w"), indent=1)
