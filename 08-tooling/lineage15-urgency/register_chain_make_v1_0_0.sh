#!/bin/bash
# register_chain_make 1.0.0 (Lineage15, 2026-12-01): builds register 1.38.0 from 1.36.0 (git commit c22d879's file) through the 1.37.0 step and the 1.38.0 step; replaces register_1_37_make and register_1_38_make, whose observation names collided with earlier observations
cd /home/claude/advancedprogrammingwithpython || exit 1
git show 08b5e83~1:07-lineage/sen0414_ch2125corr_lineage_v1_36_0.ttl > /tmp/r136.ttl
rm -f 07-lineage/sen0414_ch2125corr_lineage_v1_3[678]_0.ttl; cp /tmp/r136.ttl 07-lineage/sen0414_ch2125corr_lineage_v1_36_0.ttl
D=08-tooling/lineage15-urgency
python3 08-tooling/lineage14-opening/register_step_v1_1_0.py step 1.37.0 "1.37.0 (2026-12-01): ST15_Decks_CodeSlides and ST15_Sources_Clean and their four tasks Done with the evidence of the counts, the compliance runs and ten page logs (bridge-verified); observations of the objectives they move; change request on the reading of the lambda objective" $D/mv_decks_sources_done.json $D/decks_sources_done_extra_v1_0_0.ttl | tail -1
rm 07-lineage/sen0414_ch2125corr_lineage_v1_36_0.ttl
python3 - <<'P'
from rdflib import Graph
g=Graph(); D="08-tooling/lineage15-urgency/"
for f in ("lambda_reading_extra_v1_0_0.ttl","lambda_story_extra_v1_0_0.ttl"): g.parse(D+f)
g.serialize("/tmp/lambda_all_extra.ttl",format="turtle")
P
python3 08-tooling/lineage14-opening/register_step_v1_1_0.py step 1.38.0 "1.38.0 (2026-12-01): the Owner reads the lambda objective as a construct of the language: change request CR15_LambdaReading accepted after an impact assessment and fulfilled by the story ST15_LambdaReading (Done, bridge-verified), scope exclusion for the Greek letter name, baseline restated 371 to 369, observations 0 (lambda) and 24 (chapters meeting all rulings); also repairs the observation names of 1.37.0, which had merged into earlier observations" $D/mv_lambda_reading.json /tmp/lambda_all_extra.ttl | tail -1
rm 07-lineage/sen0414_ch2125corr_lineage_v1_37_0.ttl
python3 - <<'P'
import subprocess,sys
from rdflib import Graph, Namespace, Literal
BL=Namespace("http://example.org/backlog#"); EX=Namespace("http://example.org/sen0414-ch2125corr-lineage#")
reg="07-lineage/sen0414_ch2125corr_lineage_v1_38_0.ttl"; g=Graph().parse(reg)
g.remove((EX.Metric_Obj15_PagesLambda,BL.metricBaseline,None)); g.add((EX.Metric_Obj15_PagesLambda,BL.metricBaseline,Literal(369)))
for k in ("Decks_CodeSlides","Sources_Clean","LambdaReading"):
    ev=EX["Ev15_"+k]; t=Graph()
    for tr in g.triples((ev,None,None)): t.add(tr)
    t.serialize(f"/tmp/ev_{k}.ttl",format="turtle")
    r=subprocess.run([sys.executable,"/home/claude/backlog-roadmap-framework/03-tooling/backlog_evidence_bridge_v1_1_0.py",f"/tmp/ev_{k}.ttl","--workspace",".","--test-command","bash {spec} {id}","-o",f"/tmp/evo_{k}.ttl"],capture_output=True,text=True); print(r.stdout.splitlines()[0][:60])
    o=Graph().parse(f"/tmp/evo_{k}.ttl")
    for p in (BL.evidenceVerified,BL.verifiedAt,BL.hasVerificationMethod):
        for x in o.objects(ev,p): g.add((ev,p,x))
g.serialize(reg,format="turtle")
P
