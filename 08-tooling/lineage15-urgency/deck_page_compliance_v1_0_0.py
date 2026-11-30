#!/usr/bin/env python3
"""PPT-vs-page compliance control (Lineage15), one generic tool for every chapter.
Usage: deck_page_compliance_v1_0_0.py NN [--deck F.pptx] [--page F.html] [--json OUT]
Checks (each reported pass/fail):
 1 slide-count      deck slides == page lecture slides
 2 titles           each deck slide title == page lecture title (same number)
 3 notes            each deck slide notes == page lecture 'say'
 4 code-frames      every deck code frame, in order, equals a page example (full text, not first line)
 5 no-analogy       no analogy wording in deck text/notes or page text
"""
import sys, re, json, glob, os, html
from pptx import Presentation
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ANALOGY = re.compile(r"everyday picture|analogy|analogies|think of (it|this) as|like a (crate|jug|recipe)", re.I)
norm = lambda t: re.sub(r"\s+", " ", (t or "")).strip()
ncode = lambda t: "\n".join(l.rstrip() for l in (t or "").replace("\r", "").strip("\n").split("\n"))

def latest(pattern):
    def key(p):
        m = re.search(r"_v(\d+)_(\d+)_(\d+)", p); return tuple(map(int, m.groups())) if m else (0,)
    fs = sorted(glob.glob(pattern), key=key); return fs[-1] if fs else None

def deck_info(path):
    prs = Presentation(path); out = []
    named = any(sh.name.lower().startswith("code") for sl in prs.slides for sh in sl.shapes)
    for i, s in enumerate(prs.slides, 1):
        title, codes, texts = "", [], []
        for sh in s.shapes:
            if not sh.has_text_frame: continue
            runs = [r for p in sh.text_frame.paragraphs for r in p.runs]
            txt = sh.text_frame.text
            if sh.name.lower().startswith("code") or (not named and runs and any((r.font.name or "").startswith("Courier") for r in runs)):
                codes.append(txt)
            else:
                texts.append(txt)
        t = s.shapes.title.text_frame.text if s.shapes.title is not None else ""
        if not t:
            cand = [sh for sh in s.shapes if sh.has_text_frame and sh.name.lower().startswith("title")]
            t = cand[0].text_frame.text if cand else ""
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        out.append(dict(n=i, title=t, notes=notes, codes=codes, texts=texts))
    return out

def page_info(path):
    s = open(path, encoding="utf8").read()
    def arr(key):
        i = s.find('"%s": [' % key)
        if i < 0: return []
        return json.JSONDecoder().raw_decode(s[s.index("[", i):])[0]
    ex = arr("examples"); ex0 = ex
    if True:  # newer pages carry code as a chapter-code manifest; it is used when it holds more examples than the page list
        i = s.find('"chaptercode": {')
        if i >= 0:
            cc = json.JSONDecoder().raw_decode(s[s.index("{", i):])[0]
            f = os.path.join(ROOT, cc.get("file", ""))
            ex = cc["examples"] if isinstance(cc.get("examples"), list) else (json.load(open(f)) if os.path.exists(f) else [])
            if isinstance(ex, dict): ex = ex.get("examples", [])
            ex = ex if len(ex) >= len(ex0) else ex0
    return arr("lecture"), ex, s

def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    nn = a[0].zfill(2)
    opt = lambda f: a[a.index(f) + 1] if f in a else None
    deck = opt("--deck") or latest(f"{ROOT}/03-materials/ch{nn}/SEN0414_Ch{nn}_*_3e_v*.pptx")
    page = opt("--page") or latest(f"{ROOT}/03-materials/ch{nn}/page/sen0414_ch{nn}_page_v*.html")
    D = deck_info(deck); L, E, raw = page_info(page)
    res = {}
    res["slide-count"] = ([] if len(D) == len(L) else [f"deck {len(D)} vs page {len(L)}"])
    byn = {x["n"]: x for x in L}
    res["titles"] = [f"s{d['n']}: deck '{d['title']}' vs page '{byn.get(d['n'],{}).get('title')}'"
                     for d in D if norm(d["title"]) != norm(byn.get(d["n"], {}).get("title"))]
    res["notes"] = [f"s{d['n']}" for d in D if norm(d["notes"]) != norm(byn.get(d["n"], {}).get("say"))]
    dc = [ncode(c) for d in D for c in d["codes"]]
    pc = [ncode(e.get("code")) for e in E]
    miss = []; j = 0
    for k, c in enumerate(dc):
        while j < len(pc) and pc[j] != c: j += 1
        if j == len(pc): miss.append(f"deck code frame #{k+1} not found in order: {c[:50]!r}"); j = 0
        else: j += 1
    res["code-frames"] = miss
    bad = []
    for d in D:
        for t in [d["notes"], d["title"]] + d["texts"]:
            if ANALOGY.search(t or ""): bad.append(f"deck s{d['n']}: {ANALOGY.search(t).group(0)}")
    body = html.unescape(raw)
    for m in ANALOGY.finditer(body): bad.append("page: " + m.group(0))
    import importlib.util as iu
    sp = iu.spec_from_file_location("toc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "deck_toc_sync_v1_0_0.py")); tm = iu.module_from_spec(sp); sp.loader.exec_module(tm)
    prs = Presentation(deck)
    for i, sl in enumerate(prs.slides, 1):
        for sh in sl.shapes:
            if getattr(sh, "has_table", False) and sh.has_table:
                for r in sh.table.rows:
                    for c in r.cells:
                        m = ANALOGY.search(c.text)
                        if m: bad.append(f"deck s{i} table: {m.group(0)}")
    res["contents-tables"] = [f"s{a}: row {b} still '{c}'" for a, b, c in tm.stale(prs)]
    res["no-analogy"] = bad[:40] + ([f"... {len(bad)} total"] if len(bad) > 40 else [])
    ok = 0
    print(f"ch{nn}  deck={os.path.basename(deck)}  page={os.path.basename(page)}")
    for k, v in res.items():
        print(f"  {'PASS' if not v else 'FAIL'}  {k}" + (f"  ({len(v)})" if v else ""))
        for x in v[:3]: print("        ", x)
        ok += not v
    print(f"  => {ok}/{len(res)}")
    if opt("--json"): json.dump(res, open(opt("--json"), "w"), indent=1)
    sys.exit(0 if ok == len(res) else 1)
main()
