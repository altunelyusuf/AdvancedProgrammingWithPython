#!/usr/bin/env python3
"""deck_rewrite 1.0.0 (Lineage 16, 2026-12-01): one generic writer of the next version of a SEN0414 chapter deck.

  deck_rewrite_v1_0_0.py lead   CHAPTER [CHAPTER ...]    take the lead word (First, Next or Then) off every numbered balloon of the newest deck of each chapter
  deck_rewrite_v1_0_0.py credit CHAPTER SLIDE FILE       replace the text of the shape named credit on one slide with the text held in FILE

A chapter is its number (1..25). The newest deck of the chapter is read from 03-materials/chNN, and the next patch version is written beside it; the
older version stays. The lead word is the first run of a balloon and the sentence is the next run: the first run is dropped and the sentence starts with
a capital letter, with its run formatting kept. Nothing else in the deck is touched (code, result balloons, titles, notes, pictures, slide count).
The result is compared with the older deck by deck_gap_measure_v1_0_0.py compare. Run from the repository root."""
import builtins, glob, keyword, os, re, sys
from pptx import Presentation

SV = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.pptx", f)[0]))
LEAD = re.compile(r"^\s*(First|Next|Then),\s*$")


ENGLISH = {"and", "or", "not", "is", "in", "as", "all", "values", "copy", "count", "index", "key", "root", "main", "case", "match", "input", "range",
           "set", "sum", "sort", "read", "write", "load", "raise", "check", "format", "filter", "map", "max", "min", "hash", "id", "type", "iter", "next"}
NAMES = {"append", "extend", "pop", "get", "keys", "items", "insert", "remove", "setdefault", "most_common", "dumps", "loads", "randint", "choice",
         "shuffle", "pprint", "sep", "x", "i", "f", "ctr", "cfg", "nums", "spam", "pear", "pet", "split", "join", "strip"}
CODE = (set(keyword.kwlist) | set(dir(builtins)) | NAMES) - ENGLISH


def code_like(word):
    """A first word that names code (a call, an operator, a keyword, a builtin or a variable) keeps its letter case, so a name is never altered."""
    bare = word.rstrip(",:;.")
    return (not bare.isalpha()) or bare in CODE


def newest(n):
    return sorted(glob.glob(f"03-materials/ch{n:02d}/*.pptx"), key=SV)[-1]


def next_name(path):
    a, b, c = SV(path)
    return re.sub(r"_v\d+_\d+_\d+\.pptx$", f"_v{a}_{b}_{c + 1}.pptx", path)


def strip_lead(shape):
    paras = shape.text_frame.paragraphs
    runs = paras[0].runs
    if len(runs) < 2 or not LEAD.match(runs[0].text):
        return False
    runs[0]._r.getparent().remove(runs[0]._r)
    r = paras[0].runs[0]
    if not code_like(r.text.split(" ")[0]):
        r.text = r.text[:1].upper() + r.text[1:]
    return True


def lead(chapters):
    for n in chapters:
        src = newest(n); dst = next_name(src)
        p = Presentation(src); k = 0
        for s in p.slides:
            for x in s.shapes:
                if x.name == "balloon" and x.has_text_frame and strip_lead(x):
                    k += 1
        p.save(dst)
        print(f"ch{n:02d} {os.path.basename(src)} -> {os.path.basename(dst)}  lead words taken off: {k}")


def credit(n, slide, textfile):
    src = newest(n); dst = next_name(src)
    p = Presentation(src); text = open(textfile).read().strip()
    shapes = [x for x in p.slides[slide - 1].shapes if x.name == "credit" and x.has_text_frame]
    if len(shapes) != 1:
        sys.exit(f"slide {slide} holds {len(shapes)} credit shapes; expected one")
    runs = shapes[0].text_frame.paragraphs[0].runs
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    p.save(dst)
    print(f"ch{n:02d} {os.path.basename(src)} -> {os.path.basename(dst)}  credit of slide {slide} replaced")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "lead":
        lead([int(x) for x in a[1:]])
    elif len(a) == 4 and a[0] == "credit":
        credit(int(a[1]), int(a[2]), a[3])
    else:
        sys.exit(__doc__)
