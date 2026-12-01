#!/usr/bin/env python3
"""page_objectives_measure 1.0.0 (Lineage14, 2026-12-01): reads the six page objectives of Lineage14 over the NEWEST page of chapters 21 to 25 (run from the repository root).
PageLambda    : sum of page_occurrences of the material check (no-lambda) on each newest page          (query of Obj14_PageLambda)
CodeParses    : sum of the frames the material check (code-parses) counts as failed                    (query of Obj14_CodeParses)
PageAnalogies : words 'Everyday picture' and 'analogy' in the visible text of the page (script and style removed)   (query of Obj14_PageAnalogies)
RunInOrder    : pages whose file opens the run-in-order top item ('runorder') and whose page test passed feature P8   (query of Obj14_RunInOrder)
PageAbox      : chapters whose page A-box of the SAME version as the newest page conforms to 03-materials/sen0414_page_shapes_v1_0_0.ttl under pyshacl   (query of Obj14_PageAbox)
PagesPassing  : chapters whose newest page has a test-results file of its version with 0 failed features   (query of Obj14_PagesPassing)"""
import glob, html, json, os, re, subprocess, sys
sv = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.", f)[-1]))
T = "08-tooling/"; tot = dict(lam=0, cp=0, an=0, rio=0, ab=0, pp=0)
for n in range(21, 26):
    deck = sorted(glob.glob(f"03-materials/ch{n}/*.pptx"), key=sv)[-1]
    page = sorted(glob.glob(f"03-materials/ch{n}/page/sen0414_ch{n}_page_v*.html"), key=sv)[-1]; ver = "_".join(map(str, sv(page)))
    mt = subprocess.run([sys.executable, T + "cme_material_check_v1_0_2.py", deck, page, "--taught", "lambda"], capture_output=True, text=True).stdout
    lam = sum(int(x) for x in re.findall(r"page_occurrences=(\d+)", mt))
    cp = sum(int(x) for x in re.findall(r"code-parses\s+\w+\s+failed (\d+)/", mt))
    raw = open(page, encoding="utf-8").read(); vis = re.sub(r"<(script|style)\b.*?</\1>", " ", raw, flags=re.S); vis = html.unescape(re.sub(r"<[^>]+>", " ", vis))
    an = len(re.findall(r"\bEveryday picture|\banalog(?:y|ies)\b", vis, re.I))
    tr = f"{T}ch{n}-page/test_results_v{ver}.json"; feats = json.load(open(tr))["features"] if os.path.exists(tr) else None
    p8 = feats is not None and any("top-level menu is uncrowded" in k and v["passed"] for k, v in feats.items())
    rio = int("runorder" in raw and p8)
    pp = int(feats is not None and all(v["passed"] for v in feats.values()))
    ab = f"03-materials/ch{n}/page/sen0414_ch{n}_page_abox_v{ver}.ttl"
    abx = int(os.path.exists(ab) and subprocess.run(["pyshacl", "-s", "03-materials/sen0414_page_shapes_v1_0_0.ttl", "-m", ab], capture_output=True, text=True).stdout.find("Conforms: True") >= 0)
    print(f"ch{n} {os.path.basename(page)} lambda={lam} code_parses_failed={cp} analogies={an} run_in_order={rio} abox_conforms={abx} page_test_passes={pp}")
    for k, v in (("lam", lam), ("cp", cp), ("an", an), ("rio", rio), ("ab", abx), ("pp", pp)): tot[k] += v
print("TOTAL PageLambda=%(lam)d CodeParses=%(cp)d PageAnalogies=%(an)d RunInOrder=%(rio)d PageAbox=%(ab)d PagesPassing=%(pp)d" % tot)
