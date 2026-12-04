#!/usr/bin/env python3
"""Writes the inputs of the chapter 25 page 9.116.0 (Lineage 23, story Page25), built from deck 5.0.3 and its manifest 2.0.3:
  03-materials/ch25/page/chapter_code_ch25_v2_1_0.json   manifest 2.0.3 with a "recorded" reason on every example (a browser's Python cannot start a thread, a process or an event loop)
  08-tooling/ch25-page/page_data_v9_116_0.json           page data 9.115.0 with a plain title, the lecture of deck 5.0.3, no concept example that repeats slide code, the 22 slide examples as chapter code and a notice that matches them
Refuses to overwrite. Usage: page_inputs_make_v9_116_0.py"""
__version__ = "9.116.0"
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(H, "..", ".."))
sys.path.insert(0, os.path.join(H, "spec_v5_0_0"))
import notes_v5_0_0 as N
def put(path, obj):
    if os.path.exists(path): sys.exit("refusing to overwrite " + path)
    json.dump(obj, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False); print("wrote", os.path.relpath(path, R))
man = json.load(open(os.path.join(R, "03-materials/ch25/page/chapter_code_ch25_v2_0_3.json"), encoding="utf-8"))
T = "It starts a second thread, and a browser's Python has a threading module but cannot start one (Thread.start() raises RuntimeError)."
WHY = {k: T for k in ("shared", "iobound", "create", "startjoin", "once", "printed", "fixed", "race", "lock", "queue", "event", "sem")}
WHY["daemon"] = T + " It also needs a daemon thread that outlives the main program."
WHY["dead"] = T + " It also ends by a timeout on purpose."
WHY["gil"] = "It reads the build of the interpreter that made the deck (the global interpreter lock and the free-threaded switch), and a browser's Python is another build."
for k in ("pool", "future", "future2", "future3", "asc"): WHY[k] = "It runs a ThreadPoolExecutor, which starts threads, and a browser's Python cannot start one."
WHY["proc"] = "It starts a child process, and a browser cannot start a program: its Python raises an OSError that says emscripten does not support processes."
WHY["async"] = "A browser's Python already runs inside an event loop, so asyncio.run() cannot start another one."
assert set(WHY) == {e["id"] for e in man["examples"]}, set(WHY) ^ {e["id"] for e in man["examples"]}
m2 = dict(man); m2["version"] = "2.1.0"; m2["_note"] = "Version 2.1.0 over 2.0.3: the same 22 examples with a 'recorded' reason on each, because a browser's Python cannot start a thread, a process or an event loop."
m2["examples"] = [dict(e, recorded=WHY[e["id"]]) for e in man["examples"]]
mp = os.path.join(R, "03-materials/ch25/page/chapter_code_ch25_v2_1_0.json"); put(mp, m2)
d = json.load(open(os.path.join(H, "..", "ch25-page", "page_data_v9_115_0.json"), encoding="utf-8"))
lec = json.load(open(os.path.join(H, "..", "ch25-page", "lecture_v5_0_3.json"), encoding="utf-8"))["slides"]
d["_version"] = "9.116.0"; d["title"] = "Chapter 25: Threads"; d["lecture"] = lec
d["examples"] = []   # the slide code is in the Chapter code tab only; a concept example must not repeat it (CME material check, slide-code-apart)
d["chaptercode"] = {"file": "03-materials/ch25/page/chapter_code_ch25_v2_1_0.json", "version": "2.1.0", "examples": m2["examples"]}
d["notice"] = ("Python on this page: the page's own programs (the playground) run in your browser, in Python 3.13.2, while the examples of the deck ran under Python 3.14.6 on Linux with 2 CPUs; "
               "the research also timed the free-threaded 3.14.6 build and Python 3.13.14, 3.12.13 and 3.11.15. A browser's Python has a threading module but cannot start a thread or a program, "
               "so none of the 22 examples of the Chapter code tab runs here: every one is shown as recorded, each with its reason. "
               "The deck, whose text is the Lecture tab, is the deck 5.0.3 (59 slides): each of the 17 sub-subjects has a concept slide with its explanation before its example. "
               "Windows, macOS, more than 2 CPUs and the free-threaded build of Python 3.13 were never used for the deck's examples.")
put(os.path.join(H, "..", "ch25-page", "page_data_v9_116_0.json"), d)
