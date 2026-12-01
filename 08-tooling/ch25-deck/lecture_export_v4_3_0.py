#!/usr/bin/env python3
"""Exports the chapter 25 deck 4.3.0 (42 slides) slide titles and speaker notes to ch25-page/lecture_v4_3_0.json, the Lecture tab of the chapter 25 page v9.115.0
(new file over lecture_v1_0_0.json, which describes the first-version deck that no longer matches; Lineage14, story ST14_Page_25_R). A code slide is linked by hand to the page
concept its example shows; every concept id is checked against the concept ids of the newest page data json of the chapter that holds nodes. Other slides carry no concept.
Usage: lecture_export_v4_3_0.py <deck.pptx> <python-version>"""
__version__ = "4.3.0"
import ast, glob, json, os, sys
from pptx import Presentation
HERE = os.path.dirname(os.path.abspath(__file__))
_pf = sorted(glob.glob(os.path.join(HERE, "..", "ch25-page", "page_data_v*.json")), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")])
IDS = {n["id"] for n in json.load(open(_pf[-1]))["nodes"]}
_src = open(os.path.join(HERE, "spec_v4_0_0", "content_v4_0_0.py"), encoding="utf-8").read()
_i = _src.index("PLAN = ["); _plan = ast.literal_eval(_src[_i + len("PLAN = "):_src.index("\n\nROUTE_RUNS")])
EX = {"start": "StartAThread", "args": "ArgsAndKwargs", "life": "ThreadObjectsInfo", "join": "JoinWaits", "daemon": "DaemonDiesWithProgram", "printed": "PrintedListingJoinFails",
      "fixed": "FixedListingSkipsComics", "lost": "LostUpdates", "lock": "LockFixesCounter", "dead": "DeadlockWithTwoLocks", "sem": "SemaphoreLimits", "queue": "QueueHandsOver",
      "pool": "MapKeepsOrder", "future": "FutureStates", "gil": "GilStatus", "proc": "ProcessesDoNotShareVariables", "async": "BlockingCallStallsLoop"}
CONCEPT = {i: EX[p[1]] for i, p in enumerate(_plan, 1) if p[0] == "code"}
bad = sorted({v for v in CONCEPT.values() if v not in IDS})
if bad: raise SystemExit("REFUSED: unknown concept ids %r" % bad)
dst = os.path.join(HERE, "..", "ch25-page", "lecture_v4_3_0.json")
if os.path.exists(dst): raise SystemExit("refusing to overwrite " + dst)
prs = Presentation(sys.argv[1]); out = []
for i, sl in enumerate(prs.slides, 1):
    texts = [sh.text_frame.text for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
    title = sl.shapes.title.text_frame.text if sl.shapes.title is not None and sl.shapes.title.has_text_frame and sl.shapes.title.text_frame.text.strip() else texts[0]
    out.append({"n": i, "title": title, "say": sl.notes_slide.notes_text_frame.text.strip(), "concept": CONCEPT.get(i, ""), "visual": ""})
json.dump({"_version": __version__, "_deck": "4.3.0", "_python": sys.argv[2], "slides": out}, open(dst, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("lecture_v4_3_0.json:", len(out), "slides,", sum(1 for s in out if s["concept"]), "linked to a concept")
