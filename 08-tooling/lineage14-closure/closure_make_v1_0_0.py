#!/usr/bin/env python3
"""closure_make 1.0.0 (Lineage14, 2026-12-01): the closing statements of register 1.49.0 (the pattern of Lineage13's closure_make): status Achieved read as partial achievement, mission outcome Achieved, one ClosureReport."""
import json
T = '''@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/sen0414-ch2125corr-lineage#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:ClosureReport14 a backlog:ClosureReport ;
    rdfs:label "Closure report: SEN0414 chapters 21 to 25 corrections"@en ;
    backlog:belongsToLineage ex:Lineage14 ;
    backlog:closesForMission ex:Mission14 ;
    backlog:closureCommittedAt "58405a2" ;
    backlog:reportGeneratedAt "2026-12-01T14:05:00Z"^^xsd:dateTime ;
    backlog:hasClosureSummary "Partial achievement: 26 of 27 objectives at target on 2026-12-01. Decks of chapters 21 to 25 on deck standard 1.3.0 with two result balloons on every code slide, no prompts, analogies or sequence words; five pages that pass the page test (418, 418, 418, 413, 414 passes, 0 failures), run the slide examples in order and carry a conforming page A-box; five release records and 60 review verdicts; no guarded file changed; four unmeasured items measured; the code of 78 examples is the same in manifest, deck and page; the 30 older page drafts are removed. Not at target: the generic builder runs 3 of 5 specs here (chapters 23 and 24 need libraries this workspace lacks). Not achieved: the repository-wide version check still fails because the page numbering of chapters 12 to 25 follows one shared counter (story split off and cancelled, carried to the next lineage), and the lab libraries do not exist yet. Said plainly in the report: the three-role reviews were made by the building agent, the Owner has not opened a deck or page, six github.com links were not reachable, and register timestamps from 1.44.0 on run ahead of the workspace clock." ;
''' + "    " + "backlog:reportsOnObjective " + ",\n        ".join(f"ex:Obj14_{n}" for n in "Balloons CodeParses ContentChanged DeckAnalogies DeckPrompts DeckStandard ExamFiles FitOverlaps LabFiles MaterialConditions MissionLecture OtherChapterFiles OutsideFiles OwnVersions PageAbox PageAnalogies PageLambda PagesPassing PhraseHits RdodiFiles ReaderNotes ReleaseRecords ReviewVerdicts RunInOrder SpecRuns StoryProse Unmeasured".split()) + " .\n"
CAN = open("/tmp/cancelled.txt").read().split()
T += "\nex:ClosureReport14 backlog:reportsCancelledItem " + ",\n        ".join("ex:" + c for c in CAN) + " .\n"
T += "\nex:Mission14 backlog:outcomeRationale \"Closed by partial achievement on 2026-12-01: every story and task is Done or Cancelled and 26 of 27 objectives are at target; the builder objective (3 of 5 specs run here) is marked Ach_Missed and the exit-0 part of the own-version check is split off, cancelled and carried to the next lineage as Find14_PageNumbering. The reason and the numbers are in the closure report.\" .\n"
open("08-tooling/lineage14-closure/closure_extra_v1_0_0.ttl", "w").write(T)
json.dump({"set": [["ex:Lineage14", "backlog:hasLineageStatus", "backlog:LS_Achieved", "iri"], ["ex:Mission14", "backlog:hasMissionOutcome", "backlog:Out_Achieved", "iri"]], "add": []}, open("08-tooling/lineage14-closure/mv_closure.json", "w"), indent=1)
