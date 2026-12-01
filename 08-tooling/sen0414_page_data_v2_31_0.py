#!/usr/bin/env python3
"""Data for a SEN0414 chapter page, version 2: everything the page shows, extracted from the chapter's
Stage 2 ontology and Stage 3 document, with every example executed and every code diagram built from
Python's own ast module under the given interpreter. Nothing is typed by hand except the agent names.
Usage: sen0414_page_data_v2_28_0.py <NN> <python>  ->  08-tooling/chNN-page/page_data_v2.json"""
__version__ = "2.31.0"
# 2.31.0 (a NEW file over 2.30.0; Lineage14, story ST14_Page_25_R): a chapter whose book ontology does not exist at the commit the course pins (the 3rd edition has no chapter 25) gets corpus.book = [] instead of a build that fails; the page then embeds no book block, as the first page of that chapter (9.35.0) had. Nothing else changed.
# 2.30.0 (over 2.29.0), Lineage11 change request CR11_ConceptPanels (the Owner's ruling of 2026-11-24 that the concept panels be book compliant): a chapter may carry
#   ch{NN}-page/try_it_setup_v*.json ({concept id: hidden set-up text}); the Try it example of that concept (the code is the book's, kept in the chapter A-box as before)
#   is then run with the set-up first, in a fresh temporary folder made by the set-up, and the set-up goes to the page as io.setup (template 9.53.7 runs it before the
#   shown code). A chapter with that file also leaves out the Lab pane Chapter examples (it was the old deck transcript; the Chapter code tab holds the chapter's code).
#   A chapter without the file builds exactly as with 2.29.0.
# 2.29.0 (over 2.28.0; a NEW file; for page template 9.53.6): a chapter-code manifest entry may carry "setup" (hidden lines that make the sample files the code needs); it is passed to the page, which runs setup and then the shown code and shows only the code (Lineage11, 2026-11-24). Nothing else changed from 2.28.0.
# 2.28.0 (over 2.27.0; a NEW file; for page template 9.53.4): a chapter-code manifest entry may carry "recorded" (the reason the example cannot run in a browser); it is passed to the page, which then shows the recorded result instead of running the unedited code. Nothing else changed from 2.27.0.
# 2.27.0 (over 2.26.0; a NEW file; task TK_MS_Ch04_Build, for page template 9.53.1): an input-output example or error condition that is not one expression (a def and a call, written over several lines and
#   without a lambda) is run as a program: the statements run, the value of the last expression is the result, the syntax tree is the module's, and no evaluation steps are drawn. One-expression examples are handled exactly as in 2.26.0.
# 2.26.0 (over 2.25.0; a NEW file; for page template 9.53.0): nothing changed in what it does - it reads the newest chapter ontology files (so the lambda-free ABox v1_0_3 of chapter 8) and the newest chapter-code manifest; the version is new so that page v9_92_0 names its own builder.
# 2.25.0 (over 2.24.0; for page template 9.52.1, the owner's page standard of 2026-10-22/23, ported from the sibling's page-data builder 2.24.0): the data gains
#   (a) "chaptercode": the chapter-code manifest 03-materials/chNN/page/chapter_code_chNN_v*.json (the newest version, or the file named by env CC_MANIFEST),
#       written by the deck task of the chapter: an ordered list of the deck's code examples, each with its order number (the deck's slide order), a short NAME,
#       the code that runs in the page with the chapter library the page defines (pywheels), the expected result and, optionally, the slide number, a note
#       and a hint for the result visual. The reader accepts the list at the top level or under "examples"; per item the keys order|n, name|title, code,
#       slide|slide_no, expected|expected_result|result|output, note|explain|explanation, viz, and refuses a manifest whose orders repeat or run backwards,
#       whose names repeat or are empty, or whose code is empty. When no manifest file exists the data carries no "chaptercode" and the template builds no
#       chapter-code tab.
#   (b) "panels": for every group (level 2) the ordered list of its concept panels (level 3 ids, document order), so that one panel holds one concept.
#   (c) environment PAGE_DATA_OUT: the folder the data is written to (default 08-tooling/chNN-page), so a scratch page can be built outside the repository.
#   Nothing else changed from 2.24.0.
# 2.24.0 (over 2.18.0, the version page 9.34.0 of chapter 20 was built with): reads course_page_config_v1_21_0.json (register 1.55.0); nothing else changed, so the newest lecture_v*.json (1.0.1) is embedded.
# 2.18.0 (over 2.17.0): reads course_page_config_v1_15_0.json (register 1.49.0); the time limit for running one example under the recording interpreter is 90 s (was 20 s): chapter 20's CertificateVerification example takes about 30 s because the aiosmtpd server waits out a failed TLS handshake; nothing else changed.
# 2.17.0 (over 2.16.0): reads course_page_config_v1_14_0.json (register 1.48.0); nothing else changed.
# 2.16.0 (over 2.15.0): reads course_page_config_v1_13_0.json (register 1.47.0); nothing else changed.
# 2.15.0 (over 2.14.0): reads course_page_config_v1_12_0.json (register 1.46.0); nothing else changed.
# 2.14.0 (over 2.13.0): reads course_page_config_v1_12_0.json (register 1.45.0). standin_v*.json may also carry "example_notes": {deck example name: note}, which becomes the note template 9.45.0 shows under that example in Chapter examples, and "recorded": {concept id: reason}. A concept named there keeps no runnable example on the page (the example needs something a browser cannot give, such as another program); the example's output as recorded when the chapter was built (data["python"]) and the reason are added to the concept as a paragraph headed "Recorded, not run on this page", so the page never shows a run that did not happen.
# 2.13.0 (over 2.12.0): reads course_page_config_v1_12_0.json (register 1.44.0). A chapter's pywheels file may name "boot_python" (a snippet the Python worker runs once after the wheels: data["py_boot"]) and "pyodide_packages", which become
#   data["py_packages"] (template 9.44.0 loads them from Pyodide's own distribution before it unpacks the wheels), and a chapter may carry
#   standin_v*.json {"markers", "note"}: every concept example whose code contains one of the markers gets io["note"], which template 9.44.0 shows above the
#   code, and its optional "notice" becomes data["notice"], shown at the top of the Overview by template 9.44.0 (chapter 15: the example runs the real library against a stand-in written for the study, not against Google).
# 2.12.0 (over 2.11.0): reads course_page_config_v1_9_0.json (register 1.43.0). A chapter may carry pywheels_v*.json: each wheel it names
#   is read from 03-materials/chNN/assets, checked against the SHA-256 recorded there and embedded as hex in data["py_wheels"], which
#   template 9.43.0 unpacks into the page's Python worker (chapter 14: openpyxl and et_xmlfile, absent from Pyodide's distribution).
#   Also 2.12.0: a deck console cell that is an unparenthesised tuple (a, b) was flattened to print(repr(a, b)), which is a TypeError;
#   it is now print(repr((a, b))), which prints what the interactive shell echoed. (Chapter 13's cells had none; chapter 14's three do.)
# 2.11.0 (over 2.10.0): reads course_page_config_v1_8_0.json (register 1.42.0, which adds the chapter 13 deck). No other change.
# 2.10.0 (over 2.9.0): the chapter's worked examples are read from ch{NN}-deck/examples_out_v*.json first (the deck's own transcript,
#   as 2.7.0 had it) and only when the deck has none from ch{NN}-page/examples_out_v*.json, the order 2.9.0 had reversed while a
#   deck was still being written. It also reads course_page_config_v1_7_0.json (register 1.41.0). Chapter 13's deck is committed, so its page now shows the deck's code. No other change.
# 2.9.0 (over 2.8.0): reads course_page_config_v1_6_0.json (materials register repointed to 1.40.0, which adds chapter 13); the
#   configuration filename is a constant here, so repointing the register needs this version. The chapter's worked examples
#   (data["examples"]) are read from the chapter's own newest ch{NN}-page/examples_out_v*.json when it has one, and otherwise
#   from ch{NN}-deck/examples_out_v*.json as before: a page built while its deck is still being written by another session
#   cannot read a deck file that does not exist yet, so it carries its own recorded transcript in the same shape.
#   A chapter may also carry limits_v*.json ({"limits": [text, ...]}); the list becomes data["course"]["limits"], which the
#   template already shows under About > Provenance & known limits (it appends its own three), so a chapter whose evidence
#   is partly recorded rather than re-run says so on the page. No other behaviour changed from 2.8.0.
# 2.8.0 (over 2.7.0): reads course_page_config_v1_5_0.json (materials register repointed to 1.39.0, which fills the
#   chapter 7-11 gap and carries chapter 12's entry into a configuration that actually embeds it); the config filename
#   is a hardcoded constant in this file, not auto-discovered, so repointing the register requires this version bump.
#   No other behaviour changed from 2.7.0.
# 2.7.0 (over 2.6.0), the owner's report of 2026-10-09 that the page's own worked examples never matched the slide
#   deck's code: the page's per-concept io examples are a separate, hand-curated set and always were, and the Lab
#   tab's Code Lab pane was entirely generic (meta-queries over the page's own data, not chapter content). This
#   version reads the chapter's own newest chNN-deck/examples_out_v*.json (the deck build's real executed REPL
#   transcript, the true source of the slide code) and flattens every named example's [code, out] cells into one
#   runnable script under data["examples"]: a cell whose out is falsy (None or "") is emitted verbatim (a statement,
#   assignment or void call); a cell whose out matches "<ExceptionName>: ..." is also emitted verbatim, so the
#   script genuinely raises the same error the slide shows (several chapters teach from a deliberate mistake, e.g.
#   chapter 3's randint used before its import - that is the point, not a bug to paper over); any other cell is
#   wrapped as print(repr(<code>)) to reproduce the interactive shell's auto-echo the deck's transcript captured.
#   No chapter without an examples_out file (none among 01-07; 08-24 are a different template generation) gets the
#   key at all, so the page build and the template degrade exactly as they already do for other optional sections.
# 2.6.0 (over 2.5.0), the owner's two-fold rule (2026-10-06) and the review of 2026-10-07 14:46, taken from the sibling
#   course's proven data builder: (a) reads course_page_config_v1_4_0.json (materials 1.37.0, the re-provisioned public
#   key, corpus.standards naming the two CME files with digests); (b) the chapter's 5N1K story companion
#   (sen0414_chNN_stories_v*.py, its own run_checks must pass) joins the page data under data["stories"], photographs
#   from 03-materials/chNN/assets through chNN-page/stories_img_v*.json, downscaled and embedded as data URIs;
#   (c) the CME narrative-to-diagram mapping is parsed from the CME checkout (CME_REPO, default /home/claude/cme) and
#   refused if a file's bytes differ from the recorded digest -> data["diagram_map"]; the newest
#   sen0414_chNN_diagrams_v*.py is imported, its run_checks(nodes, mapping) must pass, the type is ASSIGNED from the
#   mapping -> data["ndiag"], and the diagrams as cme:NarrativeDiagram individuals go into a Turtle block
#   (data["ndiag_abox"]) the page build embeds - never a file of the package (BP-D54 ceilings).
# 2.5.0: a document section may be several paragraphs, each opening with the question it answers ('What it is: ...'); the node keeps them as `paras` ([{facet, text}]) and its `body` is the first paragraph without the facet, so every consumer that wants one short statement still gets one; the co-mention relations read all the paragraphs.
# 2.4.0: reads course_page_config_v1_3_4.json, which adds the instructor's public key for exam release codes (the key pair is made outside the repository; only the public half is here).
# 2.3.0: reads course_page_config_v1_3_4.json (register 1.22.0, which lists the chapter 5 deck and page); a chapter may carry resources_v*.json (links, each opened and its title read on the date the file states) and lecture_v*.json (the deck's talk track), which become D.resources, D.resources_checked and D.lecture; the agents of chapter 5 are named.
# 2.2.2: reads course_page_config_v1_3_2.json (the course materials register of version 1.21.0, which lists the chapter 3 deck version 2.0.0 and page 9.6).
# 2.2.1: reads course_page_config_v1_3_1.json (the course materials register of version 1.20.0, which lists the chapter 4 deck, document and page).
# 2.2.0: the visuals file is the newest visuals_v*.json of the chapter (none is allowed), a chapter may replace the course's
# playground program with playground_v*.json, and the agents of chapters 3 and 4 are named. Chapters 1 and 2 build as before.
import ast, json, os, re, subprocess, sys
PV = os.environ.get("PAGE_VER", "9_4_2")  # generated files carry the page version they were produced for
import rdflib
from rdflib import RDF, RDFS, OWL
N, PY = sys.argv[1], sys.argv[2]
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RD = os.path.join(REPO, "03-materials", "ch%s" % N, "rdodi"); import glob
f = lambda p: sorted(glob.glob(os.path.join(RD, "sen0414_ch%s_%s_v*.ttl" % (N, p))), key=lambda x: [int(v) for v in x.rsplit("_v",1)[1][:-4].split("_")])[-1]
T = rdflib.Graph(); T.parse(f("domain_tbox"), format="turtle"); A = rdflib.Graph(); A.parse(f("domain_abox"), format="turtle")
D = rdflib.Graph(); D.parse(f("document"), format="turtle"); R = rdflib.Graph(); R.parse(f("research"), format="turtle")
DOC = rdflib.Namespace("http://example.org/rdodi/document-ontology#"); SK = rdflib.namespace.SKOS; DC = rdflib.namespace.DCTERMS
RDN = rdflib.Namespace("http://example.org/rdodi/domain-ontology#"); RES = rdflib.Namespace("http://example.org/rdodi/research-ontology#")
BASE = "http://example.org/sen0414/ch%s" % N; CH = rdflib.Namespace(BASE + "#")
pyver = subprocess.run([PY, "--version"], capture_output=True, text=True).stdout.strip()

