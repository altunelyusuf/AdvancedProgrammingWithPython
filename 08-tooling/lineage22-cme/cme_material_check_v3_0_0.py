#!/usr/bin/env python3
"""CME material check v3.0.0: tests the built automatic conditions of the material rulings
(the module material-rulings of the newest cme_abox) on one deck and, optionally, its page.
Checks: title-words, visual-present, notes-words, notes-labels, code-in-page, no-prompts, code-parses, no-lambda;
2.0.0 (release controls C6.7 and C6.8): generator-inputs, version-gate. A major step: the tool now ends with exit 1 when a check fails
(1.0.1 always ended with 0), which a caller that ignored the exit relied on.
  generator-inputs  the no-lambda and no-prompts tests also run on the files a deck or page is generated from (--inputs FILE ...):
                    a correction made only on a built copy is refused before a rebuild brings the old form back
  version-gate      the own-version check (newest cme_version_check of the package) is run on the course repository
                    (--version-repo REPO) from the course's baseline (the package's newest baseline of the course, or --baseline FILE);
                    a refused step fails the material check, and so does a course with no baseline, since without one the rule binds nothing
3.0.0 (the handed rulings MR7 to MR18, box 18): abbrev-item, first-use-full, slide-source-match, slide-code-apart, code-slide-goal,
exam-answers-open, exam-no-metadata, module-example, notes-reader, story-no-labels, no-analogy, story-picture; the lambda conditions count
a lambda expression only (the word, a space, parameters and a colon), never the word as a key or an editor hint; --reading OUT.ttl writes
a reading of the deck and of the page, one finding per built condition, for the shapes of the material rulings to judge. A major step:
the new checks fail decks and pages that passed 2.0.0.
NOT built (never read as a pass): page-runs-slide-code, taught-only, slide-source-runs (needs a browser), references-cited (needs the
lecture's citations), page-one-draft (a page's release is held in each course's own materials record). Reviewed conditions are not tested here.
Usage: python3 cme_material_check_v2_0_0.py DECK.pptx [PAGE.html] [--taught lambda] [--inputs FILE ...] [--version-repo REPO [--baseline FILE]] [--json OUT.json] [--reading OUT.ttl]
       python3 cme_material_check_v2_0_0.py generator-inputs FILE [FILE ...]      one check alone
       python3 cme_material_check_v2_0_0.py version-gate REPO [BASELINE.json]     one check alone
Exit code (2.0.0): 0 when every check run passes, 1 when one fails."""
import sys, re, ast, json, html, os, glob, subprocess
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE as T

args = [a for a in sys.argv[1:]]
taught = set(); out = None
LAMBDA = re.compile(r'(?<![\w"\'.$-])lambda\s+[A-Za-z_*][\w ,*=]*:')
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def generator_inputs(files):
    """The text tests of no-lambda and no-prompts on the inputs a material is generated from. Each lambda expression and each prompt line
    found is a failure, named by file and line. JSON inputs are read as their text values; others as text."""
    fails, checked = [], 0
    for f in files:
        raw = open(f, encoding='utf-8', errors='replace').read()
        texts = [raw]
        if f.endswith('.json'):
            try:
                texts = []
                def walk(x):
                    if isinstance(x, str): texts.append(x)
                    elif isinstance(x, dict): [walk(v) for v in x.values()]
                    elif isinstance(x, list): [walk(v) for v in x]
                walk(json.loads(raw))
            except ValueError: texts = [raw]
        checked += 1
        for t in texts:
            t = t.replace('\\n', '\n')
            for ln, line in enumerate(t.split('\n'), 1):
                if 'lambda' not in taught and LAMBDA.search(line): fails.append((os.path.basename(f), 'lambda: ' + line.strip()[:60]))
                if re.match(r'^\s*(>>>|\.\.\.\s)', line): fails.append((os.path.basename(f), 'prompt line: ' + line.strip()[:60]))
    return {'checked': checked, 'fail': fails}
