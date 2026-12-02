#!/usr/bin/env python3
"""cme_gap_reading v1.0.0 -- one reading of the failing items of the newest deck (and page) of chosen chapters of a course repository,
from the CME tools copied in this folder (PROVENANCE_v1_0_0.json) and the course's own deck standard. Reads only; writes nothing in the repository.

  cme_gap_reading.py REPO CH [CH ...] [--page] [--page-log LOG] [--baseline LOG] [--out LOG]

An item is one failing deck slide (a slide that fails several conditions counts once), one deck condition that cannot be located on a slide
(counted once, with its name), or one failing page feature. A condition that could not be run (deck-layout on a font with no metric-compatible
font) is listed as NOT RUN and is never an item and never a pass.
  --page        runs the course's page test (headless browser, minutes per chapter) and counts its failing features
  --page-log L  takes the page result lines (ITEM ... page ...) from an earlier reading's log L instead of running the test
  --baseline L  newly_failing = items of this reading that the earlier log L did not list
Output: one `ITEM chNN KIND REF CONDITION` line per item, a `chNN pass|fail` line per chapter and
        `TOTAL failing_items=N chapters_passing=M of K newly_failing=X`.
"""
import glob, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
newest = lambda pat: sorted(glob.glob(pat), key=lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[-1]])[-1]


def run(cmd, cwd=None, timeout=900):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd, timeout=timeout)
    return r.returncode, r.stdout + r.stderr


def material(deck, page, tmp):
    src = open(os.path.join(HERE, "cme_material_check_v3_0_0.py")).read()
    assert src.count("v['fail'][:5]") == 1, "the material check changed: the failure list line was not found once"
    mod = os.path.join(tmp, "cme_material_check_full.py"); open(mod, "w").write(src.replace("v['fail'][:5]", "v['fail']"))
    out = os.path.join(tmp, "m.json"); run([sys.executable, "-I", mod, deck, page, "--json", out])
    return json.load(open(out))["checks"]


def deck_items(ch, repo, tmp):
    d = newest(f"{repo}/03-materials/ch{ch:02d}/SEN0414_Ch{ch:02d}_*.pptx"); pg = newest(f"{repo}/03-materials/ch{ch:02d}/page/sen0414_ch{ch:02d}_page_v*.html")
    items, notrun = {}, []
    add = lambda ref, cond: items.setdefault(ref, set()).add(cond)
    for cond, v in material(d, pg, tmp).items():
        for f in v.get("first_failures", []):
            add(f"slide {f[0]}" if f[0] else f"chapter ({f[1][:40]})", cond)
    cc = os.path.join(HERE, "cme_chapter_check_v1_4_0.py")
    for sub in ("deck-frame", "code-lines", "charts-native", "deck-layout"):
        rc, o = run([sys.executable, "-I", cc, sub, d]); line = [l for l in o.splitlines() if "alone:" in l]; line = line[0] if line else o.strip()[-200:]
        if "alone: FAIL" in line:
            ms = re.findall(r"slide (\d+)", line); [add(f"slide {m}", sub) for m in ms] or add("chapter", sub)
        elif "alone: NOT RUN" in line: notrun.append((sub, line.split("NOT RUN")[1].strip()[:110]))
    rc, o = run([sys.executable, os.path.join(repo, "08-tooling/sen0414_deck_standard_check_v1_3_0.py"), f"{ch:02d}"], cwd=repo)
    for l in o.splitlines():
        m = re.match(r"(D\d+|M\d+) (FAIL|NOT_MEASURED)\b", l)
        if not m: continue
        slides = sorted({int(x) for x in re.findall(r"\((\d+), \d+\)", l)})
        if m.group(2) == "NOT_MEASURED": add("chapter-code manifest", m.group(1))
        elif slides: [add(f"slide {s}", m.group(1)) for s in slides]
        else: add("chapter", m.group(1))
    return d, items, notrun


def page_items(ch, repo):
    rc, o = run([sys.executable, os.path.join(repo, "08-tooling/sen0414_lineage_chapter_check_v1_2_0.py"), f"Page/Ch{ch:02d}"], cwd=repo, timeout=1500)
    m = re.search(r"temporary folder (\S+)", o); log = os.path.join(m.group(1), "test_output.log") if m else None
    feats = []
    if log and os.path.exists(log):
        for l in open(log, errors="replace"):
            if l.lstrip().startswith("[FAIL]"): feats.append(re.sub(r"\s+", " ", l.strip()[6:])[:70].strip())
    return feats


def main(a):
    if len(a) < 2: print(__doc__); return 2
    repo = os.path.abspath(a[0]); opt = lambda k: a[a.index(k) + 1] if k in a else None
    chs = [int(x) for x in a[1:] if x.isdigit()]
    lines, items, chap_fail = [], set(), {}
    prior_page = {}
    if opt("--page-log"):
        for l in open(opt("--page-log")):
            m = re.match(r"ITEM ch(\d+) page (.*)", l.rstrip("\n"))
            if m: prior_page.setdefault(int(m.group(1)), []).append(m.group(2))
    notruns = []
    with tempfile.TemporaryDirectory() as tmp:
        for ch in chs:
            d, di, nr = deck_items(ch, repo, tmp); notruns += [(ch, *x) for x in nr]
            its = {(f"ch{ch:02d}", "deck", ref, "+".join(sorted(cs))) for ref, cs in di.items()}
            if "--page" in a: pf = page_items(ch, repo)
            else: pf = prior_page.get(ch, [])
            its |= {(f"ch{ch:02d}", "page", "feature", f) for f in pf}
            items |= its; chap_fail[ch] = len([i for i in its])
            lines.append(f"# ch{ch:02d} newest deck {os.path.basename(d)}")
    for i in sorted(items): lines.append("ITEM %s %s %s %s" % (i[0], i[1], i[2], i[3]) if i[1] == "deck" else "ITEM %s page %s" % (i[0][2:] and i[0], i[3]))
    for ch, sub, why in notruns: lines.append(f"NOTRUN ch{ch:02d} {sub}: {why}")
    for ch in chs: lines.append(f"ch{ch:02d} {'pass' if chap_fail[ch] == 0 else 'fail'} items={chap_fail[ch]}")
    new = 0
    if opt("--baseline"):
        base = {l.rstrip("\n") for l in open(opt("--baseline")) if l.startswith("ITEM ")}
        new = len([l for l in lines if l.startswith("ITEM ") and l not in base])
    lines.append("TOTAL failing_items=%d chapters_passing=%d of %d newly_failing=%d" % (len(items), sum(1 for c in chs if chap_fail[c] == 0), len(chs), new))
    out = "\n".join(lines); print(out)
    if opt("--out"): open(opt("--out"), "w").write(out + "\n")
    return 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
