#!/bin/bash
# builds register 1.37.0 from 1.36.0 (git HEAD) and bridge-verifies the two new evidence records
cd /home/claude/advancedprogrammingwithpython || exit 1
git checkout HEAD -- 07-lineage/sen0414_ch2125corr_lineage_v1_36_0.ttl; rm -f 07-lineage/sen0414_ch2125corr_lineage_v1_37_0.ttl
python3 08-tooling/lineage14-opening/register_step_v1_1_0.py step 1.37.0 "1.37.0 (2026-12-01): ST15_Decks_CodeSlides and ST15_Sources_Clean and their four tasks Done with the evidence of the counts, the compliance runs and ten page logs (bridge-verified); observations of the objectives they move; change request on the reading of the lambda objective" 08-tooling/lineage15-urgency/mv_decks_sources_done.json 08-tooling/lineage15-urgency/decks_sources_done_extra_v1_0_0.ttl | tail -1
python3 - <<'P'
import subprocess,sys
from rdflib import Graph, Namespace
BL=Namespace("http://example.org/backlog#"); EX=Namespace("http://example.org/sen0414-ch2125corr-lineage#")
reg="07-lineage/sen0414_ch2125corr_lineage_v1_37_0.ttl"; g=Graph().parse(reg)
for k in ("Decks_CodeSlides","Sources_Clean"):
    ev=EX["Ev15_"+k]; t=Graph()
    for tr in g.triples((ev,None,None)): t.add(tr)
    t.serialize(f"/tmp/ev_{k}.ttl",format="turtle")
    r=subprocess.run([sys.executable,"/home/claude/backlog-roadmap-framework/03-tooling/backlog_evidence_bridge_v1_1_0.py",f"/tmp/ev_{k}.ttl","--workspace",".","--test-command","bash {spec} {id}","-o",f"/tmp/evo_{k}.ttl"],capture_output=True,text=True); print(r.stdout.splitlines()[0][:60])
    o=Graph().parse(f"/tmp/evo_{k}.ttl")
    for p in (BL.evidenceVerified,BL.verifiedAt,BL.hasVerificationMethod):
        for x in o.objects(ev,p): g.add((ev,p,x))
g.serialize(reg,format="turtle")
P
git rm -q --cached 07-lineage/sen0414_ch2125corr_lineage_v1_36_0.ttl; rm 07-lineage/sen0414_ch2125corr_lineage_v1_36_0.ttl