def version_gate(repo, baseline=None):
    """The newest own-version check of the package on the course repository, with the course's baseline when one is held."""
    vk = lambda p: [int(x) for x in re.findall(r'_v(\d+)_(\d+)_(\d+)', p)[-1]]
    tools = glob.glob(os.path.join(PKG, '03-tooling', 'cme_version_check_v*.py'))
    if not tools: return {'checked': 1, 'fail': [('version-gate', 'the package holds no own-version check')]}
    code = None
    for p in glob.glob(os.path.join(repo, '03-materials', 'ch*', '**', '*_v*_*_*.*'), recursive=True):
        m = re.match(r'([A-Za-z]+\d+)_', os.path.basename(p))
        if m: code = m.group(1).upper(); break
    base = [baseline] if baseline else (sorted(glob.glob(os.path.join(PKG, '03-tooling', 'baselines', 'cme_version_baseline_%s_v*.json' % code)), key=vk) if code else [])
    if not base: return {'checked': 1, 'fail': [('version-gate', 'no own-version baseline is held for course %s: without one the rule binds no step' % code)]}
    cmd = [sys.executable, '-I', '-B', max(tools, key=vk), repo, '--baseline', base[-1]]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if 'Traceback' in r.stdout + r.stderr: return {'checked': 1, 'fail': [('version-gate', 'the own-version check crashed')]}
    fails = [('version-gate', l.strip()[5:90]) for l in r.stdout.splitlines() if l.startswith('FAIL')]
    if r.returncode and not fails: fails = [('version-gate', 'the own-version check refused (exit %d)' % r.returncode)]
    return {'checked': 1, 'fail': fails, 'baseline': os.path.basename(base[-1])}
if args and args[0] in ('generator-inputs', 'version-gate'):
    one = generator_inputs(args[1:]) if args[0] == 'generator-inputs' else version_gate(args[1], args[2] if len(args) > 2 else None)
    print("material check 3.0.0, %s alone: %s  failed %d/%d" % (args[0], 'PASS' if not one['fail'] else 'FAIL', len(one['fail']), one['checked']))
    for f in one['fail'][:12]: print("   %s: %s" % f)
    sys.exit(1 if one['fail'] else 0)
inputs = []; vrepo = None
if '--inputs' in args:
    i = args.index('--inputs'); j = i + 1
    while j < len(args) and not args[j].startswith('--'): inputs.append(args[j]); j += 1
    del args[i:j]
vbase = None
if '--version-repo' in args: i = args.index('--version-repo'); vrepo = args[i+1]; del args[i:i+2]
if '--baseline' in args: i = args.index('--baseline'); vbase = args[i+1]; del args[i:i+2]
if '--taught' in args: i = args.index('--taught'); taught = set(args[i+1].split(',')); del args[i:i+2]
if '--json' in args: i = args.index('--json'); out = args[i+1]; del args[i:i+2]
reading_out = None
if '--reading' in args: i = args.index('--reading'); reading_out = args[i+1]; del args[i:i+2]
deck = args[0]; page = args[1] if len(args) > 1 else None
LABEL = re.compile(r'^\s*(SAY|ASK|STORY[^:]{0,30}|NOTE|CUE|TIP)\s*:', re.M)
PROMPT = re.compile(r'^\s*(>>>|\.\.\.|>>)', re.M)
SPECIAL = re.compile(r'^(part\s+\d+|agenda|summary|resources|questions|practice|title|references|further)', re.I)

def frames(slide):
    for sh in slide.shapes:
        if not sh.has_text_frame: continue
        fonts = {r.font.name for p in sh.text_frame.paragraphs for r in p.runs}
        if 'Courier New' in fonts: yield sh
