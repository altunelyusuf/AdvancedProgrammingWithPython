#!/usr/bin/env python3
"""CME chapter check v1.4.0: runs, read-only, the generic conditions of the chapter checklist that CME's data says this tool runs, and
reports every other condition of the checklist as CME classified it. Box 24 of the CME lineage, story ST_ChapterCheckSynthesis.

The checklist offered to CME (the chapter pipeline checklist, v0.4.0, 39 conditions) is held in the newest cme_abox as data: each
condition is generic or belongs to one course, and a generic one names the check and the tool that run it, or says what is missing.
This tool reads that data; what it runs is decided there, not here. Three ideas are taken from the offered checker, not its code:
  * read-only: every file a check opens, and the repository's head and working-tree state, are taken before and after; a change refuses;
  * a check that could not run is reported NOT RUN with the reason, never PASS, and the whole run is then INCOMPLETE, never PASS;
  * a check reads only the inputs it was given for this chapter, never a neighbour's.

v1.1.0 (box 25, story ST_DeckFileChecks) adds three checks, so that conditions 4.3, 5.2 and 5.5 of the checklist are run:
  code-lines DECK.pptx          every code frame (Courier New) keeps each line on one line of its frame, measured with the font, and every
                                code slide shows its run's result: a shape labelled result, printed or output, beside a table, chart,
                                picture, group or a diagram of shapes (two lines or connectors, as the material check counts one)
  deck-layout DECK.pptx         no text frame needs more height than it has (or, for a frame that grows to fit its text, more than is left
                                above the slide's bottom), and no shape lies off the slide. Text is measured with the installed font or a
                                metric-compatible one (Calibri-Carlito, Cambria-Caladea, Arial-Liberation Sans, Times New Roman-Liberation
                                Serif, Courier New-Liberation Mono); a run stating no font or size takes the theme's body font and the
                                presentation's default size (text boxes; a placeholder's are not read and it is counted as not
                                measured); a frame in any other font is counted as not measured, and a deck with one is NOT RUN unless a measured frame already fails
  review-record RECORDS.ttl DECK the course's records hold a three-role review of this deck (cme:DeckReview naming the deck's file), and
                                the review passes CME's shapes: three readings, by an academician, a faculty reviewer and an
                                undergraduate reader, each with a finding, and a date
v1.2.0 (box 27, story ST_PageRunChecks) adds two checks, so that conditions 4.1 and 5.4 are run:
  slide-code-runs PAGE.html [DECK.pptx]  the page's slide code (its chapter-code examples, held as data in the page) is run in a headless
                                browser with the page's own Python runtime (the Pyodide the page names), its wheels and its boot line;
                                each example's printed result must equal the result the page expects or, where the page records none,
                                every distinctive value it prints (a number of two digits or more, a hexadecimal run of six or more, a
                                quoted text) must appear on the slide the example belongs to, in its text, tables or chart values. An example that raises fails. An example
                                with neither an expected result nor a distinctive value is not compared, and the check is then NOT RUN
                                unless another example fails. NOT RUN when the runtime cannot be fetched or no browser is installed.
  charts-native DECK.pptx       every native chart shows its data labels, but a curve (a series of more than 30 points) is drawn,
                                not read value by value, and needs none; every picture carries a description, and no picture's name
                                or description names a chart, graph, plot or histogram; an undescribed picture cannot be judged and
                                makes the check NOT RUN unless another fault is found
Checks (each also callable alone, for the rule fixtures: CHECK ARGS):
  fresh-prose PROSE BOOK        the share of the prose's runs of 8 words (lower-cased, punctuation removed) that occur in the book text
                                stays below 5 percent; the run length and the limit are the offered checklist's, printed with the result
  deck-frame DECK.pptx          numbered slides from the second (a number placeholder, or a text 'N' or 'N / M'); one slide master; no paragraph over 40 words; slide 2 an agenda giving
                                slide ranges; a resources slide (the last with three links
                                or more, else one titled resources) with a link, and a slide titled summary before it
  register-paths REPO [REG]     every path the materials register lists (a literal with a folder and an extension) exists in REPO; REG
                                defaults to the newest 03-materials/*materials*_v*.ttl of REPO
  repo-clean REPO               the working tree is clean at the head commit
  repo-manifest REPO            the repository's newest MANIFEST*.txt verifies with OEE's manifest verifier (newest verify_manifest of
                                OE_GOVERNANCE_DIR/repo-tooling), the publisher's record excepted (OEE's publisher writes it after
                                the manifest); NOT RUN without the verifier
  repo-pushed REPO              the head equals the remote's main branch, read with git ls-remote; NOT RUN when the remote cannot be read
  course-records FILE.ttl ...   every shape of CME judges the course's records (stories, diagrams) with their own subjects as the focus
                                nodes; NOT RUN when the files hold no record of a CME class
Usage: python3 -I -B cme_chapter_check_v1_4_0.py REPO [--deck D.pptx] [--page P.html] [--prose P --book B] [--register R.ttl] [--records F.ttl ...] [--json OUT]
       python3 -I -B cme_chapter_check_v1_4_0.py CHECK ARGS...
Exit: 0 every condition run passed; 1 a condition failed or an input changed; 2 nothing failed but a condition was not run (INCOMPLETE)."""
import sys, os, re, glob, json, hashlib, subprocess, collections

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN_LEN, LIMIT, PARA_WORDS = 8, 0.05, 40
TOOL = "03-tooling/cme_chapter_check"


