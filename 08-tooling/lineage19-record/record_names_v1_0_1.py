#!/usr/bin/env python3
"""record_names 1.0.1 (Lineage 19, 2026-12-01; 1.0.1 judges a changed line whose only difference is its closing ; or . as unchanged): measures and repairs what the SEN0414 materials record says about files that do not exist.

  record_names_v1_0_1.py count          paths named by the record's statements that do not exist, per kind, and chapters with a document file and no document entry
  record_names_v1_0_1.py list           one line per missing path or missing entry
  record_names_v1_0_1.py write KIND     write the next minor version of the record (KIND = retired | sources | documents); older versions stay
  record_names_v1_0_1.py diff OLD NEW   count changed lines of NEW against OLD that are not one of the statements this tool changes or the record's own version statements

retired   an entry whose fileInPart names a file that does not exist and which a newer entry replaces (dcterms:replaces): the file statement is removed and
          renewalStatus says the entry was renewed and its file retired.
sources   a dcterms:source statement that names a path that does not exist: that path is removed from it; a statement left empty is removed.
documents a chapter whose document file exists and has no Doc_ChNN entry: the entry is added (title from the document, format, fileInPart of the newest document).
Run from the repository root."""
import glob, os, re, sys, zipfile

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.", f)[-1]))
REC = lambda: sorted(glob.glob("03-materials/sen0414_materials_v*.ttl"), key=SV)[-1]
PATH = re.compile(r'(?<![\w/])((?:0\d-[a-z]+|03-materials)/[\w./-]+\.\w+)')
BLOCK = re.compile(r"^sen0414:\S+ a [^\n]*(?:\n[ \t]+[^\n]*)*", re.M)


def body(t):
    return "\n".join(l for l in t.splitlines() if not l.lstrip().startswith("rdfs:comment"))


def missing(t):
    return sorted(p for p in set(PATH.findall(body(t))) if not os.path.exists(p))


def doc_gaps(t):
    return [n for n in range(1, 26) if glob.glob(f"03-materials/ch{n:02d}/rdodi/sen0414_ch{n:02d}_document_v*.docx") and f"sen0414:Doc_Ch{n:02d} " not in t]


def retired_blocks(t):
    out = []
    for m in BLOCK.finditer(t):
        b = m.group(0); f = re.search(r'cme:fileInPart "([^"]+)"', b)
        name = b.split()[0]
        if f and not os.path.exists(f.group(1)) and re.search(r"dcterms:replaces %s\b" % re.escape(name), t):
            out.append(m)
    return out


def count(t):
    ms = missing(t); ret = [p for m in retired_blocks(t) for p in [re.search(r'cme:fileInPart "([^"]+)"', m.group(0)).group(1)]]
    src = [p for p in ms if p not in ret]
    print(f"retired: missing file statements={len(ret)}")
    print(f"sources: missing paths={len(src)}")
    print(f"documents: chapters with a document file and no entry={len(doc_gaps(t))}")
    ents = [b.group(0).split()[0] for b in BLOCK.finditer(t) if any(not os.path.exists(x) for x in PATH.findall(body(b.group(0))))]
    print(f"TOTAL false_statements={len(ms) + len(doc_gaps(t))} entries_affected={len(ents) + len(doc_gaps(t))}")


def listing(t):
    for p in missing(t): print("missing path", p)
    for n in doc_gaps(t): print(f"no document entry for chapter {n}")


