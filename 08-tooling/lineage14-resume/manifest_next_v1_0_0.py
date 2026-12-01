#!/usr/bin/env python3
"""Write the next minor version of a chapter-code manifest naming the newest deck (code text unchanged; M1 verifies)."""
import sys,json,glob,re
n=sys.argv[1]
f=sorted(glob.glob(f"03-materials/ch{n}/page/chapter_code_ch{n}_v*.json"),key=lambda s:[int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)",s)[0]])[-1]
d=json.load(open(f))
deck=sorted(glob.glob(f"03-materials/ch{n}/*_3e_v*.pptx"),key=lambda s:[int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)",s)[0]])[-1]
a,b,c=map(int,d["version"].split("."))
d["version"]=f"{a}.{b+1}.0"; d["deck"]=deck
out=f"03-materials/ch{n}/page/chapter_code_ch{n}_v{a}_{b+1}_0.json"
json.dump(d,open(out,"w"),indent=1,ensure_ascii=False); print(out)