def newest(pattern, root=PKG):
    c = [p for p in glob.glob(os.path.join(root, pattern)) if re.search(r"_v\d+_\d+_\d+\.\w+$", p)]
    return sorted(c, key=lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.\w+$", p)[-1]])[-1] if c else None


def git(repo, *a):
    r = subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout.rstrip("\n")


# ---- the checks: each returns (verdict, evidence), verdict PASS, FAIL or NOT RUN ----
def words(t):
    return re.sub(r"[^\w\s]", " ", t.lower()).split()


def fresh_prose(prose, book):
    if not os.path.isfile(prose): return "NOT RUN", "the chapter prose is not given"
    if not os.path.isfile(book) or not open(book, encoding="utf-8", errors="replace").read().strip(): return "NOT RUN", "the book text is not available"
    pw, bw = words(open(prose, encoding="utf-8", errors="replace").read()), words(open(book, encoding="utf-8", errors="replace").read())
    if len(pw) < RUN_LEN: return "NOT RUN", "the prose holds fewer than %d words" % RUN_LEN
    runs = [tuple(pw[i:i + RUN_LEN]) for i in range(len(pw) - RUN_LEN + 1)]
    bset = {tuple(bw[i:i + RUN_LEN]) for i in range(len(bw) - RUN_LEN + 1)}
    share = sum(1 for r in runs if r in bset) / len(runs)
    return ("PASS" if share < LIMIT else "FAIL"), "%.1f %% of %d runs of %d words occur in the book text (limit %d %%; a lower bound, the book text given is a part of the book)" % (100 * share, len(runs), RUN_LEN, 100 * LIMIT)


def deck_frame(deck):
    try:
        from pptx import Presentation
        from pptx.enum.shapes import PP_PLACEHOLDER
    except ImportError:
        return "NOT RUN", "python-pptx is not installed"
    if not os.path.isfile(deck): return "NOT RUN", "the deck is not given"
    p = Presentation(deck); slides = list(p.slides); bad = []
    if len(slides) < 4: return "FAIL", "the deck has %d slides: a title, an agenda, a summary and resources need at least four" % len(slides)
    def title(s):
        t = s.shapes.title
        if t is not None and t.has_text_frame and t.text_frame.text.strip(): return t.text_frame.text.strip()
        named = [sh for sh in s.shapes if sh.has_text_frame and sh.name.lower().startswith("title") and sh.text_frame.text.strip()]
        first = [sh for sh in s.shapes if sh.has_text_frame and len(sh.text_frame.text.split()) >= 2]
        return (named or first)[0].text_frame.text.strip() if (named or first) else ""
    def links(s):
        return sum(1 for sh in flat(s.shapes) if sh.has_text_frame for para in sh.text_frame.paragraphs for run in para.runs if run.hyperlink.address)
    def flat(shapes):
        for sh in shapes:
            if sh.shape_type == 6: yield from flat(sh.shapes)      # a group
            else: yield sh
    def text(s):
        out = []
        for sh in flat(s.shapes):
            if sh.has_text_frame: out.append(sh.text_frame.text)
            if getattr(sh, "has_table", False) and sh.has_table: out += [c.text for r in sh.table.rows for c in r.cells]
        return "\n".join(out)
    for i, s in enumerate(slides[1:], 2):
        num = any(sh.is_placeholder and sh.placeholder_format.type == PP_PLACEHOLDER.SLIDE_NUMBER for sh in s.shapes) or \
              any(sh.has_text_frame and re.fullmatch(r"\s*%d(\s*/\s*\d+)?\s*" % i, sh.text_frame.text) for sh in s.shapes)
        if not num: bad.append("slide %d carries no number" % i)
        for sh in s.shapes:
            if sh.has_text_frame:
                for para in sh.text_frame.paragraphs:
                    n = len("".join(r.text for r in para.runs).split())
                    if n > PARA_WORDS: bad.append("slide %d has a paragraph of %d words (limit %d)" % (i, n, PARA_WORDS))
    masters = {s.slide_layout.slide_master.part.partname for s in slides}
    if len(masters) != 1: bad.append("the deck uses %d slide masters, not one theme" % len(masters))
    a = slides[1]
    if not re.search(r"\b\d+\s*[-–]\s*\d+\b", text(a)):
        bad.append("slide 2 is not an agenda: it gives no slide range")
    res = [i for i, x in enumerate(slides) if links(x) >= 3] or [i for i, x in enumerate(slides) if re.search(r"resource|further reading", title(x), re.I)]
    if not res: bad.append("no resources slide (none carries three links or more, none is titled resources)")
    else:
        r = slides[res[-1]]
        if not (links(r) or re.search(r"https?://", text(r))): bad.append("the resources slide holds no link")
        if not any(re.search(r"summary", title(x), re.I) for x in slides[1:res[-1]]): bad.append("no summary slide comes before the resources")
    return ("FAIL", "; ".join(bad[:8])) if bad else ("PASS", "%d slides: numbered, one master, paragraphs within %d words, agenda, summary, resources with a link" % (len(slides), PARA_WORDS))


PATH = re.compile(r"^[\w.-]+(/[\w.-]+)+\.\w{2,5}$")
def register_paths(repo, reg=None):
    import rdflib
    reg = reg or newest("03-materials/*materials*_v*.ttl", repo)
    if not reg or not os.path.isfile(reg): return "NOT RUN", "no materials register is given or found in 03-materials"
    try: g = rdflib.Graph().parse(reg, format="turtle")
    except Exception as e: return "FAIL", "the register does not parse (%s)" % type(e).__name__
    paths = sorted({str(o) for o in g.objects() if isinstance(o, rdflib.Literal) and PATH.match(str(o))})
    if not paths: return "NOT RUN", "the register lists no path"
    missing = [x for x in paths if not os.path.exists(os.path.join(repo, x))]
    return ("FAIL", "%d of %d listed paths do not exist: %s" % (len(missing), len(paths), ", ".join(missing[:5]))) if missing else ("PASS", "all %d listed paths exist (%s)" % (len(paths), os.path.basename(reg)))


def repo_clean(repo):
    rc, out = git(repo, "status", "--porcelain")
    if rc: return "NOT RUN", "not a git working tree"
    out = out.strip("\n")
    return ("FAIL", "%d changed or untracked path(s): %s" % (len(out.splitlines()), ", ".join(l[3:] for l in out.splitlines()[:5]))) if out else ("PASS", "clean at %s" % git(repo, "rev-parse", "--short", "HEAD")[1])


def repo_manifest(repo):
    gov = os.environ.get("OE_GOVERNANCE_DIR")
    ver = newest("repo-tooling/verify_manifest_v*.py", gov) if gov else None
    if not ver: return "NOT RUN", "OEE's manifest verifier is not available (set OE_GOVERNANCE_DIR to an Ontologies checkout)"
    man = [m for m in glob.glob(os.path.join(repo, "MANIFEST*.txt"))]
    if not man: return "FAIL", "the repository holds no manifest at its root"
    m = sorted(man)[-1]
    r = subprocess.run([sys.executable, "-I", "-B", ver, m, "--root", repo, "--exclude", ".git/*", "--exclude", "PUBLISH_RECORD.ttl"], capture_output=True, text=True, timeout=900)
    if "Traceback" in r.stdout + r.stderr: return "NOT RUN", "the verifier crashed"
    last = (r.stdout.strip().splitlines() or [""])[-1][:160]
    return ("PASS" if r.returncode == 0 else "FAIL"), "%s: %s" % (os.path.basename(m), last)


def repo_pushed(repo):
    rc, head = git(repo, "rev-parse", "HEAD")
    if rc: return "NOT RUN", "not a git working tree"
    try: rc, out = git(repo, "ls-remote", "origin", "refs/heads/main")
    except subprocess.TimeoutExpired: return "NOT RUN", "the remote did not answer"
    if rc or not out: return "NOT RUN", "the remote's main branch could not be read"
    remote = out.split()[0]
    return ("PASS", "head %s is the remote's main" % head[:9]) if remote == head else ("FAIL", "head %s, remote main %s" % (head[:9], remote[:9]))


def course_records(files):
    import rdflib, pyshacl
    C = rdflib.Namespace("http://example.org/cme#"); SH = rdflib.Namespace("http://www.w3.org/ns/shacl#")
    tbox, abox, shapes = (rdflib.Graph().parse(newest(p), format="turtle") for p in ("01-ontologies/cme_tbox_v*.ttl", "01-ontologies/cme_abox_v*.ttl", "02-shacl-safeguards/cme_shacl_v*.ttl"))
    d = rdflib.Graph()
    for f in files:
        if not os.path.isfile(f): return "NOT RUN", "%s is not given" % f
        try: d.parse(f, format="turtle")
        except Exception as e: return "FAIL", "%s does not parse (%s)" % (os.path.basename(f), type(e).__name__)
    classes = {s for s in tbox.subjects(rdflib.RDF.type, rdflib.OWL.Class) if str(s).startswith(str(C))}
    focus = sorted({s for s, o in d.subject_objects(rdflib.RDF.type) if o in classes}, key=str)
    if not focus: return "NOT RUN", "the files hold no record of a CME class"
    _, rg, _ = pyshacl.validate(d + abox, shacl_graph=shapes, ont_graph=tbox, advanced=True, focus_nodes=focus)
    own = lambda s: next(iter(shapes.subjects(SH.property, s)), None) or next(iter(shapes.subjects(SH.sparql, s)), None) or s
    hits = sorted({(str(rg.value(r, SH.focusNode)).split("#")[-1], str(own(rg.value(r, SH.sourceShape))).split("#")[-1]) for r in rg.subjects(rdflib.RDF.type, SH.ValidationResult)
                   if rg.value(r, SH.focusNode) in set(focus) and rg.value(r, SH.resultSeverity) == SH.Violation})
    return ("FAIL", "%d refusal(s): %s" % (len(hits), "; ".join("%s by %s" % h for h in hits[:6]))) if hits else ("PASS", "%d record(s) judged by every shape of CME, none refused" % len(focus))


# ---- v1.1.0: what a deck file shows ----
METRIC = {"calibri": "Carlito", "cambria": "Caladea", "arial": "Liberation Sans", "helvetica": "Liberation Sans", "times new roman": "Liberation Serif",
          "courier new": "Liberation Mono", "courier": "Liberation Mono"}
_FONTS = {}
def font_file(name):
    """The file of an installed font with the same metrics as NAME, or None."""
    if not name: return None
    key = name.lower()
    if key in _FONTS: return _FONTS[key]
    want = METRIC.get(key, name)
    r = subprocess.run(["fc-match", "-f", "%{family[0]}|%{file}", want], capture_output=True, text=True)
    fam, _, path = r.stdout.partition("|")
    _FONTS[key] = path if r.returncode == 0 and fam.strip().lower() == want.lower() and os.path.isfile(path) else None
    return _FONTS[key]


def measure(text, name, pt):
    from PIL import ImageFont
    f = font_file(name)
    if not f: return None
    return ImageFont.truetype(f, 100).getlength(text) * pt / 100.0


def deck_defaults(p):
    """The theme's body font and the presentation's default text size, which a text box (not a placeholder) takes when a run states none."""
    import zipfile
    name = size = None
    try:
        theme = p.slide_master.part.part_related_by("http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme").blob.decode("utf-8", "replace")
        m = re.search(r'<a:minorFont>\s*<a:latin typeface="([^"]+)"', theme); name = m.group(1) if m else None
    except Exception: pass
    m = re.search(r'<p:defaultTextStyle>.*?<a:lvl1pPr[^>]*>.*?sz="(\d+)"', p.part.blob.decode("utf-8", "replace"), re.S)
    size = int(m.group(1)) / 100.0 if m else None
    return name, size


def line_ratio(name):
    """Single line spacing of a font as a share of its size: its ascent and descent, as PowerPoint sets a line."""
    from PIL import ImageFont
    a, d = ImageFont.truetype(font_file(name), 100).getmetrics()
    return (a + d) / 100.0


def frame_fonts(tf, defaults=(None, None)):
    """(font name, size in points) of each paragraph: from its first run, else the deck's defaults (text boxes only), else None."""
    out = []
    for para in tf.paragraphs:
        runs = [r for r in para.runs if r.text]
        r = runs[0] if runs else None
        name = (r.font.name if r is not None else None) or defaults[0]
        size = (r.font.size.pt if r is not None and r.font.size else None) or defaults[1]
        out.append((name, size))
    return out


def lines_needed(para_text, name, pt, width):
    """Lines a paragraph takes when wrapped at WIDTH points, or None when its font cannot be measured."""
    if not para_text: return 1
    n, cur = 1, ""
    for w in para_text.split(" "):
        trial = (cur + " " + w) if cur else w
        L = measure(trial, name, pt)
        if L is None: return None
        if L > width and cur: n, cur = n + 1, w
        else: cur = trial
    return n


EMU = 12700.0
def code_lines(deck):
    try:
        from pptx import Presentation
        from pptx.enum.shapes import MSO_SHAPE_TYPE as T
    except ImportError:
        return "NOT RUN", "python-pptx is not installed"
    if not os.path.isfile(deck): return "NOT RUN", "the deck is not given"
    if not font_file("Courier New"): return "NOT RUN", "no font with Courier New's metrics is installed"
    p = Presentation(deck); bad, frames, slides_with_code = [], 0, 0
    for i, s in enumerate(p.slides, 1):
        code = [sh for sh in s.shapes if sh.has_text_frame and sh.name != "chip" and any(r.font.name == "Courier New" for para in sh.text_frame.paragraphs for r in para.runs) and len(sh.text_frame.text.strip()) > 3]
        if not code: continue
        slides_with_code += 1
        for sh in code:
            frames += 1; tf = sh.text_frame
            width = (sh.width - (tf.margin_left or 0) - (tf.margin_right or 0)) / EMU
            for para in tf.paragraphs:
                t = "".join(r.text for r in para.runs); size = next((r.font.size.pt for r in para.runs if r.font.size), None)
                if not t.strip() or size is None: continue
                L = measure(t, "Courier New", size)
                if tf.word_wrap is not False and L > width + 0.5:
                    bad.append("slide %d: a code line of %.0f pt in a frame %.0f pt wide wraps (%s)" % (i, L, width, t.strip()[:40]))
        label = any(re.search(r"result|printed|output", (sh.name + " " + (sh.text_frame.text if sh.has_text_frame else "")), re.I) for sh in s.shapes if sh not in code)
        shown = any(sh.shape_type in (T.TABLE, T.CHART, T.PICTURE, T.GROUP) or getattr(sh, "has_chart", False) or getattr(sh, "has_table", False) for sh in s.shapes) \
            or sum(1 for sh in s.shapes if sh.shape_type == T.LINE or "Connector" in sh.name) >= 2      # a diagram made of shapes, as the material check counts one
        if not (label and shown): bad.append("slide %d: a code slide that shows no result of its run (%s)" % (i, "no result label" if not label else "no table, chart, picture, group or diagram"))
    if not frames: return "NOT RUN", "the deck holds no code frame"
    return ("FAIL", "%d fault(s): %s" % (len(bad), "; ".join(bad[:6]))) if bad else ("PASS", "%d code frames on %d slides: no line wraps, every code slide shows its result" % (frames, slides_with_code))


def deck_layout(deck):
    try:
        from pptx import Presentation
        from pptx.enum.text import MSO_AUTO_SIZE
    except ImportError:
        return "NOT RUN", "python-pptx is not installed"
    if not os.path.isfile(deck): return "NOT RUN", "the deck is not given"
    p = Presentation(deck); W, H = p.slide_width, p.slide_height; bad, unmeasured, measured = [], {}, 0
    dflt = deck_defaults(p)
    for i, s in enumerate(p.slides, 1):
        for sh in s.shapes:
            if sh.left is None or sh.width is None: continue
            if sh.left < -EMU or sh.top < -EMU or sh.left + sh.width > W + EMU or sh.top + sh.height > H + EMU:
                bad.append("slide %d: %s lies off the slide" % (i, sh.name))
            if not sh.has_text_frame or not sh.text_frame.text.strip(): continue
            tf = sh.text_frame
            if tf.auto_size == MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE: measured += 1; continue
            width = (sh.width - (tf.margin_left or 0) - (tf.margin_right or 0)) / EMU
            need, ok, last = 0.0, True, None
            for para, (name, pt) in zip(tf.paragraphs, frame_fonts(tf, (None, None) if sh.is_placeholder else dflt)):
                t = "".join(r.text for r in para.runs)
                if not t:      # an empty line takes the height of the line before it (or after it, at the top)
                    prev = last or next(((nm, z) for nm, z in frame_fonts(tf, (None, None) if sh.is_placeholder else dflt) if z and font_file(nm)), None)
                    if prev: need += prev[1] * line_ratio(prev[0])
                    continue
                if pt is None or not font_file(name): ok = False; unmeasured[name or "(no font stated)"] = unmeasured.get(name or "(no font stated)", 0) + 1; break
                n = lines_needed(t, name, pt, width) if tf.word_wrap is not False else 1
                sp = para.line_spacing if isinstance(para.line_spacing, float) else 1.0
                need += n * pt * line_ratio(name) * sp + (para.space_before.pt if para.space_before else 0) + (para.space_after.pt if para.space_after else 0)
                last = (name, pt)
            if not ok: continue
            measured += 1
            # the text overflows when it needs more than the whole shape: running into the insets crowds the text but stays inside the shape
            room = ((H - sh.top) if tf.auto_size == MSO_AUTO_SIZE.SHAPE_TO_FIT_TEXT else sh.height) / EMU
            if need > room + 2:
                bad.append("slide %d: %s needs %.0f pt of height and has %.0f" % (i, sh.name, need, room))
    if bad: return "FAIL", "%d fault(s): %s" % (len(bad), "; ".join(bad[:6]))
    if unmeasured: return "NOT RUN", "%d frames measured and fitting; %d not measured (fonts with no installed or metric-compatible font: %s)" % (measured, sum(unmeasured.values()), ", ".join("%s %d" % kv for kv in sorted(unmeasured.items())))
    return "PASS", "%d text frames measured, none overflows; no shape off the slide" % measured


def review_record(records, deck):
    import rdflib
    C = rdflib.Namespace("http://example.org/cme#")
    if not os.path.isfile(records): return "NOT RUN", "the course's records are not given"
    d = rdflib.Graph()
    try: d.parse(records, format="turtle")
    except Exception as e: return "FAIL", "the records do not parse (%s)" % type(e).__name__
    name = os.path.basename(deck)
    revs = [r for r in d.subjects(rdflib.RDF.type, C.DeckReview) if str(d.value(r, C.reviewedDeckFile) or "") == name]
    if not revs: return "FAIL", "no three-role review of %s in the records" % name
    v, e = course_records([records])
    if v != "PASS": return v, "the review record of %s: %s" % (name, e)
    return "PASS", "%s has a three-role review that passes CME's shapes" % name


# ---- v1.2.0: the page's slide code run, and charts ----
BROWSER = "/usr/bin/google-chrome"
RUNNER = """async ([base, wheels, boot, ex]) => {
    const py = await loadPyodide({indexURL: base});
    for (const w of wheels) { const bytes = new Uint8Array(w.hex.match(/../g).map(h => parseInt(h, 16)));
        py.FS.writeFile('/tmp/' + w.name, bytes); py.runPython("import sys; sys.path.insert(0, '/tmp/" + w.name + "')"); }
    let out = '';
    py.setStdout({batched: s => { out += s + '\\n'; }}); py.setStderr({batched: s => { out += s + '\\n'; }});
    if (boot) py.runPython(boot);
    const r = [];
    for (const e of ex) { out = ''; let err = null;
        try { py.runPython(e.code); } catch (x) { err = String(x).split('\\n').filter(l => l.trim()).slice(-1)[0]; }
        r.push({out: out, err: err}); }
    return {version: py.version, results: r}; }"""
DISTINCT = re.compile(r"(?<![\w.])(?:\d{2,}(?:\.\d+)?|[0-9a-f]{6,})(?![\w.])")


def page_data(page):
    raw = open(page, encoding="utf-8").read()
    m = re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>', raw, re.S)
    try: d = json.loads(m.group(1)) if m else None
    except ValueError: d = None
    base = re.search(r"https://cdn\.jsdelivr\.net/pyodide/v[\d.]+/full/", raw)
    return d, (base.group(0) if base else None)


MONO = ("courier", "consolas", "menlo", "monaco", "mono", "source code")


def slide_parts(deck):
    """1.4.0 (box 37, defect DF_SlideResultRegion): each slide's text as parts of a kind: 'code' (a frame set in a monospace font),
    'number' (the slide-number placeholder, or a frame whose whole text is the slide's own number as 'N / M', 'N of M', 'N | M', or after a label 'Slide', 'Page', 'Pg' or 'p.'), 'frame'
    (other text), 'cell' (a table cell), 'chart' (a chart's categories and values). The notes are never read."""
    from pptx import Presentation
    from pptx.enum.shapes import PP_PLACEHOLDER
    out = {}
    def walk(shapes):
        for sh in shapes:
            if sh.shape_type == 6: yield from walk(sh.shapes)
            else: yield sh
    for i, s in enumerate(Presentation(deck).slides, 1):
        parts = []
        own = re.compile(r"^\s*(?:(?:slide|page|pg|p\.)\s*[#:.]?\s*)?0*%d\s*(?:/|of|\|)\s*\d+\s*$|^\s*(?:slide|page|pg|p\.)\s*[#:.]?\s*0*%d\s*$" % (i, i), re.I)
        for sh in walk(s.shapes):
            if sh.has_text_frame:
                text = sh.text_frame.text
                fonts = [(r.font.name or "").lower() for para in sh.text_frame.paragraphs for r in para.runs]
                named = [f for f in fonts if f]
                is_num = (sh.is_placeholder and sh.placeholder_format.type == PP_PLACEHOLDER.SLIDE_NUMBER) or bool(own.match(text))
                is_code = bool(named) and all(any(m in f for m in MONO) for f in named)
                parts.append(("number" if is_num else ("code" if is_code else "frame"), text))
            if getattr(sh, "has_table", False) and sh.has_table:
                parts += [("cell", c.text) for r in sh.table.rows for c in r.cells]
                cols = len(sh.table.columns)          # the same cells read column by column, for the order of verdicts only
                parts.append(("columns", "\x1f".join(sh.table.cell(r, c).text for c in range(cols) for r in range(len(sh.table.rows)))))
            if getattr(sh, "has_chart", False) and sh.has_chart:
                for pl in sh.chart.plots:
                    parts += [("chart", str(c)) for c in pl.categories]
                    for sr in pl.series: parts += [("chart", "%d" % v if float(v).is_integer() else repr(float(v))) for v in sr.values if v is not None]
        out[str(i)] = parts
    return out


def slide_texts(deck):
    return {k: "\n".join(t for kind, t in v if kind not in ("number", "columns")) for k, v in slide_parts(deck).items()}


NUM = re.compile(r"(?<![\w.%])[-−]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?!\d)|(?<![\w.%])[-−]?\d+(?:\.\d+)?(?!\d)")   # '%20' in a quoted URL is not the number 20
HEX = re.compile(r"(?<![\w.])(?:0[xX])?([0-9a-fA-F]{6,})(?!\w)")
TRUEW = re.compile(r"^\W*(?:true|yes|accepted|valid|holds|pass|passes|passed|ok|equal|✓|✔)\W*$", re.I)
FALSEW = re.compile(r"^\W*(?:false|no|rejected|invalid|fails|fail|failed|differs?|✗|✘)\W*$", re.I)
NONEW = re.compile(r"^\W*(?:none|null)\W*$", re.I)


def nums(text):
    return [m.group(0).replace(",", "").replace("−", "-") for m in NUM.finditer(text)]


def hexes(text):
    return [m.group(1).lower() for m in HEX.finditer(text) if re.search(r"[a-fA-F]", m.group(1)) or len(m.group(1)) >= 16]


def words_in_order(parts):
    """The verdict words a slide shows as results, in reading order: any verdict word in short parts (at most four words); in longer
    prose only True, False and None as Python writes them, so a 'no' in a sentence is not read as a verdict."""
    out = []
    for kind, t in parts:
        for piece in re.split(r"[\n|]", t):
            piece = piece.strip()
            if not piece: continue
            piece = re.sub(r"(?i)\b(?:not|never|isn't|is\s+not|aren't|wasn't)\s+`?(?:true|false|none)\b`?", " ", piece)   # a negated verdict word is none
            piece = re.sub(r"(?i)\bnone\s+(?:of|are|is)\b", " ", piece)
            if not piece.strip(): continue
            if len(piece.split()) > 4:                       # in prose only Python's own words, as written, are verdicts
                lit = re.findall(r"\b(True|False|None)\b", piece)
                if not (len(set(lit)) > 1 and re.search(r"\bor\b", piece)): out += lit
                continue
            found = []
            for w in re.split(r"[\s:;,]+", piece):
                if TRUEW.match(w): found.append("True")
                elif FALSEW.match(w): found.append("False")
                elif NONEW.match(w): found.append("None")
            if len(set(found)) > 1 and re.search(r"\bor\b", piece, re.I): continue   # 'True or False' asks; it shows no verdict
            out += found
    return out


def subsequence(want, have):
    it = iter(have)
    return all(any(x == y for y in it) for x in want)


NUMWORD = {"zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10", "eleven": "11", "twelve": "12"}
TRUNC = re.compile(r"([0-9a-fA-F]{6,})(?:\.\.\.|…)")


def code_frame(kind, text, code):
    """True when a part is the example's code frame. A part in a monospace font is the code frame when one of its lines (four
    characters or more) is a line of the example's code; a part in any other or an inherited font is the code frame when one of its lines of eight characters or more is a line of the
    example's code. Lines are compared without a trailing comment and with spaces closed up. Any other part (the run's values drawn in boxes, a typed
    field) is part of the result."""
    if code is None: return kind == "code"
    def norm(l):                                       # a line without its comment and with its spaces closed up
        import io, tokenize
        l = re.sub(r"^(?:>>>|\.\.\.)\s?|^\d+\s{1,}", "", l.strip())   # a prompt or a line number before the code
        try:
            toks = list(tokenize.generate_tokens(io.StringIO(l + "\n").readline))
            c = [t for t in toks if t.type == tokenize.COMMENT]
            if c: l = l[:c[0].start[1]]
        except (tokenize.TokenError, IndentationError, SyntaxError):
            l = re.sub(r"\s#.*$", "", l)
        return re.sub(r"\s+", "", l)
    src = {norm(l) for l in code.splitlines() if len(norm(l)) >= 4}
    lines = [norm(l) for l in text.splitlines() if len(norm(l)) >= 4]
    hits = sum(1 for l in lines if l in src)
    return hits >= 1 if kind == "code" else any(l in src and len(l) >= 8 for l in lines)

def shown_missing(out, parts, code=None):
    """1.4.0 (box 37, defect DF_SlideResultRegion): the printed results the slide does not show, read only in what the slide shows as
    its result -- never its code frame (a frame set in a monospace font that holds a line of the example's code), never its own number, never its notes. Numbers are read
    with thousands separators, a Unicode minus, units or a full stop after them ('42ms', '42.'), and as words up to twelve; a number
    the slide shows rounded to fewer decimals (3599.0 as 3599), or cut short with '...' (hexadecimal too), counts as shown; a
    number inside a quoted URL ('%20') is not a number. A number of two or more digits (or with
    decimals) must be shown as many times as one printed line repeats it; single digits are compared when the output prints no longer
    number, each once; hexadecimal strings in either case, with or without 0x. When the slide shows the run one character per cell or box
    (a row of consecutive parts of at most two characters), the printed characters count as shown when one row of one-character boxes holds the
    whole printed text, or each printed line is one such row; verdicts are still judged. True, False and None are verdicts: the slide must show at least
    as many verdict words of each kind (accepted, rejected, yes, no, valid, pass, fail, ok, a tick or a cross, none, null) in short
    parts, a part naming two kinds joined by 'or' being a question, and in the order the run prints them (a table read by rows or by columns). None when the output prints nothing to compare."""
    shown = [(k, t) for k, t in parts if k not in ("number", "columns") and not (k in ("code", "frame") and code_frame(k, t, code))]
    bycol = []                                         # the shown parts with each table read column by column
    for k, t in parts:
        if k in ("number", "cell") or (k in ("code", "frame") and code_frame(k, t, code)): continue
        bycol += [("cell", c) for c in t.split("\x1f")] if k == "columns" else [(k, t)]
    text = "\n".join(t for k, t in shown)
    words = re.sub(r"\b(%s)\b" % "|".join(NUMWORD), lambda m: NUMWORD[m.group(1).lower()], text, flags=re.I)
    onum = nums(out); ohex = hexes(out)
    verdicts = re.findall(r"\b(True|False|None)\b", out)
    if not onum and not ohex and not verdicts: return None
    missing = []
    snum = collections.Counter(nums(words)); shex = collections.Counter(hexes(text)); cut = [m.group(1) for m in TRUNC.finditer(text)]
    runs, row, ones = [], "", True                          # rows of consecutive short parts, and whether each holds one character
    for k, t in shown:
        if k in ("cell", "frame", "code") and not t.strip(): continue          # an empty or blank box keeps the row going
        if k in ("cell", "frame", "code") and len(t.strip()) == 1:
            row += t.strip()
        elif row: runs.append((row, ones)); row, ones = "", True
    if row: runs.append((row, ones))
    bare = re.sub(r"\b(True|False|None)\b", "", out)
    printed = re.sub(r"\s", "", bare); plines = [re.sub(r"\s", "", l) for l in bare.splitlines() if l.strip()]
    whole = rows = [r for r, one in runs]
    boxed = bool(printed) and (printed in whole or all(l in rows for l in plines))   # one character per box for the whole run, or one row per printed line
    if boxed: onum, ohex = [], []
    longs = [v for v in onum if len(v.lstrip("-").split(".")[0]) >= 2 or "." in v]
    need = collections.Counter()
    if longs:
        for line in out.splitlines():
            for v, n in collections.Counter(x for x in nums(line) if x in longs).items(): need[v] = max(need[v], n)
    else:
        need = collections.Counter(set(onum))
    for v, n in need.items():
        have = snum[v]
        if have < n and "." in v:
            d = len(v.split(".")[1])
            for sv, c in snum.items():
                if "." in sv and len(sv.split(".")[1]) < d and abs(float(sv) - round(float(v), len(sv.split(".")[1]))) < 1e-9: have += c
        if have < n and re.fullmatch(r"-?\d+\.0+", v): have += snum[v.split(".")[0]]          # 3599.0 shown as 3599
        if have < n: have += sum(1 for c in cut if v.lstrip("-").startswith(c))
        if have < n: missing.append(v if n == 1 else "%s x%d" % (v, n))
    for v, n in collections.Counter(ohex).items():
        if shex[v] + sum(1 for c in cut if v.startswith(c.lower())) < n: missing.append(v)
    seen = words_in_order(shown); got = collections.Counter(seen)
    short = [kind for kind, n in collections.Counter(verdicts).items() if got[kind] < n]
    for kind in short: missing.append("%s x%d as a verdict" % (kind, collections.Counter(verdicts)[kind]))
    if not short and verdicts:
        def in_order(seq):
            it = iter(seq); return all(v in it for v in verdicts)
        if not in_order(seen) and not in_order(words_in_order(bycol)): missing.append("the verdicts %s in this order" % " ".join(verdicts[:6]))
    return missing


def slide_code_runs(page, deck=None):
    if not os.path.isfile(page): return "NOT RUN", "the page is not given"
    d, base = page_data(page)
    ex = (d or {}).get("chaptercode", {}).get("examples") if isinstance((d or {}).get("chaptercode"), dict) else None
    if not ex: return "NOT RUN", "the page holds no slide-code examples as data"
    if not base: return "NOT RUN", "the page names no Pyodide runtime"
    if not os.path.isfile(BROWSER): return "NOT RUN", "no headless browser is installed"
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return "NOT RUN", "playwright is not installed"
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=BROWSER, args=["--no-sandbox"])
            pg = b.new_page(); pg.set_content('<html><body><script src="%spyodide.js"></script></body></html>' % base)
            pg.wait_for_function("typeof loadPyodide === 'function'", timeout=90000)
            res = pg.evaluate(RUNNER, [base, d.get("py_wheels") or [], d.get("py_boot") or "", [{"code": e.get("code", "")} for e in ex]])
            b.close()
    except Exception as e:
        return "NOT RUN", "the page's runtime could not be started (%s)" % str(e).splitlines()[0][:120]
    slides = slide_parts(deck) if deck and os.path.isfile(deck) else None
    bad, uncompared, same, page_only = [], [], 0, 0
    for e, r in zip(ex, res["results"]):
        tag = "example %s (slide %s)" % (e.get("order", "?"), e.get("slide", "?"))
        if r["err"]: bad.append("%s raises %s" % (tag, r["err"][:80])); continue
        if e.get("expected") is not None and r["out"] != e["expected"]:
            bad.append("%s prints %r, the page expects %r" % (tag, r["out"][:120], e["expected"][:120])); continue
        if slides is not None:
            if str(e.get("slide")) not in slides: bad.append("%s names a slide the deck does not hold" % tag); continue
            missing = shown_missing(r["out"], slides[str(e.get("slide"))], e.get("code", ""))
            if missing is None:
                if e.get("expected") is not None: same += 1; page_only += 1
                else: uncompared.append(tag)
                continue
            if missing: bad.append("%s prints %s, not shown as its slide's result" % (tag, ", ".join(missing[:3]))); continue
            same += 1
        elif e.get("expected") is not None: same += 1
        else: uncompared.append(tag)
    head = "Pyodide %s, %d examples: %d as shown%s" % (res["version"], len(ex), same, " (%d of them printing words only, held by the page's expected result)" % page_only if page_only else "")
    if bad: return "FAIL", "%s; %d fault(s): %s%s" % (head, len(bad), "; ".join(bad), "; %d not compared: %s" % (len(uncompared), ", ".join(uncompared[:8])) if uncompared else "")
    if uncompared: return "NOT RUN", "%s; %d not compared (no expected result in the page and no distinctive printed value on the slide): %s" % (head, len(uncompared), ", ".join(uncompared[:8]))
    return "PASS", head + ", all"


