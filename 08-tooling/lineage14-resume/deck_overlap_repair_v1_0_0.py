#!/usr/bin/env python3
"""Generic overlap repair: (1) move numbered balloons right of an overlong code block,
(2) per-slide geometry edits given as {slide:{shape_name:[(match_top,new_top,new_height)]}}. Writes next patch version."""
import sys,glob
from pptx import Presentation
from pptx.util import Inches
I=lambda v:Inches(v)
n=sys.argv[1]
src=sorted(glob.glob(f"03-materials/ch{n}/*_v4_3_1.pptx"))[0]
p=Presentation(src)
# (1) numbered balloons clear of code
for s in p.slides:
    sh=list(s.shapes)
    code=[x for x in sh if x.name=="code"]
    if not code: continue
    right=(code[0].left+code[0].width)/914400
    for x in sh:
        if x.name in("number","balloon") and x.top<code[0].top+code[0].height and x.left/914400>6.0 and x.left/914400<right+0.4:
            if x.name=="number": x.left=I(right+0.12)
            else:
                x.left=I(right+0.52); x.width=I(9.6-right-0.52)
# (2) per-slide edits: slide -> list of (shape name, nth, left,top,width,height; None keeps)
E21={32:[("chart",0,None,1.16,None,1.20),("table",0,None,2.42,None,0.95)]}
E22={34:[("number",0,None,3.10,None,None),("number",1,None,3.10,None,None),("number",2,None,3.10,None,None),
         ("balloon",0,None,3.07,None,None),("balloon",1,None,3.07,None,None),("balloon",2,None,3.07,None,None),
         ("watch out",0,None,3.46,None,None),("predict first",0,None,3.46,None,None),
         ("result label",0,None,3.95,None,None),("frame",0,None,4.21,None,None),("frame",1,None,4.21,None,None),
         ("result picture",0,None,4.24,None,None),("result picture",1,None,4.24,None,None),("table",0,None,4.22,None,None),
         ("visual note",0,None,4.92,None,None)]}
E23={13:[("chart",0,None,1.16,None,1.05)],
     14:[("table",1,None,2.45,None,1.20),("visual note",0,None,3.57,None,0.40)],
     36:[("title",0,None,0.18,None,0.58),("card",2,None,3.02,None,0.80),("story",2,None,3.02,None,0.80),("read",0,None,3.90,None,None)]}
E24={19:[("chart",0,None,1.16,None,1.25),("table",0,None,2.45,None,0.80),("table",1,None,3.30,None,1.05)]}
E={"21":E21,"22":E22,"23":E23,"24":E24}[n]
for i,edits in E.items():
    s=p.slides[i-1]
    for name,k,l,t,w,h in edits:
        x=[y for y in s.shapes if y.name==name][k]
        if l is not None: x.left=I(l)
        if t is not None: x.top=I(t)
        if w is not None: x.width=I(w)
        if h is not None: x.height=I(h)
for i in E:
    for x in p.slides[i-1].shapes:
        if x.has_table:
            for r in x.table.rows:
                for c in r.cells: c.margin_top=c.margin_bottom=Inches(0.015)
COLS={("21",32):[[1.95,1.30]]}
ROWH={("24",19):[0.2,0.3]}
for (nn,i),cw in COLS.items():
    if nn==n:
        for x in [y for y in p.slides[i-1].shapes if y.has_table]:
            for c,w in zip(x.table.columns,cw[0]): c.width=I(w)
for (nn,i),hs in ROWH.items():
    if nn==n:
        tb=[y for y in p.slides[i-1].shapes if y.has_table]
        tb[0].table.rows[0].height=I(0.2)
        for r in tb[0].table.rows: r.height=I(0.2)
        for r in tb[1].table.rows: r.height=I(0.3 if False else 0.3)
if n=="23":
    for r in [y for y in p.slides[13].shapes if y.has_table][1].table.rows: r.height=I(0.27)
dst=src.replace("_v4_3_1","_v4_3_2"); p.save(dst); print(dst)
