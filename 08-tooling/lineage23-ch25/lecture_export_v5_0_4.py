#!/usr/bin/env python3
"""Exports the chapter 25 deck 5.0.4 (59 slides) to ch25-page/lecture_v5_0_4.json, the Lecture tab of the chapter 25 page 9.116.0 (Lineage 23, story Page25).
Every slide gives its title and its speaker note in full; a code slide is linked to the concept of the page that its example shows (the ids are checked against the nodes of the newest page data).
Usage: lecture_export_v5_0_4.py <deck.pptx> <python-version>"""
__version__ = "5.0.4"
import ast, glob, json, os, sys
from pptx import Presentation
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "spec_v5_0_0"))
import content_v5_0_0 as C
_pf = sorted(glob.glob(os.path.join(ROOT, "08-tooling", "ch25-page", "page_data_v9_115_0.json")))
IDS = {n["id"] for n in json.load(open(_pf[-1]))["nodes"]}
EX = {"shared": "StartAThread", "gil": "GilStatus", "iobound": "WaitingThreadsOverlap", "create": "ArgsAndKwargs", "startjoin": "JoinWaits", "once": "StartOnce",
      "daemon": "DaemonDiesWithProgram", "printed": "TheXkcdDownloader", "fixed": "TheXkcdDownloader", "race": "LostUpdates", "lock": "LockFixesCounter",
      "dead": "DeadlockWithTwoLocks", "sem": "SemaphoreLimits", "queue": "QueueHandsOver", "event": "EventSignals", "pool": "MapKeepsOrder", "future": "FutureStates",
      "future2": "FutureStates", "future3": "CancelPending", "asc": "PoolBasics", "proc": "ProcessesDoNotShareVariables", "async": "GatherOverlapsWaits"}
CONCEPT = {i: EX[p[1]] for i, p in enumerate(C.PLAN, 1) if p[0] == "code"}
assert len(CONCEPT) == 22, len(CONCEPT)
bad = sorted({v for v in CONCEPT.values() if v not in IDS})
if bad: raise SystemExit("REFUSED: unknown concept ids %r" % bad)
dst = os.path.join(ROOT, "08-tooling", "ch25-page", "lecture_v5_0_4.json")
if os.path.exists(dst): raise SystemExit("refusing to overwrite " + dst)
prs = Presentation(sys.argv[1]); out = []
for i, sl in enumerate(prs.slides, 1):
    texts = [sh.text_frame.text for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
    title = sl.shapes.title.text_frame.text if sl.shapes.title is not None and sl.shapes.title.has_text_frame and sl.shapes.title.text_frame.text.strip() else texts[0]
    out.append({"n": i, "title": title, "say": sl.notes_slide.notes_text_frame.text.strip(), "concept": CONCEPT.get(i, ""), "visual": ""})
json.dump({"_version": __version__, "_deck": "5.0.4", "_python": sys.argv[2], "slides": out}, open(dst, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("lecture_v5_0_4.json:", len(out), "slides,", sum(1 for s in out if s["concept"]), "linked to a concept")