CURVE = 30   # a series of more points than this is a drawn curve, not values to read
CHARTWORD = re.compile(r"\b(chart|graph|plot|histogram)s?\b|\b(as|of) bars\b|\bbars? (of|showing|for|per|by)\b|\b(bar|pie|line|column|area) ?(chart|graph|diagram)s?\b|\bscatter ?plots?\b", re.I)   # 1.4.0: the 1.2.0 words and named chart forms; a figure with a curve or an axis is not a chart   # 1.3.0: bars, axes, pie, scatter, curve
def charts_native(deck):
    try:
        from pptx import Presentation
        from pptx.enum.shapes import MSO_SHAPE_TYPE as T
    except ImportError:
        return "NOT RUN", "python-pptx is not installed"
    if not os.path.isfile(deck): return "NOT RUN", "the deck is not given"
    bad, undescribed, charts, pics, curves = [], [], 0, 0, 0
    def walk(shapes):                                             # 1.3.0: pictures and charts inside groups are judged too
        for sh in shapes:
            if sh.shape_type == T.GROUP: yield from walk(sh.shapes)
            else: yield sh
    for i, s in enumerate(Presentation(deck).slides, 1):
        for sh in walk(s.shapes):
            if getattr(sh, "has_chart", False) and sh.has_chart:
                charts += 1
                x = sh.chart.part.blob.decode("utf-8", "replace")
                points = max((len(list(sr.values)) for pl in sh.chart.plots for sr in pl.series), default=0)
                if points > CURVE: curves += 1; continue          # a drawn curve: its values are not read one by one, labels would cover it
                if not re.search(r'<c:showVal val="1"', x): bad.append("slide %d: the chart %s shows no data labels" % (i, sh.name))
            elif sh.shape_type == T.PICTURE or (getattr(sh, 'is_placeholder', False) and hasattr(sh, 'image')):   # 1.4.0: a picture in a placeholder too
                pics += 1
                descr = " ".join(sh._element.xpath("./p:nvPicPr/p:cNvPr/@descr") + sh._element.xpath("./p:nvPicPr/p:cNvPr/@title"))
                # a file name such as bar_chart.png reads as 'bar chart png'
                if CHARTWORD.search(re.sub(r"(?<=[a-z])(?=[A-Z])|(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])", " ", re.sub(r"[_\-.]+", " ", sh.name + " " + descr)).replace("barchart", "bar chart").replace("piechart", "pie chart").replace("linechart", "line chart")): bad.append("slide %d: the picture %s is a chart drawn as a picture" % (i, sh.name))
                elif not descr.strip(): undescribed.append("slide %d (%s)" % (i, sh.name))
    if bad: return "FAIL", "%d fault(s): %s" % (len(bad), "; ".join(bad[:6]))
    if undescribed: return "NOT RUN", "%d native charts with data labels; %d picture(s) carry no description and cannot be judged: %s" % (charts, len(undescribed), ", ".join(undescribed[:6]))
    return "PASS", "%d native charts, each with data labels (%d of them curves of more than %d points, which need none); %d pictures, each described, none a chart" % (charts, curves, CURVE, pics)


