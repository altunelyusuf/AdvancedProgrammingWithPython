#!/usr/bin/env python3
"""split_make 1.0.0 (Lineage14 resumption, 2026-12-01): writes the statements of the split of the chapter 25 deck, page and release
stories into the next iteration (L4: a story committed to an iteration that has closed and still open is split into a story that fits
the next iteration) and the moves that withdraw the three originals. Reads the live register; writes EXTRA.ttl and MOVES.json for register_step."""
import json, sys, glob, re
from rdflib import Graph, Namespace, URIRef, Literal, RDF, RDFS, XSD
EXN = "http://example.org/sen0414-ch2125corr-lineage#"; EX = Namespace(EXN); B = Namespace("http://example.org/backlog#")
reg = sorted(glob.glob("../../07-lineage/sen0414_ch2125corr_lineage_v*.ttl"), key=lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0])))[-1]
g = Graph(); g.parse(reg, format="turtle"); out = Graph(); NOW = "2026-12-01T08:00:00+00:00"
for p, n in (("backlog", B), ("ex", EX), ("rdfs", RDFS), ("xsd", XSD)): out.bind(p, n)
dt = lambda s: Literal(s, datatype=XSD.dateTime)
IT = EX.It14_6
out.add((IT, RDF.type, B.Iteration)); out.add((IT, RDFS.label, Literal("Iteration 6: chapter 25 remainder after the urgent interruption", lang="en")))
out.add((IT, B.belongsToLineage, EX.Lineage14)); out.add((IT, B.hasIdentifier, Literal("It14_6")))
out.add((IT, B.iterationStart, Literal("2026-12-01T09:00:00", datatype=XSD.dateTime))); out.add((IT, B.iterationEnd, Literal("2026-12-02T23:59:00", datatype=XSD.dateTime)))
out.add((IT, B.memberOfContainer, EX.Backlog14))
out.add((IT, RDFS.comment, Literal("Carries what the closed iteration It14_5 did not finish for chapter 25, split off by the L4 rule. The dates are a forecast and not a measurement; nothing waits for them.", lang="en")))
moves = {"set": [], "add": [], "remove": []}
SKIP = {B.hasState, B.hasIdentifier, B.decomposesInto, B.dependsOn, B.hasAcceptanceCriterion, B.memberOfContainer, B.hasRationale, B.hasAuditNote, B.startedAt, B.finishedAt}
def N(i): return EX[str(i).split("#")[1] + "_R"]
def lab(i): return str(i).split("#")[1]
plan = {  # story: (task keep list in order with new label or None)
 "ST14_Deck_25": {"tasks": {"TK14_Deck_25_2": "Run the deck checks and the material check on the chapter 25 deck as it stands now and save the logs",
                            "TK14_Deck_25_3": None}},
 "ST14_Page_25": {"tasks": {"TK14_Page_25_1": None, "TK14_Page_25_2": None, "TK14_Page_25_3": None}},
 "ST14_Release_25": {"tasks": {"TK14_Release_25_1": None, "TK14_Release_25_2": None}}}
why = ("Split by the L4 rule (2026-12-01, resumption of Lineage14 after the urgent interruption Urgent_1): the story was committed to iteration It14_5, which closed on 2026-11-27 while the story was still open. "
       "The remainder is carried in %s, planned into It14_6; the part already done (%s) stays recorded where it was done.")