def title_of(slide):
    for sh in slide.shapes:
        if sh.has_text_frame and sh.name.lower() == 'title': return sh.text_frame.text.strip()
    for sh in slide.shapes:
        tx = sh.text_frame.text.strip() if sh.has_text_frame else ''
        if len(tx) > 2 and not re.match(r'^\d+\s*/\s*\d+$', tx) and not any(r.font.name == 'Courier New' for p in sh.text_frame.paragraphs for r in p.runs):
            return tx.split('\n')[0]
    return ''
def has_visual(slide):
    for sh in slide.shapes:
        if sh.shape_type in (T.PICTURE, T.CHART, T.TABLE, T.GROUP): return True
        if sh.has_text_frame and sh.name != 'chip' and any(r.font.name == 'Courier New' for p in sh.text_frame.paragraphs for r in p.runs): return True
    return sum(1 for sh in slide.shapes if sh.shape_type == T.LINE or 'Connector' in sh.name) >= 2

prs = Presentation(deck); n = len(prs.slides)
R = {k: {'fail': [], 'checked': 0} for k in ['title-words','visual-present','notes-words','notes-labels','no-prompts','code-parses','no-lambda','code-in-page']}
blocks = []
for i, s in enumerate(prs.slides, 1):
    t = title_of(s); special = (i == 1 or i == n or bool(SPECIAL.match(t)))
    notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ''
    nw = len(notes.split())
    if not special:
        R['title-words']['checked'] += 1
        if len(t.split()) < 4: R['title-words']['fail'].append((i, t[:50]))
        R['visual-present']['checked'] += 1
        if not has_visual(s): R['visual-present']['fail'].append((i, t[:50]))
    R['notes-words']['checked'] += 1
    lo, hi = (30, 140) if special else (60, 140)
    if not (lo <= nw <= hi): R['notes-words']['fail'].append((i, nw))
    R['notes-labels']['checked'] += 1
    if LABEL.search(notes): R['notes-labels']['fail'].append((i, 'label prefix'))
    for sh in s.shapes:
        if sh.has_text_frame and sh.name == 'chip' and sh.text_frame.text.strip() in ('>>>', '>>'):
            R['no-prompts']['checked'] += 1; R['no-prompts']['fail'].append((i, 'decorative prompt chip'))
    for sh in frames(s):
        if sh.name == 'chip': continue
        code = sh.text_frame.text
        blocks.append((i, code))
        R['no-prompts']['checked'] += 1
        if PROMPT.search(code): R['no-prompts']['fail'].append((i, 'prompt marker in code frame'))
        R['code-parses']['checked'] += 1
        try: ast.parse(code)
        except SyntaxError: R['code-parses']['fail'].append((i, 'does not parse as shown'))
        R['no-lambda']['checked'] += 1
        if 'lambda' not in taught and LAMBDA.search(code): R['no-lambda']['fail'].append((i, 'lambda in slide code'))
pagetxt = None
if page:
    raw = open(page, encoding='utf-8').read()
    pagetxt = html.unescape(raw).replace('\\n', '\n').replace('\\"', '"')
    def norm(x): return re.sub(r'\s+', ' ', x.replace('\\', '')).strip()
    P = norm(pagetxt)
    for i, code in blocks:
        lines = [PROMPT.sub('', l, count=1).rstrip() if PROMPT.match(l) else l.rstrip() for l in code.split('\n')]
        R['code-in-page']['checked'] += 1
        probe = norm(lines[0]) if lines else ''
        if not probe or probe not in P: R['code-in-page']['fail'].append((i, probe[:50]))
    pl = len(LAMBDA.findall(pagetxt)) if 'lambda' not in taught else 0
    pp = len(re.findall(r'^\s*(>>>|\.\.\.)', pagetxt, re.M))
    R['no-lambda']['page_occurrences'] = pl; R['no-prompts']['page_prompt_lines'] = pp
else: R['code-in-page']['note'] = 'no page given'
if inputs: R['generator-inputs'] = generator_inputs(inputs)
if vrepo: R['version-gate'] = version_gate(vrepo, vbase)