CHECKS = {"fresh-prose": lambda a: fresh_prose(a[0], a[1] if len(a) > 1 else ""), "deck-frame": lambda a: deck_frame(a[0]),
          "register-paths": lambda a: register_paths(a[0], a[1] if len(a) > 1 else None), "repo-clean": lambda a: repo_clean(a[0]),
          "repo-manifest": lambda a: repo_manifest(a[0]), "repo-pushed": lambda a: repo_pushed(a[0]), "course-records": lambda a: course_records(a),
          "code-lines": lambda a: code_lines(a[0]), "deck-layout": lambda a: deck_layout(a[0]), "review-record": lambda a: review_record(a[0], a[1] if len(a) > 1 else ""),
          "slide-code-runs": lambda a: slide_code_runs(a[0], a[1] if len(a) > 1 else None), "charts-native": lambda a: charts_native(a[0])}


# ---- read-only: what a check opens, and the repository's state, before and after ----
def state(paths, repo=None):
    """The digest of every file a check opens (folders are not walked: a check names the files it reads), and a repository's head and status."""
    st = {}
    for p in paths:
        if os.path.isfile(p): st[p] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    if repo and os.path.isdir(os.path.join(repo, ".git")):
        st["@head"] = git(repo, "rev-parse", "HEAD")[1]; st["@status"] = git(repo, "status", "--porcelain")[1]
    return st


