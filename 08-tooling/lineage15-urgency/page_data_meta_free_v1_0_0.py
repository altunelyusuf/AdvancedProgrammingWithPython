#!/usr/bin/env python3
"""page_data_meta_free 1.0.0 (Lineage15, ST15_Sources_Clean): deletes the example/definition/io keys of the page-data nodes that name book-metadata classes
(page_meta_clean META and EXTRA), so a rebuild needs no post-build clean. Edits the newest page data of the chapter in place only if it is not yet committed.
Usage: page_data_meta_free_v1_0_0.py NN [NN...]"""
import sys, os, re, json, glob, subprocess
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, T)
import page_meta_clean_v1_0_0 as M
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
for a in sys.argv[1:]:
    ch = "ch" + a.zfill(2); p = sorted(glob.glob(f"{T}/{ch}-page/page_data_v*.json"), key=sv)[-1]
    if not subprocess.run(["git", "-C", T, "ls-files", "--error-unmatch", p], capture_output=True).returncode: sys.exit(p + " is committed; make a new version first")
    d = json.load(open(p, encoding="utf-8")); n = 0
    for x in d["nodes"]:
        if x["id"] in M.META or (ch, x["id"]) in M.EXTRA:
            for k in ("example", "definition", "io"):
                if k in x: del x[k]; n += 1
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False); print(ch, os.path.basename(p), "fields cleared", n)
