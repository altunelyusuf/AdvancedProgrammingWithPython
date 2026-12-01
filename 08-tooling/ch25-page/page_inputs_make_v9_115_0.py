#!/usr/bin/env python3
"""Writes the page inputs of the chapter 25 page v9.115.0 (Lineage14, story ST14_Page_25_R; built from the deck 4.3.0 and its chapter-code manifest 03-materials/ch25/page/chapter_code_ch25_v1_2_0.json):
  03-materials/ch25/page/chapter_code_ch25_v1_3_0.json   the manifest of the deck with a "recorded" reason on every example (17 of 17: a browser's Python cannot start a thread, a process or a socket)
  08-tooling/ch25-deck/examples_out_v9_115_0.json        one Lab / Playground cell per manifest example, same code, same order
  08-tooling/ch25-page/stories_img_v9_115_0.json         the five story pictures of the deck (files and licences in 03-materials/ch25/assets/story_images_v1_0_0.json), keyed by the ids of sen0414_ch25_stories_v2_0_0.py
  08-tooling/ch25-page/standin_v1_0_1.json               standin 1.0.0 with a new notice and one note for each example of the deck
Refuses to overwrite an existing file. Usage: ch25-page/page_inputs_make_v9_115_0.py"""
__version__ = "9.115.0"
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(H, "..", ".."))
sys.path.insert(0, os.path.join(R, "08-tooling/ch25-deck/spec_v4_0_0"))
def put(path, obj):
    if os.path.exists(path): sys.exit("refusing to overwrite " + path)
    json.dump(obj, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False); print("wrote", os.path.relpath(path, R))
man = json.load(open(os.path.join(R, "03-materials/ch25/page/chapter_code_ch25_v1_2_0.json"), encoding="utf-8"))
T = "It starts a second thread, and a browser's Python has a threading module but cannot start one (Thread.start() raises RuntimeError)."
WHY = {
    "start": T, "args": T, "life": T, "join": T, "daemon": T + " It also needs a daemon thread that outlives the main program.",
    "printed": "It starts threads that download pages from a local stand-in server, and a browser has neither the threads nor a socket to reach a server.",
    "fixed": "It starts threads that download pages from a local stand-in server, and a browser has neither the threads nor a socket to reach a server.",
    "lost": T + " The size of the lost updates also depends on the machine and the thread switch interval.",
    "lock": T, "dead": T + " It also ends by a timeout on purpose.", "sem": T, "queue": T,
    "pool": "It runs a ThreadPoolExecutor, which starts threads, and a browser's Python cannot start one.",
    "future": "It runs a ThreadPoolExecutor, which starts threads, and a browser's Python cannot start one.",
    "gil": "It times threads on the CPUs of the machine that made the deck, and a browser cannot start a thread or read that timing.",
    "proc": "It starts a child process, and a browser cannot start a program: its Python raises an OSError that says emscripten does not support processes.",
    "async": "It compares a blocking call, threads and a child process with asyncio, and a browser can start none of the three.",
}
assert set(WHY) == {e["id"] for e in man["examples"]}
man2 = dict(man); man2["version"] = "1.3.0"; man2["_note"] = "Version 1.3.0 over 1.2.0: the same examples with a 'recorded' reason on all 17, because a browser's Python cannot start a thread, a process or a socket."
man2["examples"] = [dict(e, recorded=WHY[e["id"]]) for e in man["examples"]]
put(os.path.join(R, "03-materials/ch25/page/chapter_code_ch25_v1_3_0.json"), man2)
ex = {"_version": "9.115.0", "_note": "Made from the chapter-code manifest 03-materials/ch25/page/chapter_code_ch25_v1_2_0.json (same code, same order): one cell per manifest example, name = the example's name."}
for e in man["examples"]: ex[e["name"]] = [[e["code"], ""]]
put(os.path.join(R, "08-tooling/ch25-deck/examples_out_v9_115_0.json"), ex)
lic = json.load(open(os.path.join(R, "03-materials/ch25/assets/story_images_v1_0_0.json"), encoding="utf-8"))
MAP = {"Munroe2005": "image_munroe.jpg", "Therac1985": "therac.png", "Semaphore1962": "dijkstra.jpg", "Blackout2003": "blackout.png", "DualCore2005": "image_athlon.jpg"}
si = {"_version": "9.115.0", "_note": "Story pictures for the chapter 25 page's Stories tab: files in 03-materials/ch25/assets, licences in story_images_v1_0_0.json there; the same mapping as the chapter 25 deck; credit = the deck's SlideCredit."}
for sid, fn in MAP.items(): si[sid] = [{"file": fn, "credit": lic[fn]["SlideCredit"]}]
put(os.path.join(H, "stories_img_v9_115_0.json"), si)
old = json.load(open(os.path.join(H, "standin_v1_0_0.json"), encoding="utf-8"))
notice = ("Python and libraries on this page: the page's own programs (the playground, and the concept examples that run) run in your browser, in Python 3.13.2, while the chapter's examples ran under Python 3.14.6 on Linux with 2 CPUs, requests 2.34.2 and beautifulsoup4 4.15.0; the research also timed the free-threaded 3.14.6 build and Python 3.13.14, 3.12.13 and 3.11.15. "
          "A browser's Python has a threading module but cannot start a thread, cannot start a program and has no sockets, so none of the 17 examples of the deck's Chapter code tab runs here: every one is shown as recorded, each with its reason. "
          "Stand-in: a local HTTP server on 127.0.0.1 stands in for xkcd.com; the real site was never contacted. "
          "The picture under the concept Fixed listing skips comics was drawn by the deck's program; it was not made on this page. "
          "The deck, whose text is the Lecture tab, is the deck 4.3.0 (42 slides). Windows, macOS, more than 2 CPUs and the free-threaded build of Python 3.13 were never used for the deck's examples.")
import notes_v4_0_0 as N
SUF = " Recorded under Python 3.14.6; it does not run on this page."
notes = {}; notes.update({e["name"]: N.RESULT_SAYS[e["id"]] + SUF for e in man["examples"]})
new = dict(old); new["notice"] = notice; new["example_notes"] = notes; new["_version"] = "1.0.1"
put(os.path.join(H, "standin_v1_0_1.json"), new)
