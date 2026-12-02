#!/usr/bin/env python3
"""cme_gap_reading v1.2.0 (a NEW file over v1.1.0, which stays unchanged; 1.2.0 changes only the page test: it runs the course page check 1.3.0 of this folder, which uses the newest page test 9.45.0, change request CR22_NewestPageTest). Text of v1.1.0: cme_gap_reading v1.1.0 (a NEW file over v1.0.0, which stays unchanged) -- one reading of the failing items of the newest deck (and page) of chosen chapters
of a course repository, from the CME tools copied in this folder (PROVENANCE_v1_0_0.json) and the course's own deck standard. Reads only; with --out it writes that one log file and nothing else.

What 1.1.0 changes against 1.0.0 (the repairs of the review of story Cme, and one recorded conflict):
 (1) a deck check or the deck standard that crashes or prints no result line is listed as NOT RUN, never counted as a pass;
 (2) a rule the deck standard could not measure keeps its own name (M1 stays "chapter-code manifest M1"; any other rule is named as "RULE (not measured)");
 (3) no text of NOT RUN lines or page features is cut;
 (4) the CME clause "a balloon of a code slide starts with First" is NOT counted: the owner's ruling of 2026-12-01 against First, Next, Then stands
     (change request CR22_NoFirstBalloon, register 1.326.0). Such a slide is listed as `CONFLICT`; a slide that also fails another condition, or has no goal line, is still an item;
 (5) a longer usage text; the page item line is `ITEM chNN page FEATURE`.

  cme_gap_reading.py REPO CH [CH ...] [--page] [--page-log LOG] [--baseline LOG] [--out LOG]

  REPO          the course repository (the folder that holds 03-materials and 08-tooling)
  CH            chapter numbers, for example 10 11
  --page        also run the course's page test (headless browser, minutes per chapter) and count its failing features
  --page-log L  take the page results from an earlier log L instead of running the page test
  --baseline L  newly_failing = items of this reading that the earlier log L does not list (a deck item counts as listed when the baseline names the same slide or rule, whatever its conditions then were; a page feature when one text begins with the other)
  --out LOG     also write the output to the file LOG

Terms. CME = Course Management Ecosystem, the repository that holds the common course checks. M1 = the deck standard's rule that a chapter-code manifest names the deck
and equals its code boxes. D2 = the deck standard's rule on the words in a text box. deck-frame = a CME check that every slide is built in the deck frame (title, number, balloons).
code-lines = a CME check on the code lines of the slides. A manifest is the chapter-code JSON file in 03-materials/chNN/page.
An item is one failing deck slide (a slide that fails several conditions counts once), one deck condition not tied to a slide, or one failing page feature.
Output: `ITEM chNN deck REF CONDITIONS`, `ITEM chNN page FEATURE`, `CONFLICT ...` (recorded conflicts, not items), `NOTRUN ...` (not measured, never a pass), `chNN pass|fail items=N`,
and the last line `TOTAL failing_items=N chapters_passing=M of K newly_failing=X conflicts=C notrun=R`. A chapter passes with no items; NOT RUN checks are listed, not decided.
"""
import glob, json, os, re, subprocess, sys, tempfile
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lineage22-cme")   # the CME tool copies and their provenance stay in the folder of story Cme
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
    conflicts = {}
    for cond, v in material(d, pg, tmp).items():
        for f in v.get("first_failures", []):
            if cond == "code-slide-goal" and str(f[1]).strip() == "no meaning balloon": conflicts[f"slide {f[0]}"] = "code-slide-goal, First clause (CR22_NoFirstBalloon)"; continue
            add(f"slide {f[0]}" if f[0] else f"chapter ({str(f[1])})", cond)
    cc = os.path.join(HERE, "cme_chapter_check_v1_4_0.py")
    for sub in ("deck-frame", "code-lines", "charts-native", "deck-layout"):
        rc, o = run([sys.executable, "-I", cc, sub, d]); line = [l for l in o.splitlines() if "alone:" in l]
        if not line: notrun.append((sub, "the check printed no result line (exit code %d): %s" % (rc, o.strip()[-200:].replace("\n", " "))))
        elif "alone: FAIL" in line[0]:
            ms = re.findall(r"slide (\d+)", line[0]); [add(f"slide {m}", sub) for m in ms] or add("chapter", sub)
        elif "alone: NOT RUN" in line[0]: notrun.append((sub, line[0].split("NOT RUN")[1].strip()))
        elif "alone: PASS" not in line[0]: notrun.append((sub, "unreadable result line: " + line[0].strip()))
    rc, o = run([sys.executable, os.path.join(repo, "08-tooling/sen0414_deck_standard_check_v1_3_0.py"), f"{ch:02d}"], cwd=repo)
    seen = 0
    for l in o.splitlines():
        m = re.match(r"(D\d+|M\d+) (PASS|FAIL|NOT_MEASURED)\b", l)
        if not m: continue
        seen += 1
        if m.group(2) == "PASS": continue
        slides = sorted({int(x) for x in re.findall(r"\((\d+), \d+\)", l)})
        if m.group(2) == "NOT_MEASURED": add("chapter-code manifest" if m.group(1) == "M1" else "chapter", m.group(1) + ("" if m.group(1) == "M1" else " (not measured)"))
        elif slides: [add(f"slide {s}", m.group(1)) for s in slides]
        else: add("chapter", m.group(1))
    if seen < 13: notrun.append(("deck standard", "only %d of its 13 rule lines (D1 to D12, M1) were printed (exit code %d)" % (seen, rc)))
    return d, items, notrun, conflicts