EXEC = r'''
import ast, json, sys
expr = sys.argv[1]
setup = sys.argv[2] if len(sys.argv) > 2 else ""
def tree(n):
    kids = [tree(c) for c in ast.iter_child_nodes(n) if not isinstance(c, (ast.Load, ast.Store, ast.operator, ast.unaryop, ast.cmpop, ast.boolop))]
    if isinstance(n, ast.BinOp): lab = {ast.Add:"+",ast.Sub:"-",ast.Mult:"*",ast.Div:"/",ast.FloorDiv:"//",ast.Mod:"%",ast.Pow:"**"}.get(type(n.op), type(n.op).__name__)
    elif isinstance(n, ast.Constant): lab = repr(n.value)
    elif isinstance(n, ast.Name): lab = n.id
    elif isinstance(n, ast.Call): lab = "call"
    elif isinstance(n, ast.JoinedStr): lab = "f-string"
    elif isinstance(n, ast.FormattedValue): lab = "{ }"
    else: lab = type(n).__name__
    return {"label": lab, "kind": type(n).__name__, "children": kids}
if len(sys.argv) > 3 and sys.argv[3] == "page":
    # 2.30.0: the result as the page's own runner reads it: the set-up first, then the code; what it prints, then the value of its last line
    import io as _io, contextlib
    _buf = _io.StringIO(); _ns = {}
    with contextlib.redirect_stdout(_buf):
        try:
            if setup: exec(compile(setup, "<setup>", "exec"), _ns)
            _t = ast.parse(expr); _last = ast.Expression(_t.body.pop().value) if _t.body and isinstance(_t.body[-1], ast.Expr) else None
            exec(compile(_t, "<example>", "exec"), _ns)
            if _last is not None:
                _v = eval(compile(_last, "<example>", "eval"), _ns)
                if _v is not None: print(repr(_v))
        except Exception as _e:
            print(type(_e).__name__ + ": " + str(_e))
    print(json.dumps({"out": _buf.getvalue().rstrip(), "tree": tree(ast.parse(expr)), "steps": []})); sys.exit(0)
try:
    if setup: raise SyntaxError("a set-up is given: run the setup lines first, then the code, as the page does")
    t = ast.parse(expr, mode="eval").body
except SyntaxError:
    mod = ast.parse(expr); ns = {}
    try:
        if setup: exec(compile(setup, "<setup>", "exec"), ns)
        exec(compile(ast.Module(mod.body[:-1], []), "<example>", "exec"), ns)
        if isinstance(mod.body[-1], ast.Expr): out = repr(eval(compile(ast.Expression(mod.body[-1].value), "<example>", "eval"), ns))
        else: exec(compile(ast.Module(mod.body[-1:], []), "<example>", "exec"), ns); out = "None"
    except Exception as e: out = "%s: %s" % (type(e).__name__, e)
    print(json.dumps({"out": out, "tree": tree(mod), "steps": []})); sys.exit(0)
try: out = repr(eval(expr, {}))
except Exception as e: out = "%s: %s" % (type(e).__name__, e)
# evaluation steps: the innermost operation whose operands are already values is evaluated and replaced, until one value
# remains - every step computed by this interpreter, not written by hand
SAFE = {"int", "str", "float", "len", "round", "bool", "abs", "repr", "type", "min", "max"}
def reducible(n):
    if isinstance(n, ast.Call):
        return isinstance(n.func, ast.Name) and n.func.id in SAFE and not n.keywords and all(isinstance(a, ast.Constant) for a in n.args)
    if isinstance(n, ast.BoolOp) and isinstance(n.values[0], ast.Constant):
        # short-circuit: "and" stops at a false value, "or" at a true one, without evaluating the rest
        v = n.values[0].value
        if (isinstance(n.op, ast.And) and not v) or (isinstance(n.op, ast.Or) and v): return True
    if isinstance(n, (ast.BinOp, ast.UnaryOp, ast.Compare, ast.BoolOp)):
        return all(isinstance(c, ast.Constant) for c in ast.iter_child_nodes(n) if isinstance(c, ast.expr))
    if isinstance(n, ast.IfExp):
        return isinstance(n.test, ast.Constant) and isinstance(n.body, ast.Constant) and isinstance(n.orelse, ast.Constant)
    if isinstance(n, ast.JoinedStr):
        return all(isinstance(v, ast.Constant) or (isinstance(v, ast.FormattedValue) and isinstance(v.value, ast.Constant) and v.format_spec is None) for v in n.values)
    return False
steps = []
try:
    whole = ast.parse(expr, mode="eval")
    for _ in range(40):
        # Python evaluates operands left to right, innermost first: post-order, and the first reducible node wins
        def post(n):
            if isinstance(n, ast.BoolOp):
                # operands left to right, stopping as soon as the operation can short-circuit
                for c in n.values:
                    yield from post(c)
                    if reducible(n): break
                yield n; return
            for c in ast.iter_child_nodes(n): yield from post(c)
            yield n
        cand = [n for n in post(whole.body) if reducible(n)]
        if not cand: break
        node = cand[0]
        before, focus = ast.unparse(whole.body), ast.unparse(node)
        try: val = eval(compile(ast.Expression(node), "<step>", "eval"), {})
        except Exception as e:
            steps.append({"expr": before, "focus": focus, "value": "%s: %s" % (type(e).__name__, e), "error": True}); break
        if not isinstance(val, (int, float, str, bool, type(None))): break
        steps.append({"expr": before, "focus": focus, "value": repr(val)})
        new = ast.Constant(val)
        for parent in ast.walk(whole):
            for f, v in ast.iter_fields(parent):
                if v is node: setattr(parent, f, new)
                elif isinstance(v, list): parent.__dict__[f] = [new if x is node else x for x in v]
        ast.fix_missing_locations(whole)
        if isinstance(whole.body, ast.Constant): break
except SyntaxError:
    steps = []
print(json.dumps({"out": out, "tree": tree(t), "steps": steps}))
'''
def ex(expr, setup="", page=False):
    r = subprocess.run([PY, "-c", EXEC, expr] + ([setup, "page"] if page else ([setup] if setup else [])), capture_output=True, text=True, timeout=90)
    return json.loads(r.stdout)

