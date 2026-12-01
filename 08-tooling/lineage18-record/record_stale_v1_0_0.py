#!/usr/bin/env python3
"""record_stale 1.0.0 (Lineage 18, 2026-12-01): measures and repairs the file named by the deck, page and document entries of the SEN0414
materials record (03-materials/sen0414_materials_v*.ttl) against the newest file of that kind of each chapter 1..25.

  record_stale_v1_0_0.py count            per kind: entries, stale entries (named file older than the newest of its kind)
  record_stale_v1_0_0.py list             one line per entry: chapter, kind, file named, newest file, ok/STALE
  record_stale_v1_0_0.py write KIND       write the next minor version of the record (KIND = decks | pages | documents); older versions stay
  record_stale_v1_0_0.py diff OLD NEW     count the changed lines of NEW against OLD that are neither a named-file line, a page title version
                                          or a document source of the entries nor the record's own version statements and comment

What changes in an entry: its cme:fileInPart; for a page also the version in its dcterms:title (it states the version of the named file);
for a document also the version in its dcterms:source where the newer file's .ttl exists (the document is generated from it).
Run from the repository root."""
import glob, os, re, sys

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.", f)[-1]))
REC = lambda: sorted(glob.glob("03-materials/sen0414_materials_v*.ttl"), key=SV)[-1]
KINDS = {
    "decks": ("Deck_Ch%02d_3e", "03-materials/ch%02d/SEN0414_Ch%02d_*_3e_v*.pptx"),
    "pages": ("Page_Ch%02d", "03-materials/ch%02d/page/sen0414_ch%02d_page_v*.html"),
    "documents": ("Doc_Ch%02d", "03-materials/ch%02d/rdodi/sen0414_ch%02d_document_v*.docx"),
}
CHAPTERS = range(1, 26)


def newest(kind, n):
    fs = sorted(glob.glob(KINDS[kind][1] % (n, n) if kind != "decks" else KINDS[kind][1] % (n, n)), key=SV)
    return fs[-1] if fs else None


def entry(text, kind, n):
    name = KINDS[kind][0] % n
    return re.search(r"^sen0414:%s a [^\n]*(?:\n[ \t]+[^\n]*)*" % re.escape(name), text, re.M)


def named(text, kind, n):
    m = entry(text, kind, n)
    if not m:
        return None
    f = re.search(r'cme:fileInPart "([^"]+)"', m.group(0))
    return f.group(1) if f else None


def rows(text):
    out = []
    for kind in KINDS:
        for n in CHAPTERS:
            nm, want = named(text, kind, n), newest(kind, n)
            if nm is None:
                continue  # no entry for this chapter and kind: nothing is named, so nothing is stale (an absent entry is not added by this tool)
            out.append((n, kind, nm, want, nm == want))
    return out


def count(text):
    for kind in KINDS:
        r = [x for x in rows(text) if x[1] == kind]
        print(f"{kind}: entries={len(r)} stale={sum(1 for x in r if not x[4])}")
    r = rows(text)
    level = [n for n in CHAPTERS if all(x[4] for x in r if x[0] == n)]
    print(f"TOTAL entries={len(r)} stale={sum(1 for x in r if not x[4])} chapters_level={len(level)}")


def stem(f):
    return os.path.splitext(f)[0]


def write(kind):
    old = REC(); text = open(old).read()
    a, b, c = SV(old); new = f"03-materials/sen0414_materials_v{a}_{b + 1}_0.ttl"
    changed = []
    for n in CHAPTERS:
        m = entry(text, kind, n); want = newest(kind, n)
        if not m or not want or named(text, kind, n) == want:
            continue
        blk, old_f = m.group(0), named(text, kind, n)
        nb = blk.replace(old_f, want)
        if kind == "pages":
            v = re.search(r"_v(\d+)_(\d+)_\d+\.html$", want)
            nb = re.sub(r'(interactive page, version )[\d.]+', lambda mm: mm.group(1) + f"{v.group(1)}.{v.group(2)}", nb, 1)
        if kind == "documents" and os.path.exists(stem(want) + ".ttl"):
            nb = nb.replace(stem(old_f) + ".ttl", stem(want) + ".ttl")
        text = text.replace(blk, nb, 1); changed.append(n)
    v_old, v_new = f"{a}.{b}.{c}", f"{a}.{b + 1}.0"
    text = text.replace(f'owl:versionInfo "{v_old}"', f'owl:versionInfo "{v_new}"', 1)
    text = text.replace(f"materials/{v_old}>", f"materials/{v_new}>", 1)
    text = re.sub(r"owl:priorVersion <http://example.org/sen0414/materials/[\d.]+>", f"owl:priorVersion <http://example.org/sen0414/materials/{v_old}>", text, 1)
    text = text.replace(f'dcterms:identifier "sen0414_materials_v{a}_{b}_{c}"', f'dcterms:identifier "sen0414_materials_v{a}_{b + 1}_0"', 1)
    what = {"decks": "deck", "pages": "page", "documents": "document"}[kind]
    story = {"decks": "ST_L18_Record_Decks", "pages": "ST_L18_Record_Pages", "documents": "ST_L18_Record_Documents"}[kind]
    text = text.replace('rdfs:comment "', f'rdfs:comment "{v_new} (Lineage18, {story}) names the file of the newest {what} of chapters {", ".join(map(str, changed))} in its {what} entry (fileInPart)' + ("; the page entries state the version of that file in their title" if kind == "pages" else "; the document entries name the source .ttl of that file") * (kind != "decks") + '. ', 1) if kind != "decks" else text.replace('rdfs:comment "', f'rdfs:comment "{v_new} (Lineage18, {story}) names the file of the newest deck of chapters {", ".join(map(str, changed))} in its deck entry (fileInPart). ', 1)
    open(new, "w").write(text); print("wrote", new, "chapters", changed)


def diff(o, nw):
    a, b = open(o).read().splitlines(), open(nw).read().splitlines()
    import difflib
    other = 0
    for l in difflib.unified_diff(a, b, lineterm="", n=0):
        if l[:1] not in "+-" or l[:3] in ("+++", "---"):
            continue
        s = l[1:]
        ok = ("cme:fileInPart" in s or "interactive page, version" in s or "dcterms:source" in s or "owl:versionInfo" in s
              or "dcterms:identifier" in s or s.lstrip().startswith("rdfs:comment"))
        if not ok:
            other += 1; print("OTHER", l[:140])
    print("other_changed_lines =", other)
    return other


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["count"]:
        count(open(REC()).read())
    elif a == ["list"]:
        for n, k, nm, w, ok in rows(open(REC()).read()):
            print(f"ch{n:02d} {k:9} named {nm}  newest {w}  {'ok' if ok else 'STALE'}")
    elif len(a) == 2 and a[0] == "write" and a[1] in KINDS:
        write(a[1])
    elif len(a) == 3 and a[0] == "diff":
        sys.exit(1 if diff(a[1], a[2]) else 0)
    else:
        sys.exit(__doc__)
