#!/bin/bash
# builds register 1.38.0 from 1.37.0 (git HEAD): lambda reading accepted, its story with bridge-verified evidence
cd /home/claude/advancedprogrammingwithpython || exit 1
git checkout HEAD -- 07-lineage/sen0414_ch2125corr_lineage_v1_37_0.ttl; rm -f 07-lineage/sen0414_ch2125corr_lineage_v1_38_0.ttl
python3 - <<'P'
from rdflib import Graph
g=Graph(); D="08-tooling/lineage15-urgency/"
for f in ("lambda_reading_extra_v1_0_0.ttl","lambda_story_extra_v1_0_0.ttl"): g.parse(D+f)
g.serialize("/tmp/lambda_all_extra.ttl",format="turtle")
P
python3 08-tooling/lineage14-opening/register_step_v1_1_0.py step 1.38.0 "1.38.0 (2026-12-01): the Owner reads the lambda objective as a construct of the language: change request CR15_LambdaReading accepted after an impact assessment and fulfilled by the story ST15_LambdaReading (Done, bridge-verified), scope exclusion for the Greek letter name, baseline restated 371 to 369, observations 0 (lambda) and 24 (chapters meeting all rulings)" 08-tooling/lineage15-urgency/mv_lambda_reading.json /tmp/lambda_all_extra.ttl | tail -1
python3 - <<'P'
import subprocess,sys
from rdflib import Graph, Namespace, Literal
BL=Namespace("http://example.org/backlog#"); EX=Namespace("http://example.org/sen0414-ch2125corr-lineage#")
reg="07-lineage/sen0414_ch2125corr_lineage_v1_38_0.ttl"; g=Graph().parse(reg)
g.remove((EX.Metric_Obj15_PagesLambda,BL.metricBaseline,None)); g.add((EX.Metric_Obj15_PagesLambda,BL.metricBaseline,Literal(369)))
ev=EX.Ev15_LambdaReading; t=Graph()
for tr in g.triples((ev,None,None)): t.add(tr)
t.serialize("/tmp/ev_l.ttl",format="turtle")
r=subprocess.run([sys.executable,"/home/claude/backlog-roadmap-framework/03-tooling/backlog_evidence_bridge_v1_1_0.py","/tmp/ev_l.ttl","--workspace",".","--test-command","bash {spec} {id}","-o","/tmp/evo_l.ttl"],capture_output=True,text=True); print(r.stdout.splitlines()[0][:70])
o=Graph().parse("/tmp/evo_l.ttl")
for p in (BL.evidenceVerified,BL.verifiedAt,BL.hasVerificationMethod):
    for x in o.objects(ev,p): g.add((ev,p,x))
g.serialize(reg,format="turtle")
P
git rm -q 07-lineage/sen0414_ch2125corr_lineage_v1_37_0.ttl