label = lambda c: str(T.value(c, RDFS.label))
classes = list(T.subjects(RDF.type, OWL.Class))
parent = {str(c): str(T.value(c, RDFS.subClassOf)) if T.value(c, RDFS.subClassOf) else None for c in classes}
secs = {str(D.value(s, DC.source)): s for s in D.subjects(DOC.sectionTitle, None)}
order = sorted(classes, key=lambda c: int(D.value(secs[str(c)], DOC.sectionOrder)))
FACETS = ("What it is", "Why it matters", "Where you meet it", "How it works", "What changed", "Watch out")
def PARAS(t):
    out = []
    for p in t.split("\n\n"):
        m = re.match(r"^(%s): (.*)$" % "|".join(FACETS), p, re.S)
        out.append({"facet": m.group(1), "text": m.group(2)} if m else {"facet": "", "text": p})
    return out
_TRYF = sorted(glob.glob(os.path.join(REPO, "08-tooling", "ch%s-page" % N, "try_it_setup_v*.json")), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")])
TRY = json.load(open(_TRYF[-1], encoding="utf-8")) if _TRYF else {}
if _TRYF: TRY = {k: v for k, v in TRY.items() if not k.startswith("_")}
nodes = []
for c in order:
    s = secs[str(c)]; cid = str(c).split("#")[-1]
    X = next((x for x in A.subjects(RDF.type, c) if str(x).split("#")[-1].startswith("X_")), None)
    node = {"id": cid, "label": label(c), "level": int(D.value(s, DOC.hierarchyLevel)), "parent": parent[str(c)].split("#")[-1] if parent[str(c)] else None,
            "body": PARAS(str(D.value(s, SK.definition)))[0]["text"], "paras": PARAS(str(D.value(s, SK.definition))) if "\n\n" in str(D.value(s, SK.definition)) else [], "section_iri": str(s), "class_iri": str(c)}
    if X is not None:
        node["example"] = str(A.value(X, RDFS.label)); node["definition"] = str(A.value(X, SK.definition))
        io = A.value(X, RDN.hasIOExample)
        if io is not None:
            e = str(A.value(io, CH.input)); _st = TRY.get(cid, ""); r = ex(e, _st, bool(TRY)); node["io"] = {"code": e, "out": r["out"], "tree": r["tree"], "steps": r.get("steps", [])}
            if _st: node["io"]["setup"] = _st  # 2.30.0: hidden set-up lines of a concept's Try it example (the sample files it uses)
        er = A.value(X, RDN.hasErrorCondition)
        if er is not None:
            e = str(A.value(er, RDFS.label)).split(" raises ")[0]; node["error"] = {"code": e, "out": ex(e)["out"]}
        own = A.value(X, CH.hasOwner)
        if own is not None: node["owner"] = str(own).split("#")[-1].replace("X_", "")
    nodes.append(node)
ids = {n["id"] for n in nodes}; bylabel = {n["label"].lower(): n["id"] for n in nodes}
# Relations, each with its evidence: stated in the ontology, or a co-mention the document itself makes.
rels = []
for n in nodes:
    if n["parent"]: rels.append({"source": n["id"], "target": n["parent"], "type": "is a kind of", "evidence": "rdfs:subClassOf in the chapter's domain TBox"})
    if n.get("owner"): rels.append({"source": n["id"], "target": n["owner"], "type": "operates on", "evidence": "hasOwner (a subproperty of RDODI's hasOwningConcept) in the chapter's domain ABox"})
for n in nodes:
    if n["level"] < 3: continue
    for m in nodes:
        if m is n or m["level"] < 3 or m["parent"] == n["parent"]: continue
        if re.search(r"\b%s\b" % re.escape(m["label"].lower()), " ".join([p["text"] for p in n["paras"]] if n["paras"] else [n["body"]]).lower()):
            rels.append({"source": n["id"], "target": m["id"], "type": "mentions", "evidence": "the document's section on %s names %s" % (n["label"], m["label"])})
# Subjects and their agents: one per second-level subject, named for what it covers.
AGENT = {"NumericValue": "Numbers agent", "TextValue": "Text agent", "ArithmeticOperation": "Arithmetic agent", "TextOperation": "String agent",
         "BindingOperation": "Variables agent", "IOFunction": "Input-output agent", "ConversionFunction": "Conversion agent", "MeasurementFunction": "Measurement agent",
         "InteractiveEnvironment": "Shell agent", "InterpreterBuild": "Interpreter agent", "StringFormatting": "Formatting agent", "Tooling": "Tooling agent",
         "TruthValue": "Truth agent", "EqualityComparison": "Equality agent", "OrderingComparison": "Ordering agent", "LogicalOperator": "Logic agent",
         "Evaluation": "Evaluation agent", "ControlStructure": "Structure agent", "Branching": "Branching agent", "ExpressionForm": "Expression agent",
         "PatternMatching": "Matching agent", "Style": "Style agent",
         "ConditionLoop": "Condition loops agent", "CountedLoop": "Counted loops agent", "RangeSequence": "Range agent", "IterationHelper": "Iteration agent",
         "EarlyExit": "Early exit agent", "Skipping": "Skipping agent", "LoopCompletion": "Loop ending agent", "ImportForm": "Imports agent", "ExpressionStyle": "Expression style agent", "Hazard": "Hazards agent",
         "Raising": "Raising agent", "Tracebacks": "Traceback agent", "Assert": "Assertion agent", "Setup": "Logging setup agent", "Levels": "Logging levels agent", "Practice": "Logging practice agent", "Controls": "Debugger controls agent", "PythonDebugger": "Python debugger agent", "WorkedCases": "Worked cases agent"}
agents = [{"id": "agent-" + n["id"], "name": AGENT.get(n["id"], n["label"] + " agent"), "subject": n["id"],
           "covers": [m["id"] for m in nodes if m["parent"] == n["id"]] + [n["id"]]} for n in nodes if n["level"] == 2]
refs = sorted((str(R.value(p, RDFS.label)), str(R.value(p, DC.source))) for p in R.subjects(RDF.type, RES.Publication))
title = next(str(o) for s, o in D.subject_objects(RDFS.label) if str(s).endswith("#Document"))
SEN = rdflib.Namespace("http://example.org/sen0414#")
findings = sorted(((str(R.value(x, RDFS.label)), str(R.value(x, SEN.findingText))) for x in R.subjects(RDF.type, SEN.Finding)), key=lambda x: x[0])
COURSE = json.load(open(os.path.join(REPO, "08-tooling", "course_page_config_v1_21_0.json")))
import re as _re2, subprocess as _sp2
_pin = _re2.search(r'pinnedCommit "([0-9a-f]{40})"', open(os.path.join(REPO, COURSE["corpus"]["book_pin_source"])).read()).group(1)
_keep = [p for p in COURSE["corpus"]["book"] if _sp2.run(["git", "-C", os.environ.get("ONT", "/home/claude/Ontologies"), "cat-file", "-e", "%s:%s" % (_pin, p.replace("{nn}", N))], capture_output=True).returncode == 0]
if len(_keep) != len(COURSE["corpus"]["book"]): print("book ontology of chapter %s: none at the pinned commit; corpus.book = []" % N)
COURSE["corpus"]["book"] = _keep
DISC = os.path.join(REPO, "08-tooling", "ch%s-page" % N, "discussion_v1_0_0.json")
_vf = sorted(glob.glob(os.path.join(REPO, "08-tooling", "ch%s-page" % N, "visuals_v*.json")), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")])
VIS = _vf[-1] if _vf else ""
_pf = sorted(glob.glob(os.path.join(REPO, "08-tooling", "ch%s-page" % N, "playground_v*.json")), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")])
if _pf: COURSE["playground"] = {k: v for k, v in json.load(open(_pf[-1])).items() if not k.startswith("_")}
def newest(pat):
    fs = sorted(glob.glob(os.path.join(REPO, "08-tooling", "ch%s-page" % N, pat)), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")])
    return json.load(open(fs[-1])) if fs else None
_res = newest("resources_v*.json"); _lec = newest("lecture_v*.json")
_lim = newest("limits_v*.json")  # 2.9.0: a chapter may list its own known limits (what was recorded, not re-run, and what could not be run); they join the page's Provenance & known limits
if _lim: COURSE["limits"] = list(_lim["limits"])
# ---- 2.7.0: the chapter's own deck examples, flattened into runnable scripts that match the slide transcript ----
_ef = sorted(glob.glob(os.path.join(REPO, "08-tooling", "ch%s-deck" % N, "examples_out_v*.json")), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")]) \
    or sorted(glob.glob(os.path.join(REPO, "08-tooling", "ch%s-page" % N, "examples_out_v*.json")), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")])
EXAMPLES = None
if _ef:
    _ERR = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*(Error|Exception|Warning):")
    def _flatten(cells):
        lines = []
        for code, out in cells:
            if not out or (isinstance(out, str) and _ERR.match(out.strip())):
                lines.append(code)
            else:
                try: _tup = isinstance(ast.parse(code.strip(), mode="eval").body, ast.Tuple)
                except SyntaxError: _tup = False
                lines.append("print(repr((%s)))" % code if _tup else "print(repr(%s))" % code)  # 2.12.0: a cell that is a bare tuple (a, b) is one argument
        return "\n".join(lines)
    _deck = json.load(open(_ef[-1]))
    EXAMPLES = [{"name": k, "code": _flatten(v)} for k, v in _deck.items() if not k.startswith("_")]
    print("examples: %d from %s (the deck's own worked examples, this chapter)" % (len(EXAMPLES), os.path.basename(_ef[-1])))
# ---- 2.7.0: the chapter's 5N1K stories, checked by their own module, photos from the deck's assets --------------
STORIES = None
if True:
    _sf = sorted(glob.glob(os.path.join(REPO, "08-tooling", "sen0414_ch%s_stories_v*.py" % N)),
                 key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-3].split("_")])
    if _sf:
        import base64, io, importlib.util
        from PIL import Image
        spec = importlib.util.spec_from_file_location("stories_mod", _sf[-1]); _sm = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_sm)
        _bad = _sm.run_checks()
        if _bad: raise SystemExit("story companion %s fails its own checks: %s" % (os.path.basename(_sf[-1]), _bad))
        _imap = {}
        _if = sorted(glob.glob(os.path.join(REPO, "08-tooling", "ch%s-page" % N, "stories_img_v*.json")), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")])
        if _if: _imap = {k: v for k, v in json.load(open(_if[-1])).items() if not k.startswith("_")}
        ADIR = os.path.join(REPO, "03-materials", "ch%s" % N, "assets")
        def _embed(fn, maxw):
            fp = os.path.join(ADIR, fn)
            if not os.path.exists(fp): raise SystemExit("stories_img maps %s, which is not in %s" % (fn, ADIR))
            im = Image.open(fp); im.load()
            if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
            buf = io.BytesIO()
            if fn.lower().endswith(".png"): im.save(buf, "PNG", optimize=True); mime = "image/png"
            else: im.convert("RGB").save(buf, "JPEG", quality=82, optimize=True); mime = "image/jpeg"
            return {"data": "data:%s;base64,%s" % (mime, base64.b64encode(buf.getvalue()).decode()), "w": im.width, "h": im.height}
        STORIES = []
        for s in _sm.STORIES:
            e = {k: s[k] for k in ("id", "title", "when", "who", "where", "link", "story", "lesson", "source")}
            e["concepts"] = list(s.get("concepts", []))
            pics = _imap.get(s["id"], [])
            e["imgs"] = [dict(_embed(p["file"], 640 if len(pics) == 1 else 420), credit=p["credit"], file=p["file"]) for p in pics]
            STORIES.append(e)
        print("stories: %d from %s (%d with photographs, %d photographs embedded)" % (
            len(STORIES), os.path.basename(_sf[-1]), sum(1 for e in STORIES if e["imgs"]), sum(len(e["imgs"]) for e in STORIES)))
# ---- 2.11.0: the CME narrative-to-diagram mapping, and the chapter's authored diagrams typed by it ----------------
import hashlib
CME_REPO = os.environ.get("CME_REPO", "/home/claude/cme")
CMEN = rdflib.Namespace("http://example.org/cme#")
MAPG = rdflib.Graph()
for st in COURSE["corpus"].get("standards", []):
    fp = os.path.join(CME_REPO, st["folder"], st["path"]); b = open(fp, "rb").read()
    if hashlib.sha256(b).hexdigest() != st["sha256"]:
        raise SystemExit("the CME standard %s at %s does not match the digest recorded in the configuration; re-run course_page_config_build" % (st["path"], fp))
    MAPG.parse(data=b.decode(), format="turtle")
def _lab(s): return str(MAPG.value(s, RDFS.label) or "")
DMAP = {}
for p in MAPG.subjects(RDF.type, CMEN.NarrativePattern):
    types = [str(t).split("#")[1] for t in MAPG.objects(p, CMEN.suggestsDiagram)]
    DMAP[str(p).split("#")[1]] = {"label": _lab(p), "question": str(MAPG.value(p, CMEN.answersQuestion) or ""), "cues": sorted(str(c) for c in MAPG.objects(p, CMEN.cuePhrase)),
                                   "types": types, "notation": str(MAPG.value(CMEN[types[0]], CMEN.notation) or "") if types else "", "renderer": str(MAPG.value(CMEN[types[0]], CMEN.renderer) or "") if types else ""}
NDIAG = None; NDIAG_ABOX = None
if True:
    _df = sorted(glob.glob(os.path.join(REPO, "08-tooling", "sen0414_ch%s_diagrams_v*.py" % N)), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-3].split("_")])
    if _df:
        import importlib.util
        spec = importlib.util.spec_from_file_location("diagrams_mod", _df[-1]); _dm = importlib.util.module_from_spec(spec); spec.loader.exec_module(_dm)
        _bad = _dm.run_checks(nodes, DMAP)
        if _bad: raise SystemExit("diagram companion %s fails its checks: %s" % (os.path.basename(_df[-1]), _bad))
        NDIAG = [{k: d[k] for k in ("id", "pattern", "type", "title", "concepts", "read_from", "why", "data", "grounding")} for d in _dm.DIAGRAMS]
        # the diagrams as individuals of the CME vocabulary, beside the page
        def _tl(s): return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'
        ab = ["@prefix cme: <http://example.org/cme#> .", "@prefix chx: <http://example.org/sen0414/ch%s#> .", "@prefix owl: <http://www.w3.org/2002/07/owl#> .", "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .", "@prefix dcterms: <http://purl.org/dc/terms/> .", "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .", "",
              "<http://example.org/sen0414/ch%s/diagrams> a owl:Ontology ; rdfs:label \"SEN0414 ch%s narrative diagrams - ABox\"@en ; owl:versionInfo \"%s\" ; dcterms:identifier \"sen0414_ch%s_diagrams_abox_v%s\" ;" % (N, N, _dm.__version__, N, _dm.__version__.replace(".", "_")),
              "    rdfs:comment \"The chapter's authored diagrams as cme:NarrativeDiagram individuals: generated by sen0414_page_data_v2_6_0.py from sen0414_ch%s_diagrams_v%s.py, typed by the CME narrative-to-diagram mapping (a module of cme_standards_adoption_v1_3_0.ttl, CME 0.16.0).\"@en ; owl:imports <http://example.org/cme/narrative-diagram> ." % (N, _dm.__version__.replace(".", "_")), ""]
        ab[1] = ab[1] % N
        for d in NDIAG:
            ab.append("chx:Diagram_%s a cme:NarrativeDiagram ; rdfs:label %s@en ; cme:hasPattern cme:%s ; cme:hasDiagramType cme:%s ; cme:readFrom %s ; cme:elementCount %d ;" % (d["id"], _tl(d["title"]), d["pattern"], d["type"], _tl(d["read_from"]), len(_dm._labels(d))))
            ab.append("    " + " ; ".join("cme:accompanies %s" % _tl(c) for c in d["concepts"]) + " ; rdfs:comment %s@en ." % _tl(d["why"]))
        _abn = "sen0414_ch%s_diagrams_abox_v%s.ttl" % (N, _dm.__version__.replace(".", "_"))
        _abt = "\n".join(ab) + "\n"
        rdflib.Graph().parse(data=_abt, format="turtle")
        NDIAG_ABOX = {"name": _abn, "text": _abt}
        print("diagrams: %d from %s (%s), grounding %s; ABox block %s (embedded in the page, not a file: BP-D54 counts every Turtle file of the package, and the course's A-file ceiling is 34)" % (len(NDIAG), os.path.basename(_df[-1]), ", ".join("%s->%s" % (d["pattern"], d["type"]) for d in NDIAG), " ".join("%d/%d" % tuple(d["grounding"]) for d in NDIAG), _abn))