def page_items(ch, repo):
    rc, o = run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sen0414_lineage_chapter_check_v1_3_0.py"), f"Page/Ch{ch:02d}"], cwd=repo, timeout=1500)
    m = re.search(r"temporary folder (\S+)", o); log = os.path.join(m.group(1), "test_output.log") if m else None
    feats = []
    if log and os.path.exists(log):
        for l in open(log, errors="replace"):
            if l.lstrip().startswith("[FAIL]"): feats.append(re.sub(r"\s+", " ", l.strip()[6:]).strip())
            m = re.match(r"widgets: (\d+) tested, (\d+) passed; failing: (.*)", l)
            if m and m.group(1) != m.group(2):
                names = re.findall(r"\('(w-[^']+)'", m.group(3)); k = int(m.group(1)) - int(m.group(2))
                feats += ["widget %s does not pass" % x for x in names] + ["%d more widgets do not pass" % (k - len(names))] * (k > len(names))
    txt = open(log, errors="replace").read() if log and os.path.exists(log) else ""
    if not re.search(r"^widgets: \d+ tested", txt, re.M): feats.append("the page test did not run to its end (no widgets line in its log): " + (txt.strip().splitlines() or ["no log"])[-1][:150])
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
    notruns, conflicts_all = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for ch in chs:
            d, di, nr, cf = deck_items(ch, repo, tmp); notruns += [(ch, *x) for x in nr]; conflicts_all += [(ch, k, v) for k, v in cf.items() if k not in di]
            its = {(f"ch{ch:02d}", "deck", ref, "+".join(sorted(cs))) for ref, cs in di.items()}
            if "--page" in a: pf = page_items(ch, repo)
            else: pf = prior_page.get(ch, [])
            its |= {(f"ch{ch:02d}", "page", "feature", f) for f in pf}
            items |= its; chap_fail[ch] = len([i for i in its])
            lines.append(f"# ch{ch:02d} newest deck {os.path.basename(d)}")
    for i in sorted(items): lines.append("ITEM %s deck %s %s" % (i[0], i[2], i[3]) if i[1] == "deck" else "ITEM %s page %s" % (i[0], i[3]))
    for ch, ref, why in sorted(conflicts_all): lines.append(f"CONFLICT ch{ch:02d} deck {ref} {why}")
    for ch, sub, why in notruns: lines.append(f"NOTRUN ch{ch:02d} {sub}: {why}")
    for ch in chs: lines.append(f"ch{ch:02d} {'pass' if chap_fail[ch] == 0 else 'fail'} items={chap_fail[ch]}")
    new = 0
    if opt("--baseline"):
        base = [l.rstrip("\n") for l in open(opt("--baseline")) if l.startswith("ITEM ")]
        new = len([l for l in lines if l.startswith("ITEM ") and not any((l.startswith(b) or b.startswith(l)) if " page " in l else b.startswith(l.rsplit(" ", 1)[0] + " ") for b in base)])
    lines.append("TOTAL failing_items=%d chapters_passing=%d of %d newly_failing=%d conflicts=%d notrun=%d" % (len(items), sum(1 for c in chs if chap_fail[c] == 0), len(chs), new, len(conflicts_all), len(notruns)))
    out = "\n".join(lines); print(out)
    if opt("--out"): open(opt("--out"), "w").write(out + "\n")
    return 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
