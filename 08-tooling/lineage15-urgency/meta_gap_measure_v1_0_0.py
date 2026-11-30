#!/usr/bin/env python3
"""meta_gap_measure 1.0.0 (Lineage15, story ST15_Sources_Clean, 2026-12-01): for each chapter builds the newest page version into a scratch folder with the page builder and counts what the post-build meta clean (page_meta_clean) would still have to remove: the metadata nodes and question-bank items the sources produce. The acceptance reads 0 for every chapter. Nothing in the repository is written. Usage: meta_gap_measure_v1_0_0.py [NN ...] [--json OUT]"""
import glob, json, os, re, shutil, subprocess, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
T = os.path.join(R, "08-tooling"); sys.path.insert(0, T)
import page_meta_clean_v1_0_0 as M
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
args = [a for a in sys.argv[1:] if a.isdigit()]; res = {}
for n in (args or ["%02d" % i for i in range(1, 26)]):
    ch = "ch" + n
    pages = sorted(glob.glob(f"{R}/03-materials/{ch}/page/sen0414_{ch}_page_v*.html"), key=sv)
    datas = sorted(glob.glob(f"{T}/{ch}-page/page_data_v*.json"), key=sv)
    if not pages or not datas: res[ch] = None; print(ch, "no page"); continue
    pv = "_".join(map(str, sv(datas[-1]))); d = json.load(open(datas[-1], encoding="utf-8"))
    if "_".join(map(str, sv(pages[-1]))) != pv: res[ch] = None; print(ch, "page and data versions differ", pv); continue
    oldh = open(pages[-1], encoding="utf8").read()
    names = dict(re.findall(r'data-kind="chapter" data-name="sen0414_ch\d\d_(domain_tbox|domain_abox|document)_v([\d_]+)\.ttl"', oldh))
    names.update(dict(re.findall(r'data-kind="research" data-name="sen0414_ch\d\d_(research)_v([\d_]+)\.ttl"', oldh)))
    pinv = ",".join("%s=%s" % (k, names[k]) for k in ("domain_tbox", "domain_abox", "document", "research"))
    import hashlib
    pin = f"/tmp/cmepin_{n}"; os.makedirs(pin, exist_ok=True)
    for st in d["course"]["corpus"]["standards"]:
        path = st["folder"] + "/" + st["path"]
        for r in subprocess.run(["git", "-C", "/home/claude/cme", "log", "--all", "--format=%h", "--", path], capture_output=True, text=True).stdout.split():
            b = subprocess.run(["git", "-C", "/home/claude/cme", "show", f"{r}:{path}"], capture_output=True).stdout
            if hashlib.sha256(b).hexdigest() == st["sha256"]:
                dest = os.path.join(pin, path); os.makedirs(os.path.dirname(dest), exist_ok=True); open(dest, "wb").write(b); break
    scr = f"/tmp/mg_{n}"; shutil.rmtree(scr, ignore_errors=True); os.makedirs(scr)
    env = dict(os.environ, CH_ONT_PIN=pinv, PAGE_TEMPLATE="course_page_template_v9_58_0.html", PAGE_VER=pv, PAGE_SCRATCH=scr, CME_REPO=pin)
    r = subprocess.run([sys.executable, f"{T}/sen0414_ch02_page_build_v4_18_5.py", n], env=env, capture_output=True, text=True)
    out = f"{scr}/sen0414_{ch}_page_v{pv}.html"
    if r.returncode or not os.path.exists(out): res[ch] = None; print(ch, "builder failed", r.stderr[-200:]); continue
    h = open(out, encoding="utf8").read(); h2, rep = M.clean(h, ch)
    res[ch] = dict(page=pv, removed=len(rep), items=rep[:6]); print(ch, pv, "to remove", len(rep), rep[:3])
if "--json" in sys.argv: json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1, ensure_ascii=False)
tot = sum(v["removed"] for v in res.values() if v); print("total to remove", tot)