# ---- 3.0.0: the handed rulings (MR7 to MR18) ----
from pptx.util import Emu
STOP = set('I A OK ALL NONE AND OR NOT THE TO OF IN ON IS IT IF NO YES TRUE FALSE READ SAY ASK NOTE TIP STORY GOAL'.split())
ABBR_RE = re.compile(r'\b[A-Z][A-Z0-9]{1,5}\b')
LICENCE = re.compile(r'\bCC[ -]BY(-[A-Z]{2})*( \d\.\d)?|\bCC0\b|\bGNU [A-Z]+')
def family(a, known):
    """A numbered member of a listed family (BIP143 of BIP) is read as the family; SHA of SHA-256 likewise."""
    if not known or a in known: return a
    b = re.sub(r'\d+$', '', a)
    if b in known: return b
    for k in known:
        if k.startswith(a + '-') or k.startswith(a + ' '): return k
    return a
PRESENTER = re.compile(r'(^|[.!?]\s+)(ask|pause|read aloud|point (at|to)|invite|tell the class|show the class|let (the )?students|have (the )?students)\b', re.I)
THINK = re.compile(r'\b(think of|imagine)\b', re.I)
ANALOGY = re.compile(r"\b(is|are|works|acts) (just |much )?like an? |\bthink of (it|them|this) as\b|\bjust as an? |\banalog(y|ies)\b", re.I)
STORYLABEL = re.compile(r'^\s*(who|what|where|when|why|how)\s*:', re.I | re.M)
MODULE = re.compile(r"\b(?:the|a)\s+([a-z][a-z0-9_]{2,})\s+module\b|\bpip install\s+([a-z][a-z0-9_.-]*)", re.I)
MODSTOP = set('third party third-party standard built-in builtin same chapter whole python new own other this that'.split())
IMPORT = re.compile(r'^\s*(?:from\s+([a-zA-Z_][\w.]*)\s+import|import\s+([a-zA-Z_][\w.]*(?:\s*,\s*[a-zA-Z_][\w.]*)*))', re.M)
for k in ['first-use-full','code-slide-goal','notes-reader','story-no-labels','no-analogy','story-picture','module-example']: R[k] = {'fail': [], 'checked': 0}
def texts_of(slide):
    return [sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.strip() and not any(r.font.name == 'Courier New' for p in sh.text_frame.paragraphs for r in p.runs)]
def title_shape(slide):
    t = title_of(slide)
    for sh in texts_of(slide):
        if sh.text_frame.text.strip().split('\n')[0] == t: return sh
    return None
codewords = set(); imported = set(); deck_text = []
pageD = pageQ = None; ABBR_LIST = {}
if page:
    def blk(i):
        m = re.search(r'<script[^>]*id="%s"[^>]*>(.*?)</script>' % i, raw, re.S)
        try: return json.loads(m.group(1)) if m else None
        except ValueError: return None
    pageD, pageQ = blk('data'), blk('quiz')
    m = re.search(r'const ABBR\s*=\s*(\[.*?\]);\n', raw, re.S)
    if m:
        try: ABBR_LIST = {r[0]: r[1] for r in json.loads(m.group(1))}
        except ValueError: ABBR_LIST = {}
for i, code in blocks:
    codewords |= set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', code))
    for a, b in IMPORT.findall(code): imported |= {x.strip().split('.')[0] for x in (a or b).split(',') if x.strip()}
if pageD and isinstance(pageD.get('chaptercode'), dict):
    for ex in pageD['chaptercode'].get('examples', []):
        for a, b in IMPORT.findall(ex.get('code', '')): imported |= {x.strip().split('.')[0] for x in (a or b).split(',') if x.strip()}