def guarded(paths, repo, fn):
    before = state(paths, repo); v, e = fn(); after = state(paths, repo)
    if before != after:
        changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
        return "FAIL", "the check changed what it read: %s" % ", ".join(os.path.basename(c) for c in changed[:5])
    return v, e


def conditions():
    import rdflib
    C = rdflib.Namespace("http://example.org/cme#")
    ab = newest("01-ontologies/cme_abox_v*.ttl"); g = rdflib.Graph().parse(ab, format="turtle"); rows = []
    for c in g.subjects(rdflib.RDF.type, C.ChecklistCondition):
        v = lambda p: (str(g.value(c, p)) if g.value(c, p) is not None else None)
        rows.append({"id": v(C.checklistConditionId), "scope": v(C.hasConditionScope).split("#")[-1], "check": v(C.runByCheck), "tool": v(C.runByTool),
                     "why": v(C.notRunBecause) or v(C.scopeReason)})
    if not rows: sys.exit("REFUSED: the package's data holds no checklist condition - a run over nothing is not a pass.")
    return sorted(rows, key=lambda r: [int(x) for x in r["id"].split(".")])


def main(a):
    if a and a[0] in CHECKS:
        args = a[1:]
        if not args: sys.exit("REFUSED: %s needs its input" % a[0])
        repo = args[0] if a[0].startswith("repo-") or a[0] == "register-paths" else None
        opened = [x for x in args if os.path.isfile(x)] + ([args[1] if len(args) > 1 else newest("03-materials/*materials*_v*.ttl", args[0]) or ""] if a[0] == "register-paths" else [])
        v, e = guarded(opened, repo, lambda: CHECKS[a[0]](args))
        print("chapter check 1.4.0, %s alone: %s  %s" % (a[0], v, e))
        return 0 if v == "PASS" else (1 if v == "FAIL" else 2)
    if not a: sys.exit(__doc__)
    repo = os.path.abspath(a[0]); opt = {}; i = 1
    while i < len(a):
        if a[i] in ("--deck", "--page", "--prose", "--book", "--register", "--json"): opt[a[i][2:]] = a[i + 1]; i += 2
        elif a[i] == "--records":
            j = i + 1
            while j < len(a) and not a[j].startswith("--"): j += 1
            opt["records"] = a[i + 1:j]; i = j
        else: sys.exit("REFUSED: unknown argument %s" % a[i])
    inputs = {"fresh-prose": [opt.get("prose", ""), opt.get("book", "")], "deck-frame": [opt.get("deck", "")], "register-paths": [repo] + ([opt["register"]] if "register" in opt else []),
              "repo-clean": [repo], "repo-manifest": [repo], "repo-pushed": [repo], "course-records": opt.get("records", []),
              "code-lines": [opt.get("deck", "")], "deck-layout": [opt.get("deck", "")], "review-record": [(opt.get("records") or [""])[0], opt.get("deck", "")],
              "slide-code-runs": [opt.get("page", "")] + ([opt["deck"]] if "deck" in opt else []), "charts-native": [opt.get("deck", "")]}
    rows = []
    for r in conditions():
        if r["scope"] == "Scope_OneCourse": r.update(verdict="LEFT TO THE COURSE", evidence=r["why"])
        elif r["check"] is None: r.update(verdict="NOT RUN", evidence="no CME check runs it: " + r["why"])
        elif r["tool"] != TOOL: r.update(verdict="ELSEWHERE", evidence="run by %s (%s), not by this tool" % (os.path.basename(r["tool"]), r["check"]))
        else:
            args = inputs[r["check"]]
            if not args or not all(args): v, e = "NOT RUN", "its input was not given"
            else: v, e = guarded([x for x in args if os.path.isfile(x)] + ([opt.get("register") or newest("03-materials/*materials*_v*.ttl", repo) or ""] if r["check"] == "register-paths" else []), repo, lambda: CHECKS[r["check"]](args))
            r.update(verdict=v, evidence=e)
        rows.append(r)
    print("CME chapter check 1.4.0 on %s (checklist conditions read from %s)" % (repo, os.path.basename(newest("01-ontologies/cme_abox_v*.ttl"))))
    for r in rows: print("  %-4s %-18s %-15s %s" % (r["id"], r["verdict"], r["check"] or "", r["evidence"][:150]))
    n = lambda v: sum(1 for r in rows if r["verdict"] == v)
    verdict = "FAIL" if n("FAIL") else ("INCOMPLETE" if n("NOT RUN") else "PASS")
    print("conditions: %d; run here: pass %d, fail %d, not run %d; run by another CME tool %d; left to the course %d" % (len(rows), n("PASS"), n("FAIL"), n("NOT RUN"), n("ELSEWHERE"), n("LEFT TO THE COURSE")))
    print("VERDICT:", verdict)
    if "json" in opt: json.dump(rows, open(opt["json"], "w"), indent=1)
    return {"PASS": 0, "FAIL": 1, "INCOMPLETE": 2}[verdict]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
