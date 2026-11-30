#!/usr/bin/env python3
"""page_data_sync 1.1.0 (Lineage15): writes the NEXT page-data version of a chapter whose lecture titles and notes ('say') are the newest deck's titles and notes
(slide by slide), so the page carries what the deck says. Then run page_rebuild_v1_1_1.py NN --data-ready.  Usage: page_data_sync_v1_0_0.py NN"""
import sys, os, re, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("c", os.path.join(os.path.dirname(os.path.abspath(__file__)), "deck_page_compliance_v1_0_0.py"))
src = open(spec.origin).read().replace("\nmain()\n", "\n"); ns = {"__name__": "c", "__file__": spec.origin}; exec(src, ns)
nn = sys.argv[1].zfill(2); ch = "ch" + nn; R = ns["ROOT"]; T = R + "/08-tooling"
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
deck = ns["latest"](f"{R}/03-materials/{ch}/SEN0414_Ch{nn}_*_3e_v*.pptx")
page = sorted(glob.glob(f"{R}/03-materials/{ch}/page/sen0414_{ch}_page_v*.html"), key=sv)[-1]; cur = sv(page)
datas = sorted(glob.glob(f"{T}/{ch}-page/page_data_v*.json"), key=sv); d = json.load(open(datas[-1], encoding="utf-8"))
pv = "%d_%d_%d" % (cur[0], cur[1] + 1, 0); dnew = f"{T}/{ch}-page/page_data_v{pv}.json"
if os.path.exists(dnew): sys.exit("refusing to overwrite " + dnew)
D = ns["deck_info"](deck)
if len(D) != len(d["lecture"]):   # the page lecture is older than the deck: one lecture entry per deck slide; the concept of each slide comes from chNN-page/lecture_concepts_v1_0_0.json {slide: concept}
    cm = json.load(open(f"{T}/{ch}-page/lecture_concepts_v1_0_0.json", encoding="utf-8")); known = {x["concept"] for x in d["lecture"] if x["concept"]} | set(cm.values()) - {""}
    d["lecture"] = [{"n": s["n"], "title": s["title"], "say": s["notes"], "concept": cm.get(str(s["n"]), ""), "visual": ""} for s in D]
    print("lecture rebuilt from the deck:", len(D), "slides,", len({x["concept"] for x in d["lecture"] if x["concept"]}), "concepts")
for x, s in zip(d["lecture"], D):
    assert str(x["n"]) == str(s["n"]); x["title"] = s["title"]; x["say"] = s["notes"]
d["_version"] = pv.replace("_", ".")
json.dump(d, open(dnew, "w", encoding="utf-8"), ensure_ascii=False); print("wrote", dnew, "from", os.path.basename(deck))