alldeck = '\n'.join(sh.text_frame.text for sl in prs.slides for sh in texts_of(sl)) + '\n'.join(sl.notes_slide.notes_text_frame.text for sl in prs.slides if sl.has_notes_slide)
BRACKETED = set(re.findall(r'\(([A-Z][A-Z0-9]{1,5})[\s)]', LICENCE.sub('', alldeck + (json.dumps(pageD.get('lecture', '')) if pageD else ''))))
def is_abbr(a): return a in ABBR_LIST or a in BRACKETED or any(k.startswith(a + '-') for k in ABBR_LIST)
seen = set()
for i, s in enumerate(prs.slides, 1):
    t = title_of(s); notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ''
    shapes_text = [sh.text_frame.text for sh in texts_of(s)]
    slide_text = '\n'.join(shapes_text); deck_text.append(slide_text + '\n' + notes)
    # first-use-full: in slide order, slide text then notes; the first occurrence must follow its full name or sit in brackets after it
    for part in (LICENCE.sub('', slide_text), LICENCE.sub('', notes)):
        for m in ABBR_RE.finditer(part):
            a = family(m.group(0), ABBR_LIST)
            if a in seen or a in STOP or a in codewords or not is_abbr(a): continue
            seen.add(a); R['first-use-full']['checked'] += 1
            before = part[max(0, m.start() - 90):m.start()]
            full = ABBR_LIST.get(a) or next((v for k, v in ABBR_LIST.items() if k.startswith(a + '-')), None)
            inbrackets = part[max(0, m.start() - 1):m.start()] == '('
            if not (inbrackets or (full and full.lower() in before.lower())): R['first-use-full']['fail'].append((i, a))
    # code-slide-goal
    if any(True for _ in frames(s)):
        R['code-slide-goal']['checked'] += 1
        ts = title_shape(s); goal = any(x.strip().lower().startswith('goal:') for x in shapes_text)
        if not goal and ts is not None:
            for sh in texts_of(s):
                if sh is ts or sh.top is None or ts.top is None: continue
                if ts.top < sh.top <= ts.top + ts.height + Emu(914400 * 0.9) and 3 <= len(sh.text_frame.text.split()) <= 25: goal = True; break
        balloon = any(x.strip().lower().startswith('first') for x in shapes_text)
        if not (goal and balloon): R['code-slide-goal']['fail'].append((i, ('no goal line ' if not goal else '') + ('no meaning balloon' if not balloon else '')))
    # notes-reader
    R['notes-reader']['checked'] += 1
    if PRESENTER.search(notes) or THINK.search(notes): R['notes-reader']['fail'].append((i, (PRESENTER.search(notes) or THINK.search(notes)).group(0).strip()[:30]))
    # no-analogy (slide text and notes)
    R['no-analogy']['checked'] += 1
    m = ANALOGY.search(slide_text + '\n' + notes)
    if m: R['no-analogy']['fail'].append((i, m.group(0).strip()))
    # stories
    if t.lower().startswith('story') or any('story' in sh.name.lower() for sh in s.shapes):
        R['story-no-labels']['checked'] += 1
        if STORYLABEL.search(slide_text) or STORYLABEL.search(notes): R['story-no-labels']['fail'].append((i, 'label-led line'))
        R['story-picture']['checked'] += 1
        pic = any(sh.shape_type == T.PICTURE for sh in s.shapes) or any(sh.shape_type == T.PLACEHOLDER and getattr(sh, 'image', None) for sh in s.shapes)
        credit = any(sh.name.lower().startswith('credit') or re.search(r'\b(photo|image|picture)\b.*?:|cc by|public domain|wikimedia|courtesy', sh.text_frame.text, re.I) for sh in texts_of(s))
        if not (pic and credit): R['story-picture']['fail'].append((i, ('no picture ' if not pic else '') + ('no credit' if not credit else '')))
# module-example: a module the deck names has an example (imported in a code frame or a slide-code example), or a slide says a stand-in runs
alltext = '\n'.join(deck_text)
named = set()
for a, b in MODULE.findall(alltext):
    x = (a or b).lower().split('.')[0].replace('-', '_')
    if x and x not in MODSTOP: named.add(x)
