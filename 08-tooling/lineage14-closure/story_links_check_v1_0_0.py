#!/usr/bin/env python3
"""Story pictures and links of a deck: every story slide must carry a picture credit with a licence,
and every hyperlink of the deck is opened with a plain client name (no contact data).
usage: story_links_check_v1_0_0.py DECK [DECK...]"""
import re, sys, requests, time
from pptx import Presentation
LIC = re.compile(r"public domain|CC BY(-SA)?(-NC)?\s*[\d.]+|CC0|GFDL|licen[cs]e", re.I)
bad = 0
cache = {}
def status(u):
    if u in cache: return cache[u]
    st = None
    for a in range(3):
        try:
            r = requests.get(u, timeout=40, headers={"User-Agent": "Mozilla/5.0"}, stream=True, allow_redirects=True)
            st = r.status_code; r.close()
            if st in (429, 503): time.sleep(5*(a+1)); continue
            break
        except Exception as e: st = type(e).__name__; time.sleep(3)
    cache[u] = st; return st
for deck in sys.argv[1:]:
    prs = Presentation(deck); stories = 0; nolic = []; links = {}
    for i, s in enumerate(prs.slides, 1):
        txt = "\n".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
        if txt.lstrip().startswith("Story:"):
            stories += 1
            if not LIC.search(txt): nolic.append(i)
        for sh in s.shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.hyperlink and r.hyperlink.address: links.setdefault(r.hyperlink.address, []).append(i)
            if sh.shape_type != 6 and sh.click_action and sh.click_action.hyperlink and sh.click_action.hyperlink.address:
                links.setdefault(sh.click_action.hyperlink.address, []).append(i)
    print(f"== {deck.split('/')[-1]}: story slides {stories}; without licence credit {nolic}; links {len(links)}")
    for u, sl in links.items():
        st = status(u); ok = isinstance(st, int) and st < 400
        if not ok: bad += 1
        print(f"  {'OK ' if ok else 'BAD'} {st} slide {sl[0]} {u}")
    bad += len(nolic)
print("RESULT", "CLEAN" if bad == 0 else f"{bad} FINDINGS")
sys.exit(0 if bad == 0 else 1)
