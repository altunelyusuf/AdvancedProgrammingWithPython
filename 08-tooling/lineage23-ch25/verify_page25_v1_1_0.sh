#!/bin/bash
# usage: verify_page25_v1_0_0.sh PAGE MANIFEST DECK  (run from the repository root; verifies the chapter 25 page from the files)
P=$1; M=$2; D=$3
echo "# Verification of $P on $(date -u +%F\ %T)Z (sha256 $(sha256sum $P | cut -c1-16))"
echo "## teaching check"; python3 08-tooling/lineage23-ch25/ch25_teach_check_v1_0_1.py $D 03-materials/ch25/page/chapter_code_ch25_v2_0_4.json $PWD/$P
echo "## page against its manifest and the deck"
python3 -I - $P $M <<'PY'
import json, re, sys
raw = open(sys.argv[1], encoding="utf-8").read(); man = json.load(open(sys.argv[2], encoding="utf-8"))
d = json.loads(re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>', raw, re.S).group(1))
cc = d["chaptercode"]["examples"]
same = [a["code"] == b["code"] and a["expected"] == b["expected"] and a.get("recorded") for a, b in zip(cc, man["examples"])]
print("chapter code of the page equals the manifest (code, expected result, recorded reason): %d of %d" % (sum(1 for x in same if x), len(man["examples"])))
print("concept examples that repeat slide code:", sum(1 for e in d["examples"] if any(e["code"] == c["code"] for c in cc)))
vis = re.sub(r"<(script|style)\b.*?</\1>", " ", raw, flags=re.S)
print("run-in-order item in the page:", "runorder" in raw)
print("lambda written as code:", len(re.findall(r"\blambda\b[^:\n]{0,40}:", re.sub(r"<[^>]+>", " ", vis))))
print("analogy words in the visible text:", len(re.findall(r"\bEveryday picture|\banalog(?:y|ies)\b|restaurant|pager|think of", re.sub(r"<[^>]+>", " ", vis), re.I)))
print("title:", d["title"]); print("lecture slides:", len(d["lecture"]), "| the title and text of the first view name the stand-in site:", "stand-in" in d["notice"])
PY
echo "## page A-box against the page shapes"
python3 - <<'PY'
import rdflib, pyshacl, glob
ont = rdflib.Graph()
for f in glob.glob("/home/claude/Ontologies/interactive-page-ontology/01-ontologies/*.ttl"): ont.parse(f, format="turtle")
g = rdflib.Graph(); g.parse("03-materials/ch25/page/sen0414_ch25_page_abox_v9_117_0.ttl", format="turtle")
ok, _, _ = pyshacl.validate(g, shacl_graph="03-materials/sen0414_page_shapes_v1_0_0.ttl", ont_graph=ont, inference="none"); print("Conforms:", ok)
PY
echo "## CME gap reading of the newest deck and page"; timeout 900 python3 08-tooling/lineage22-pages/cme_gap_reading_v1_2_0.py $PWD 25 2>&1 | grep -v "^CONFLICT" | cut -c1-200
echo "## page test 9.45.0 (long run, from 08-tooling/lineage23-ch25/ch25_page_9_117_0/page_test.log)"; tail -2 08-tooling/lineage23-ch25/ch25_page_9_117_0/page_test.log | cut -c1-200