for x in sorted(named):
    R['module-example']['checked'] += 1
    if x not in {y.lower() for y in imported} and not re.search(r'\b%s\b[^\n]{0,120}stand-in|stand-in[^\n]{0,120}\b%s\b' % (re.escape(x), re.escape(x)), alltext, re.I):
        R['module-example']['fail'].append((0, x))
if page:
    for k in ['abbrev-item','slide-source-match','slide-code-apart','exam-answers-open','exam-no-metadata']: R[k] = {'fail': [], 'checked': 0}
    lect = json.dumps(pageD.get('lecture', '')) if pageD else ''
    used = {family(a, ABBR_LIST) for a in ABBR_RE.findall(LICENCE.sub('', lect)) if a not in STOP and a not in codewords and is_abbr(a)}
    R['abbrev-item']['checked'] = max(1, len(used))
    if not ABBR_LIST: R['abbrev-item']['fail'] += [(0, 'no Abbreviations item: ' + a) for a in sorted(used)] or ([] if not used else [])
    else: R['abbrev-item']['fail'] += [(0, a) for a in sorted(used) if not (a in ABBR_LIST or any(k.startswith(a + '-') for k in ABBR_LIST))]
    ex = pageD['chaptercode'].get('examples', []) if pageD and isinstance(pageD.get('chaptercode'), dict) else []
    def nz(x): return re.sub(r'\s+', ' ', x).strip()
    pagecodes = [nz(e.get('code', '')) for e in sorted(ex, key=lambda e: e.get('order', 0))]
    last = -1
    for i, code in blocks:
        R['slide-source-match']['checked'] += 1
        c = nz(code); hit = [j for j, pc in enumerate(pagecodes) if c and (c == pc or c in pc)]
        if not hit: R['slide-source-match']['fail'].append((i, 'not in the Slide source code item'))
        elif hit[0] < last: R['slide-source-match']['fail'].append((i, 'out of slide order'))
        else: last = hit[0]
    concept = pageD.get('examples') or [] if pageD else []
    R['slide-code-apart']['checked'] = max(1, len(concept))
    for e in concept:
        code = nz(e.get('code', '') if isinstance(e, dict) else str(e))
        if code and any(code == pc for pc in pagecodes): R['slide-code-apart']['fail'].append((0, 'a concept example repeats slide code: ' + code[:40]))
    R['exam-answers-open']['checked'] = 1
    if 'data-xeact="review"' not in raw: R['exam-answers-open']['fail'].append((0, 'a finished exam has no way to open its answers'))
    META = re.compile(r'\b(practice (questions?|section)|edition change|errata|working vocabulary)\b', re.I)
    qs = pageQ if isinstance(pageQ, list) else []
    R['exam-no-metadata']['checked'] = max(1, len(qs))
    for q in qs:
        if META.search(json.dumps(q)): R['exam-no-metadata']['fail'].append((0, q.get('q', '')[:50] if isinstance(q, dict) else ''))
    m = re.search(r'XMETAIDS\s*=\s*new Set\((\[.*?\])\)', raw, re.S)
    excluded = set(re.findall(r"['\"]([^'\"]+)['\"]", m.group(1))) if m else set()
    for node in (pageD.get('nodes') or []) if pageD else []:
        if isinstance(node, dict) and META.search(str(node.get('label', ''))) and node.get('id') not in excluded:
            R['exam-no-metadata']['fail'].append((0, 'node asked about: ' + str(node.get('label'))[:40]))
res = {'deck': deck, 'page': page, 'slides': n, 'code_frames': len(blocks), 'checks': {}}
for k, v in R.items():
    res['checks'][k] = {'checked': v['checked'], 'failed': len(v['fail']), 'first_failures': v['fail'][:5], **{x: v[x] for x in v if x not in ('fail', 'checked')}}
