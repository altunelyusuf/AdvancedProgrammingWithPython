#!/usr/bin/env python3
"""Matching code: every example of a chapter manifest is compared with the code on its deck slide
and with the code in the chapter page. Lab libraries are named but not compared when none exists.
usage: matching_code_v1_0_0.py MANIFEST DECK PAGE_HTML [LABLIB]"""
import json, re, sys, os, html
from pptx import Presentation
man, deck, page = sys.argv[1:4]; lab = sys.argv[4] if len(sys.argv) > 4 else None
M = json.load(open(man)); ex = M["examples"]
norm = lambda s: [re.sub(r"\s+", " ", l.strip()) for l in s.splitlines() if l.strip()]
prs = Presentation(deck)
def slide_lines(i):
    out = []
    for sh in prs.slides[i-1].shapes:
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs: out.append(re.sub(r"\s+"," ","".join(r.text for r in p.runs).strip()))
        if getattr(sh,"has_table",False) and sh.has_table:
            for r in sh.table.rows:
                for c in r.cells: out += [re.sub(r"\s+"," ",x.strip()) for x in c.text.splitlines()]
    return [l for l in out if l]
P = open(page, encoding="utf-8").read()
Pn = re.sub(r"\s+", " ", html.unescape(P.replace("\\n", "\n").replace('\\"', '"').replace("\\u003c","<").replace("\\u003e",">").replace("\\u0026","&").replace("\\/","/")))
diff = 0; rows = []
for e in ex:
    lines = norm(e["code"]); sl = set(slide_lines(e["slide"]))
    miss_d = [l for l in lines if l not in sl and not any(l in s for s in sl)]
    miss_p = [l for l in lines if l not in Pn and json.dumps(l,ensure_ascii=False)[1:-1] not in P and json.dumps(l)[1:-1] not in P and html.escape(l) not in P]
    rows.append((e["order"], e["id"], e["slide"], len(lines), len(miss_d), len(miss_p)))
    for l in miss_d: print(f"  DIFF deck  ex {e['id']} slide {e['slide']}: {l[:90]}")
    for l in miss_p: print(f"  DIFF page  ex {e['id']}: {l[:90]}")
    diff += len(miss_d) + len(miss_p)
print(f"manifest {os.path.basename(man)} deck {os.path.basename(deck)} page {os.path.basename(page)} lab library: {lab or 'none exists'}")
print(f"examples {len(ex)}; code lines compared {sum(r[3] for r in rows)}; deck differences {sum(r[4] for r in rows)}; page differences {sum(r[5] for r in rows)}")
print("RESULT", "MATCH" if diff == 0 else f"{diff} DIFFERENCES")
