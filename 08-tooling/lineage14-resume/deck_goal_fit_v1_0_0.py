#!/usr/bin/env python3
"""Fit goal lines: two-line goal box (10 pt) between title and code; writes next patch version."""
import sys,glob,re
from pptx import Presentation
from pptx.util import Inches,Pt
n=sys.argv[1]
src=sorted(glob.glob(f"03-materials/ch{n}/*_v4_3_0.pptx"))[0]
p=Presentation(src)
for s in p.slides:
    for x in s.shapes:
        if x.name=="title" and x.top<Inches(0.2) and x.height>Inches(0.44): x.height=Inches(0.44)
        if x.name=="goal":
            x.top=Inches(0.56); x.height=Inches(0.34)
            tf=x.text_frame; tf.word_wrap=True
            tf.margin_top=tf.margin_bottom=0
            for para in tf.paragraphs:
                for r in para.runs: r.font.size=Pt(10)
dst=src.replace("_v4_3_0","_v4_3_1")
p.save(dst); print(dst)