data = {"_version": PV.replace("_", "."), "visuals": {k: v for k, v in (json.load(open(VIS)) if os.path.exists(VIS) else {}).items() if not k.startswith("_")}, "course": COURSE, "discussion": json.load(open(DISC)) if os.path.exists(DISC) else [], "findings": findings, "unit": None,
        "research_file": os.path.basename(f("research")), "chapter": int(N), "title": title, "python": pyver, "nodes": nodes, "relations": rels, "agents": agents, "refs": refs}
if _res: data["resources"] = _res["links"]; data["resources_checked"] = _res["checked"]
if _lec: data["lecture"] = _lec["slides"]
_pw = newest("pywheels_v*.json")
if _pw:
    import hashlib as _h
    data["py_wheels"] = []
    for w in _pw["wheels"]:
        b = open(os.path.join(REPO, "03-materials", "ch%s" % N, "assets", w["file"]), "rb").read()
        if _h.sha256(b).hexdigest() != w["sha256"]: raise SystemExit("wheel %s does not match its recorded SHA-256" % w["file"])
        data["py_wheels"].append({"name": w["file"], "hex": b.hex()})
    print("wheels: %s" % ", ".join(w["name"] for w in data["py_wheels"]))
    if _pw.get("boot_python"): data["py_boot"] = _pw["boot_python"]
    if _pw.get("pyodide_packages"): data["py_packages"] = list(_pw["pyodide_packages"]); print("pyodide packages: %s" % ", ".join(data["py_packages"]))