print(f"{deck.split('/')[-1]}  slides {n}  code frames {len(blocks)}")
for k, v in res['checks'].items():
    extra = ' '.join(f'{x}={y}' for x, y in v.items() if x not in ('checked','failed','first_failures'))
    print(f"  {k:15} {'PASS' if v['failed']==0 and not any(isinstance(y,int) and y>0 for x,y in v.items() if x in ('page_occurrences','page_prompt_lines')) else 'FAIL'}  failed {v['failed']}/{v['checked']} {extra}")
if out: json.dump(res, open(out, 'w'), indent=1)

if reading_out:
    import rdflib
    vk = lambda p: [int(x) for x in re.findall(r'_v(\d+)_(\d+)_(\d+)', p)[-1]]
    A = rdflib.Graph(); A.parse(max(glob.glob(os.path.join(PKG, '01-ontologies', 'cme_abox_v*.ttl')), key=vk))
    CM = rdflib.Namespace('http://example.org/cme#')
    lines = ['@prefix cme: <http://example.org/cme#> .', '@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .', '@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .']
    def value_of(cond, chk):
        v = res['checks'][chk]; lo = A.value(cond, CM.thresholdMin); hi = A.value(cond, CM.thresholdMax)
        if chk == 'title-words': return min([len(title_of(sl).split()) for j, sl in enumerate(prs.slides, 1) if not (j == 1 or j == n or SPECIAL.match(title_of(sl)))] or [int(lo)])
        if chk == 'notes-words':
            bad = [x[1] for x in R['notes-words']['fail']]; return bad[0] if bad else int(lo)
        extra = sum(y for x, y in v.items() if x in ('page_occurrences', 'page_prompt_lines') and isinstance(y, int))
        if lo is not None and int(lo) > 0: return int(lo) - 1 if v['failed'] + extra else int(lo)   # a per-item minimum (one visual per slide): a failing item is below it
        return v['failed'] + extra
    for kind, src in (('Deck', deck), ('Page', page)):
        if kind == 'Page' and not page: continue
        fid = []; body = []
        for r in A.subjects(CM.rulingAppliesTo, CM[kind]):
            for cond in A.objects(r, CM.hasCondition):
                if (cond, CM.hasTestKind, CM.Automatic) not in A or (cond, CM.checkBuilt, rdflib.Literal(True)) not in A or A.value(cond, CM.checkTool) is not None or A.value(cond, CM.conditionReplacedBy) is not None: continue
                chk = str(A.value(cond, CM.checkId))
                if chk not in res['checks']: continue
                cid = str(cond).split('#')[1]; f = 'F_%s_%s' % (kind, cid); fid.append('cme:' + f)
                v = res['checks'][chk]; place = '; '.join('slide %s: %s' % x if x[0] else str(x[1]) for x in v['first_failures'])[:200].replace('"', "'")
                if A.value(cond, CM.thresholdMin) is None and A.value(cond, CM.thresholdMax) is None:
                    body.append('cme:%s a cme:ConditionFinding ; cme:findingFor cme:%s ; cme:findingVerdict cme:Verdict_%s ; cme:findingPlace "%s" .' % (f, cid, 'Breached' if v['failed'] else 'Holds', place))
                else:
                    body.append('cme:%s a cme:ConditionFinding ; cme:findingFor cme:%s ; cme:foundValue "%s"^^xsd:decimal ; cme:findingPlace "%s" .' % (f, cid, value_of(cond, chk), place))
        lines.append('cme:Reading_%s a cme:MaterialReading ; rdfs:label "material check 3.0.0 reading of %s"@en ; cme:readsMaterialKind cme:%s%s .' % (kind, os.path.basename(src).replace('"', ''), kind, (' ; cme:hasConditionFinding ' + ' , '.join(sorted(fid))) if fid else ''))
        lines += sorted(body)
    open(reading_out, 'w').write('\n'.join(lines) + '\n')
failed = [k for k, v in res['checks'].items() if v['failed'] or any(isinstance(y, int) and y > 0 for x, y in v.items() if x in ('page_occurrences', 'page_prompt_lines'))]
sys.exit(1 if failed else 0)
