#!/usr/bin/env python3
"""abox_meta_free_make 1.0.0 (Lineage15, story ST15_Sources_Clean, 2026-12-01): one generic maker, for any chapter. Writes the next patch version of the chapter's newest domain A-box without the example individuals (X_<Class> and IO_<Class>, and the link between them) of the classes that describe the book and not the subject (page_meta_clean META and EXTRA: practice questions, practice programs, working vocabulary, edition changes, corrections). The classes themselves stay in the T-Box and the sections stay in the document; only the generation fields the page builder reads from the A-box are no longer produced, so a page build needs no post-build clean-up. Every other statement is kept character for character; the result is checked by parsing both files: the triples lost are exactly those of the removed individuals, and no kept triple points at one. Output: the next version file beside the source (only with --write; refuses to overwrite). Usage: abox_meta_free_make_v1_0_0.py NN [--write]"""
import datetime, glob, os, re, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(R, "08-tooling"))
import page_meta_clean_v1_0_0 as M
import rdflib
nn = sys.argv[1]; ch = "ch" + nn
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.ttl", p)[0]]
src = sorted(glob.glob(f"{R}/03-materials/{ch}/rdodi/sen0414_{ch}_domain_abox_v*.ttl"), key=sv)[-1]
v = sv(src); nv = (v[0], v[1], v[2] + 1); dst = src.replace("_v%d_%d_%d.ttl" % tuple(v), "_v%d_%d_%d.ttl" % nv)
text = open(src, encoding="utf-8").read()
names = {c for c in M.META} | {c for (cc, c) in M.EXTRA if cc == ch}
CH = rdflib.Namespace(f"http://example.org/sen0414/{ch}#")
g0 = rdflib.Graph(); g0.parse(src)
gone = {CH["X_" + c] for c in names} | {CH["IO_" + c] for c in names}
gone = {s for s in gone if (s, None, None) in g0}
# statements: a statement ends on a line that ends with ' .'; its subject is the first token
out, blk, removed = [], [], 0
def flush():
    global removed
    if not blk: return
    subj = blk[0].split(None, 1)[0] if blk[0].strip() and not blk[0].startswith(("@", "#", "<")) else None
    if subj and subj.startswith("chx:") and CH[subj[4:]] in gone: removed += 1
    else: out.extend(blk)
    blk.clear()
for line in text.split("\n"):
    blk.append(line)
    if line.rstrip().endswith(" .") or not line.strip(): flush()
flush()
new = "\n".join(out)
today = datetime.date.today().isoformat(); o, n = "%d.%d.%d" % tuple(v), "%d.%d.%d" % nv
new = new.replace('owl:versionInfo "%s"' % o, 'owl:versionInfo "%s"' % n).replace("/abox/%s>" % o, "/abox/%s>" % n)
new = new.replace("sen0414_%s_abox_v%s" % (ch, o.replace(".", "_")), "sen0414_%s_abox_v%s" % (ch, n.replace(".", "_")))
new = re.sub(r'dcterms:modified "[0-9-]+"\^\^xsd:date', 'dcterms:modified "%s"^^xsd:date' % today, new, count=1)
g1 = rdflib.Graph(); g1.parse(data=new, format="turtle")
lost = {t for t in g0 if t not in g1 and t[0] != rdflib.URIRef(f"http://example.org/sen0414/{ch}/abox")}
assert all(t[0] in gone for t in lost), "a triple outside the removed individuals was lost"
assert not any(o_ in gone for s, p, o_ in g1), "a kept triple points at a removed individual"
print(ch, os.path.basename(src), "->", os.path.basename(dst), "individuals removed", len(gone), "statements", removed, "triples lost", len(lost))
if "--write" in sys.argv:
    if os.path.exists(dst): sys.exit("refusing to overwrite " + dst)
    open(dst, "w", encoding="utf-8").write(new)