for s, d in plan.items():
    S = EX[s]; R = N(S)
    for p, o in g.predicate_objects(S):
        if p in SKIP: continue
        out.add((R, p, o))
    out.add((R, B.hasIdentifier, Literal(lab(R)))); out.add((R, B.hasState, B.Proposed))
    out.add((R, B.memberOfContainer, EX.Backlog14)); out.add((R, B.memberOfContainer, EX.P14_Ch25))
    # decomposes the old story into the remainder (a story split into smaller stories is the same relation)
    out.add((S, B.decomposesInto, R))
    ac = list(g.objects(S, B.hasAcceptanceCriterion))[0]; acn = N(ac)
    for p, o in g.predicate_objects(ac):
        out.add((acn, p, o))
    out.add((acn, RDFS.label, Literal(str(g.value(ac, RDFS.label)).replace(": acceptance", " (remainder): acceptance"), lang="en")))
    out.add((R, B.hasAcceptanceCriterion, acn))
    tmap = {}
    for t, newlab in d["tasks"].items():
        tmap[EX[t]] = N(EX[t])
    kept = []
    for t, newlab in d["tasks"].items():
        T = EX[t]; Tn = tmap[T]
        for p, o in g.predicate_objects(T):
            if p in SKIP: continue
            out.add((Tn, p, o))
        if newlab: out.remove((Tn, RDFS.label, None)); out.add((Tn, RDFS.label, Literal(newlab, lang="en")))
        out.add((Tn, B.hasIdentifier, Literal(lab(Tn)))); out.add((Tn, B.hasState, B.Proposed)); out.add((Tn, B.memberOfContainer, IT))
        for o in g.objects(T, B.dependsOn):
            if o in tmap: out.add((Tn, B.dependsOn, tmap[o]))
        out.add((R, B.decomposesInto, Tn))
        st = g.value(T, B.hasState)
        # withdraw the original open task (Done tasks stay as they are)
        if st != B.Done:
            moves["set"].append([f"ex:{lab(T)}", "backlog:hasState", "backlog:Cancelled", "iri"])
            moves["set"].append([f"ex:{lab(T)}", "backlog:hasRationale", why % (lab(R), "the Done tasks of the story"), "text"])
            tr = EX["Split14_" + lab(T)]
            out.add((tr, RDF.type, B.TransitionEvent)); out.add((tr, RDFS.label, Literal("Withdrawn by the split: " + lab(T), lang="en")))
            out.add((tr, B.transitionedAt, dt(NOW))); out.add((tr, B.transitionedBy, B.Owner)); out.add((tr, B.transitionedByExecutor, EX.Executor_ClaudeCodeSession))
            out.add((tr, B.transitionedItem, T)); out.add((tr, B.hasTransitionNote, Literal(why % (lab(R), "the Done tasks of the story"))))
            out.add((tr, B.viaTransition, B.T_WithdrawSuspended if st == B.Suspended else B.T_WithdrawProposed))
    # refinement and planning of the remainder
    re_ = EX["RE14_" + lab(R)]
    out.add((re_, RDF.type, B.RefinementEvent)); out.add((re_, RDFS.label, Literal("Refinement of " + lab(R), lang="en")))
    out.add((re_, B.belongsToLineage, EX.Lineage14)); out.add((re_, B.groomsForIteration, IT)); out.add((re_, B.refines, R))
    out.add((re_, B.refinedAt, Literal("2026-12-01T08:00:00", datatype=XSD.dateTime)))
    out.add((re_, B.addressesConcern, list(g.objects(S, B.hasApplicableConcern))[0]))
    out.add((re_, B.hasRefinementOutcome, Literal("Remainder of " + lab(S) + " after the iteration that held it closed: the original acceptance criterion, deliverables and objectives carry over unchanged; the tasks left are typed and ordered; the remainder fits one iteration.")))
    pe = EX["PE14_" + lab(R)]
    out.add((pe, RDF.type, B.PlanningEvent)); out.add((pe, RDFS.label, Literal("Planning of " + lab(R) + " into iteration 6", lang="en")))
    out.add((pe, B.belongsToLineage, EX.Lineage14)); out.add((pe, B.plannedAt, Literal("2026-12-01T08:30:00", datatype=XSD.dateTime)))
    out.add((pe, B.plannedInto, IT)); out.add((pe, B.plansItem, R))
    for t in d["tasks"]: out.add((pe, B.producesTask, tmap[EX[t]]))
    for ob in g.subjects(B.metricMovableBy, S):   # the remainder takes over as the live mover of every objective the original moved
        moves["add"].append([f"ex:{lab(ob)}", "backlog:metricMovableBy", f"ex:{lab(R)}", "iri"])
    # withdraw the original story
    sst = g.value(S, B.hasState)
    moves["set"].append([f"ex:{s}", "backlog:hasState", "backlog:Cancelled", "iri"])
    moves["set"].append([f"ex:{s}", "backlog:hasRationale", why % (lab(R), "its Done tasks"), "text"])
    tr = EX["Split14_" + s]
    out.add((tr, RDF.type, B.TransitionEvent)); out.add((tr, RDFS.label, Literal("Withdrawn by the split: " + s, lang="en")))
    out.add((tr, B.transitionedAt, dt(NOW))); out.add((tr, B.transitionedBy, B.Owner)); out.add((tr, B.transitionedByExecutor, EX.Executor_ClaudeCodeSession))
    out.add((tr, B.transitionedItem, S)); out.add((tr, B.hasTransitionNote, Literal(why % (lab(R), "its Done tasks"))))
    out.add((tr, B.viaTransition, B.T_WithdrawSuspended if sst == B.Suspended else B.T_WithdrawProposed))
for h in (EX.ST14_Deck_25, EX.TK14_Deck_25_2):   # withdrawn items are no longer held by the interruption (the hold records stay)
    moves["remove"].append(["ex:Urgent_1", "backlog:holdsItem", f"ex:{lab(h)}", "iri"])
out.serialize("split_extra_v1_0_0.ttl", format="turtle"); json.dump(moves, open("mv_split.json", "w"), indent=1)
print(len(out), "statements;", len(moves["set"]), "moves")