_so = newest("standin_v*.json")
if _so:
    _k = 0
    for _n in nodes:
        if "io" in _n and any(_m in _n["io"]["code"] for _m in _so["markers"]): _n["io"]["note"] = _so["note"]; _k += 1
    print("stand-in note on %d examples" % _k)
    if _so.get("notice"): data["notice"] = _so["notice"]
    for _nm, _tx in (_so.get("example_notes") or {}).items():
        _e = next(x for x in EXAMPLES if x["name"] == _nm); _e["note"] = _tx
    print("example notes: %s" % ", ".join((_so.get("example_notes") or {}).keys()))
    for _id, _why in (_so.get("recorded") or {}).items():
        _n = next(x for x in nodes if x["id"] == _id)
        if "io" not in _n: raise SystemExit("recorded concept %s has no example" % _id)
        _t = "%s Recorded output, produced when the chapter was built under %s and not in your browser: %s" % (_why, data["python"], _n["io"]["out"])
        if _n["paras"]: _n["paras"].append({"facet": "Recorded, not run on this page", "text": _t})
        else: _n["body"] = _n["body"] + " " + _t
        del _n["io"]
    print("recorded, no runnable example: %s" % ", ".join((_so.get("recorded") or {}).keys()))
if _TRYF: EXAMPLES = []  # 2.30.0: a chapter with Try it set-ups shows the chapter's code only in the Chapter code tab; the Lab pane Chapter examples (the old deck transcript) is left out
if EXAMPLES is not None: data["examples"] = EXAMPLES
if STORIES is not None: data["stories"] = STORIES
data["diagram_map"] = DMAP
if NDIAG is not None: data["ndiag"] = NDIAG; data["ndiag_abox"] = NDIAG_ABOX
def _cc_manifest():
    """the deck's chapter-code manifest, validated and normalised, or None when the chapter has none"""
    f = os.environ.get("CC_MANIFEST") or ""
    if not f:
        fs = sorted(glob.glob(os.path.join(REPO, "03-materials", "ch%s" % N, "page", "chapter_code_ch%s_v*.json" % N)), key=lambda x: [int(v) for v in x.rsplit("_v", 1)[1][:-5].split("_")])
        f = fs[-1] if fs else ""
    if not f: return None
    raw = json.load(open(f, encoding="utf-8")); items = raw.get("examples", raw.get("items")) if isinstance(raw, dict) else raw
    if not isinstance(items, list) or not items: raise SystemExit("chapter-code manifest %s holds no list of examples" % f)
    pick = lambda it, *ks: next((it[k] for k in ks if k in it and it[k] is not None), None)
    out, seen_o, seen_n = [], set(), set()
    for i, it in enumerate(items):
        o = pick(it, "order", "n"); o = i + 1 if o is None else int(o)
        nm = str(pick(it, "name", "title") or "").strip(); code = pick(it, "code")
        if not nm: raise SystemExit("chapter-code manifest %s: example %d has no name" % (f, i + 1))
        if not isinstance(code, str) or not code.strip(): raise SystemExit("chapter-code manifest %s: example %r has no code" % (f, nm))
        if o in seen_o or (out and o < out[-1]["order"]): raise SystemExit("chapter-code manifest %s: order %d repeats or runs backwards at %r" % (f, o, nm))
        if nm.lower() in seen_n: raise SystemExit("chapter-code manifest %s: the name %r repeats" % (f, nm))
        seen_o.add(o); seen_n.add(nm.lower())
        e = {"order": o, "name": nm, "code": code}
        for k, ks in (("slide", ("slide", "slide_no")), ("expected", ("expected", "expected_result", "result", "output")), ("note", ("note", "explain", "explanation")), ("viz", ("viz",)), ("recorded", ("recorded",)), ("setup", ("setup",))):
            v = pick(it, *ks)
            if v is not None: e[k] = v if k == "slide" else str(v)
        out.append(e)
    return {"file": os.path.relpath(f, REPO), "version": (raw.get("_version") if isinstance(raw, dict) else None) or os.path.basename(f).rsplit("_v", 1)[1][:-5].replace("_", "."), "examples": out}
_cc = _cc_manifest()
if _cc: data["chaptercode"] = _cc; print("chapter code: %d examples from %s" % (len(_cc["examples"]), _cc["file"]))
else: print("chapter code: no manifest file for ch%s, so the page has no chapter-code tab" % N)
data["panels"] = {m["id"]: [n["id"] for n in nodes if n["parent"] == m["id"]] for m in nodes if m["level"] == 2}
print("panels: %d groups, %d concept panels (one concept each; the template adds the group and subject panels)" % (len(data["panels"]), sum(len(v) for v in data["panels"].values())))
out = os.environ.get("PAGE_DATA_OUT") or os.path.join(REPO, "08-tooling", "ch%s-page" % N); os.makedirs(out, exist_ok=True)
json.dump(data, open(os.path.join(out, "page_data_v%s.json" % PV), "w", encoding="utf-8"), indent=1)
print("chapter %s: %d concepts, %d relations (%d stated, %d co-mentions), %d agents, %d executed examples with ast trees, under %s" % (
    N, len(nodes), len(rels), sum(1 for r in rels if r["type"] != "mentions"), sum(1 for r in rels if r["type"] == "mentions"),
    len(agents), sum(1 for n in nodes if "io" in n), pyver))