def write(kind):
    old = REC(); t = open(old).read(); a, b, c = SV(old); new = f"03-materials/sen0414_materials_v{a}_{b + 1}_0.ttl"; done = []
    if kind == "retired":
        for m in reversed(retired_blocks(t)):
            blk = m.group(0)
            nb = re.sub(r'\n?[ \t]*cme:fileInPart "[^"]+" ;', "", blk, count=1)
            nb = re.sub(r'awaiting renewal against the 3rd edition by the SEN0414 slide lineage', "renewed in the 3rd edition (the deck that replaces it names this entry); its file was retired from the repository", nb, count=1)
            nb = nb.replace('presentationml.presentation" ;  cme:renewalStatus', 'presentationml.presentation" ;\n    cme:renewalStatus')
            t = t[:m.start()] + nb + t[m.end():]; done.append(blk.split()[0])
    elif kind == "sources":
        for m in reversed(list(BLOCK.finditer(t))):
            blk = m.group(0); s = re.search(r'dcterms:source "([^"]+)"', blk)
            if not s: continue
            parts = [x.strip() for x in s.group(1).split(";")]; keep = [x for x in parts if not (PATH.fullmatch(x.split(" (")[0]) and not os.path.exists(x.split(" (")[0]))]
            if keep == parts: continue
            if keep: nb = blk.replace(s.group(0), 'dcterms:source "%s"' % "; ".join(keep), 1)
            else: nb = re.sub(r'\s*;?\s*dcterms:source "[^"]+"', "", blk, count=1)
            if not nb.rstrip().endswith("."): nb = nb.rstrip() + " ."
            t = t[:m.start()] + nb + t[m.end():]; done.append(blk.split()[0])
    elif kind == "documents":
        for n in doc_gaps(t):
            d = sorted(glob.glob(f"03-materials/ch{n:02d}/rdodi/sen0414_ch{n:02d}_document_v*.docx"), key=SV)[-1]
            x = zipfile.ZipFile(d).read("word/document.xml").decode(); txt = [s.strip() for s in re.findall(r"<w:t[^>]*>([^<]*)</w:t>", x) if s.strip()][0]
            entry = (f'sen0414:Doc_Ch{n:02d} a schema:LearningResource ; dcterms:title "{txt} - RDODI document for chapter {n}" ;\n'
                     f'    dcterms:format "application/vnd.openxmlformats-officedocument.wordprocessingml.document" ;\n    cme:fileInPart "{d}" .\n')
            anchor = re.search(r"^sen0414:Page_Ch%02d a " % n, t, re.M)
            t = t[:anchor.start()] + entry + t[anchor.start():]; done.append(f"Doc_Ch{n:02d}")
    v_old, v_new = f"{a}.{b}.{c}", f"{a}.{b + 1}.0"
    t = t.replace(f'owl:versionInfo "{v_old}"', f'owl:versionInfo "{v_new}"', 1).replace(f"materials/{v_old}>", f"materials/{v_new}>", 1)
    t = re.sub(r"owl:priorVersion <http://example.org/sen0414/materials/[\d.]+>", f"owl:priorVersion <http://example.org/sen0414/materials/{v_old}>", t, count=1)
    t = t.replace(f'dcterms:identifier "sen0414_materials_v{a}_{b}_{c}"', f'dcterms:identifier "sen0414_materials_v{a}_{b + 1}_0"', 1)
    what = {"retired": "the file statement of the retired first-edition deck entries is removed and their renewal status says so", "sources": "a source statement no longer names a file that does not exist", "documents": "a document entry is added for a chapter whose document file exists"}[kind]
    t = t.replace('rdfs:comment "', f'rdfs:comment "{v_new} (Lineage19, {kind}) {what}: {", ".join(done)}. ', 1)
    open(new, "w").write(t); print("wrote", new, done)


def diff(o, nw):
    import difflib
    a, b = open(o).read().splitlines(), open(nw).read().splitlines(); other = 0
    norm = lambda x: re.sub(r"\s*[;.]\s*$", "", re.sub(r'\s*;?\s*dcterms:source "[^"]*"', "", x)).strip()
    removed = {norm(x) for x in a if x not in set(b)}; added = {norm(x) for x in b if x not in set(a)}
    for l in difflib.unified_diff(a, b, lineterm="", n=0):
        if l[:1] not in "+-" or l[:3] in ("+++", "---"): continue
        s = l[1:]
        ok = any(k in s for k in ("cme:fileInPart", "dcterms:source", "cme:renewalStatus", "owl:versionInfo", "dcterms:identifier", "Doc_Ch", "dcterms:title", "dcterms:format")) or s.lstrip().startswith(("rdfs:comment", "<http://example.org/sen0414/materials")) or not s.strip() or s.strip() in (".",) or "owl:versionIRI" in s
        if not ok and l[0] == "+" and norm(s) in removed: ok = True
        if not ok and l[0] == "-" and norm(s) in added: ok = True
        if not ok: other += 1; print("OTHER", l[:140])
    print("other_changed_lines =", other); return other


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["count"]: count(open(REC()).read())
    elif a == ["list"]: listing(open(REC()).read())
    elif len(a) == 2 and a[0] == "write" and a[1] in ("retired", "sources", "documents"): write(a[1])
    elif len(a) == 3 and a[0] == "diff": sys.exit(1 if diff(a[1], a[2]) else 0)
    else: sys.exit(__doc__)
