#!/usr/bin/env python3
"""ch25_teach_check v1.0.1 -- measures what Lineage 23 changes in chapter 25 (SEN0414).
usage: ch25_teach_check.py DECK.pptx MANIFEST.json PAGE.html
Prints: concept_slides_ok (of 17), code_examples_over_limit, harness_lines, page_metadata_terms, page_concepts_ok (of 17). Exit 0.
v1.0.1: the words of a table count, the sub-subject list matches the deck (17 names). A concept slide: title starts with 'Concept: ', names one of the 17 sub-subjects, 40 to 90 words on the slide, no code.
Code limit: an example has at most 8 code lines, none of them test-harness lines (py(, box =, subprocess, sys.executable, print(repr()."""
import sys, re, json
from pptx import Presentation
SUB = ["Threads and shared memory","The global interpreter lock","I/O-bound and CPU-bound work","Creating a thread","start() and join()","Daemon threads",
 "Race conditions","Lock","Deadlock","Semaphore","queue.Queue","Event","ThreadPoolExecutor","Future","as_completed","Processes","asyncio"]
HARNESS = re.compile(r"\bpy\(|\bbox\s*=|subprocess|sys\.executable|repr\(")
META = ["ontology","subject tab","concept map","subject agent","taxonomy","sparql","a-box","t-box","triple","class diagram","erd","node","relation"]
def deck(path):
    ok = 0; names = []
    for s in Presentation(path).slides:
        t = [sh.text_frame.text for sh in s.shapes if sh.has_text_frame]
        t += [c.text for sh in s.shapes if sh.has_table for r in sh.table.rows for c in r.cells]
        if not t or not t[0].startswith("Concept: "): continue
        rest = t[0][9:].strip(); name = next((n for n in sorted(SUB, key=len, reverse=True) if rest == n or (rest.startswith(n) and not rest[len(n)].isalnum())), rest)
        w = sum(len(x.split()) for x in t[1:])
        code = any(sh.has_text_frame and "Courier" in "".join((r.font.name or "") for p in sh.text_frame.paragraphs for r in p.runs) for sh in s.shapes)
        if name in SUB and 40 <= w <= 90 and not code and name not in names: ok += 1; names.append(name)
    return ok
def manifest(path):
    m = json.load(open(path)); ex = m["examples"] if isinstance(m, dict) else m; over = 0; harness = 0
    for e in ex:
        lines = [l for l in e["code"].split("\n") if l.strip()]; h = sum(1 for l in lines if HARNESS.search(l)); harness += h
        if len(lines) > 8 or h: over += 1
    return over, harness
def page(path):
    h = open(path, encoding="utf8").read(); d = json.loads(re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>', h, re.S).group(1))
    ok = sum(1 for n in SUB if any(u["title"].startswith("Concept: "+n) and len(u["say"].split()) >= 80 for u in d["lecture"]))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1400,"height":900}); pg.goto("file://"+path); pg.wait_for_timeout(1500)
        txt = pg.inner_text("body").lower(); b.close()
    first = txt[:3000]
    return sum(len(re.findall(re.escape(t), first)) for t in META), ok
if __name__ == "__main__":
    dk, mf, pg = sys.argv[1:4]
    a = deck(dk); b, c = manifest(mf); d, e = page(pg)
    print(f"concept_slides_ok {a}\ncode_examples_over_limit {b}\nharness_lines {c}\npage_metadata_terms {d}\npage_concepts_ok {e}")
