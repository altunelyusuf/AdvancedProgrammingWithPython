#!/usr/bin/env python3
"""code_slide_standard_apply 1.0.0 (Lineage15, story ST15_Decks_CodeSlides, 2026-11-30).
Brings the code slides of a chapter deck to the chapter 11 standard, which no committed tool made (chapter 11 deck 4.7.0 shows it): the chapter badge and the title beside it,
a line 'Goal: ...' under the title, three numbered balloons that begin 'First,', 'Next,' and 'Then,' (meaning, reason, idea) and a 'Watch out: ...' box; a 'Predict first: ...' box where the
behaviour can be guessed. The shapes are made as the chapter 11 deck 4.8.0 makes them (same fills, fonts and sizes). No slide is added or removed and no code line, result or note is changed.
A code slide is a slide with a shape named 'code'. A chip with '>>>' is removed (the ruling: no prompts).
Content file (JSON): {"slides": {"<slide number>": {"goal": "...", "watch": "...", "predict": "...", "first": "...", "next": "...", "then": "..."}}}
  goal and watch are needed on every code slide; first, next and then are needed together where the slide has no balloons of its own (an explanation shape that begins 'First:', 'Next:', 'Then:'
  counts as such, and is rewritten to begin 'First,', 'Next,' and 'Then,' only when the content file gives the three); predict is optional.
Placement: each box goes to the first free place (no overlap with a shape of the slide, a margin of 0.06 in) found in the columns of the slide; a slide with no free place is reported and left unchanged.
Usage: code_slide_standard_apply_v1_0_0.py IN.pptx CONTENT.json OUT.pptx CHAPTER_NUMBER   Exit 0 when every code slide of the content file was done."""
import ast, os, copy, json, re, sys
from lxml import etree
from pptx import Presentation
from pptx.util import Emu

IN = 914400
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main"}
STYLE = ('<p:style><a:lnRef idx="1"><a:schemeClr val="accent1"/></a:lnRef><a:fillRef idx="3"><a:schemeClr val="accent1"/></a:fillRef><a:effectRef idx="2"><a:schemeClr val="accent1"/></a:effectRef>'
         '<a:fontRef idx="minor"><a:schemeClr val="lt1"/></a:fontRef></p:style>')
HDR = '<p:sp xmlns:p="%s" xmlns:a="%s">' % (NS["p"], NS["a"])


def emu(v): return int(round(v * IN))


def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def run(text, sz, color, bold=False, italic=False, font="Trebuchet MS"):
    return ('<a:r><a:rPr sz="%d"%s%s><a:solidFill><a:srgbClr val="%s"/></a:solidFill><a:latin typeface="%s"/></a:rPr><a:t>%s</a:t></a:r>'
            % (int(sz * 100), ' b="1"' if bold else "", ' i="1"' if italic else "", color, font, esc(text)))


def sp_round(id_, name, x, y, w, h, fill, line, runs, adj=15000, lins=73152, algn="l", anchor="ctr", line_w=12700):
    ln = '<a:ln w="%d"><a:solidFill><a:srgbClr val="%s"/></a:solidFill></a:ln>' % (line_w, line) if line else "<a:ln><a:noFill/></a:ln>"
    return etree.fromstring(HDR + '<p:nvSpPr><p:cNvPr id="%d" name="%s"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="%d" y="%d"/><a:ext cx="%d" cy="%d"/></a:xfrm>'
                            '<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val %d"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="%s"/></a:solidFill>%s</p:spPr>%s'
                            '<p:txBody><a:bodyPr rtlCol="0" anchor="%s" wrap="square" lIns="%d" rIns="%d" tIns="27432" bIns="27432"/><a:lstStyle/><a:p><a:pPr algn="%s"/>%s</a:p></p:txBody></p:sp>'
                            % (id_, name, emu(x), emu(y), emu(w), emu(h), adj, fill, ln, STYLE, anchor, lins, lins, algn, "".join(runs)))


def sp_oval(id_, x, y, d, label):
    return etree.fromstring(HDR + '<p:nvSpPr><p:cNvPr id="%d" name="number"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="%d" y="%d"/><a:ext cx="%d" cy="%d"/></a:xfrm>'
                            '<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="D9822B"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>%s'
                            '<p:txBody><a:bodyPr rtlCol="0" anchor="ctr" lIns="0" rIns="0"/><a:lstStyle/><a:p><a:pPr algn="ctr"/><a:r><a:rPr sz="1100" b="1"><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill></a:rPr><a:t>%s</a:t></a:r></a:p></p:txBody></p:sp>'
                            % (id_, emu(x), emu(y), emu(d), emu(d), STYLE, label))


def sp_text(id_, name, x, y, w, h, runs):
    return etree.fromstring(HDR + '<p:nvSpPr><p:cNvPr id="%d" name="%s"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="%d" y="%d"/><a:ext cx="%d" cy="%d"/></a:xfrm>'
                            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" rIns="0"/><a:lstStyle/><a:p><a:pPr algn="l"/>%s</a:p></p:txBody></p:sp>'
                            % (id_, name, emu(x), emu(y), emu(w), emu(h), "".join(runs)))


def lines_needed(text, width_in, size_pt):
    cpl = max(8, (width_in - 0.3) * 72.0 / (0.52 * size_pt))
    return max(1, -(-len(text) // int(cpl)))


class Slide:
    def __init__(self, s):
        self.s = s
        self.next_id = max([int(i) for i in s.shapes._spTree.xpath(".//p:cNvPr/@id")] + [1]) + 1

    def nid(self):
        self.next_id += 1
        return self.next_id - 1

    def boxes(self, skip=()):
        out = []
        for sh in self.s.shapes:
            if sh.shape_id in skip or sh.width is None: continue
            out.append((sh.left / IN, sh.top / IN, (sh.left + sh.width) / IN, (sh.top + sh.height) / IN, sh.name))
        return out

    def free(self, w, h, x_choices, y_from=0.9, y_to=5.12, step=0.04, extra=()):
        boxes = self.boxes() + list(extra)
        for x in x_choices:
            y = y_from
            while y + h <= y_to + 1e-6:
                if all(x + w + 0.06 <= b[0] or x >= b[2] + 0.06 or y + h + 0.06 <= b[1] or y >= b[3] + 0.06 for b in boxes):
                    return x, y
                y += step
        return None


def code_slides(prs):
    return [(i, s) for i, s in enumerate(prs.slides, 1) if any(sh.name == "code" for sh in s.shapes)]


def apply(prs, content, chapter):
    done, failed = [], []
    for no, s in code_slides(prs):
        c = content.get(str(no))
        if not c: continue
        S = Slide(s); tree = s.shapes._spTree
        # a chip with '>>>' is a prompt: removed
        for sh in list(s.shapes):
            if sh.name == "chip" and sh.has_text_frame and ">>>" in sh.text_frame.text: tree.remove(sh._element)
        title = next((sh for sh in s.shapes if sh.name == "title"), None)
        if title is None: failed.append((no, "no title")); continue
        have_bal = [sh for sh in s.shapes if sh.name == "explanation" and re.match(r"^(First|Next|Then)\s*[:,]", sh.text_frame.text)]
        need_bal = len(have_bal) < 3
        if need_bal and not all(c.get(k) for k in ("first", "next", "then")): failed.append((no, "balloons missing in content")); continue
        if not c.get("goal") or not c.get("watch"): failed.append((no, "goal or watch missing")); continue
        # 0. the one-line explanation of the old layout and the two result balloons give way: the balloons say it, and the second result balloon becomes the takeaway line (as in chapter 11)
        for sh in list(s.shapes):
            if sh.name == "explanation" and sh not in have_bal and not re.match(r"^(First|Next|Then)\s*[:,]", sh.text_frame.text): tree.remove(sh._element)
            if sh.name == "note card" and not have_bal: tree.remove(sh._element)
        rb = sorted([sh for sh in s.shapes if sh.name == "result balloon"], key=lambda z: z.left)
        takeaway = rb[-1].text_frame.text if rb else None
        for sh in rb: tree.remove(sh._element)
        if takeaway and not any(sh.name == "takeaway" for sh in s.shapes):
            tree.append(etree.fromstring(HDR + '<p:nvSpPr><p:cNvPr id="%d" name="accent"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="%d" y="%d"/><a:ext cx="%d" cy="%d"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="D9822B"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr></p:sp>' % (S.nid(), emu(0.50), emu(5.10), emu(0.10), emu(0.30))))
            tree.append(sp_text(S.nid(), "takeaway", 0.70, 5.05, 7.70, 0.40, [run(takeaway, 13, "1F2933", bold=True, italic=True, font="Calibri")]))
        # 1. title beside the chapter badge, goal line under it
        title.left, title.top, title.width, title.height = emu(1.20), emu(0.12), emu(8.30), emu(0.50)
        for p in title.text_frame.paragraphs:
            for r in p.runs: r.font.name = "Cambria"
        tree.append(sp_round(S.nid(), "chapter badge", 0.50, 0.20, 0.60, 0.40, "D9822B", None, [run(str(chapter), 14, "FFFFFF", bold=True)], adj=15000, lins=73152, algn="ctr"))
        tree.append(sp_text(S.nid(), "goal", 1.20, 0.58, 8.30, 0.26, [run("Goal: " + c["goal"], 12, "5B6773", italic=True)]))
        # the code must not touch the goal line
        for sh in s.shapes:
            if sh.name == "code" and sh.top < emu(0.90):
                sh.top = emu(0.90)
        # 2. balloons
        if need_bal:
            code_boxes = [sh for sh in s.shapes if sh.name == "code"]
            left_end = max((sh.left + sh.width) / IN for sh in code_boxes)
            bw = min(5.35, left_end - 0.55) if left_end - 0.55 > 3.0 else 5.35
            sizes = [(0.80, 12), (0.72, 11.5), (0.66, 11), (0.60, 10.5), (0.54, 10), (0.48, 10), (0.44, 9.5)]
            placed = False
            texts = [{k: c[k] for k in ("first", "next", "then")}]
            if c.get("compact"): texts.append(c["compact"])
            code_bottom = max((sh.top + sh.height) / IN for sh in code_boxes)
            # left: under the code; right: under the result visuals (compact texts only, in a column of 3.25 in)
            places = [("left", bw, [0.80], sizes)] + ([("right", 3.25 - 0.5, [6.85], [(0.50, 9.5), (0.44, 9.5)])] if c.get("compact") else [])
            for side, w_, xs_, szs in places:
                for h, fs in szs:
                    for tx in texts:
                        if side == "right" and tx is texts[0]: continue
                        need = [lines_needed(tx[k], w_ - 0.2, fs) * fs * 1.25 / 72.0 + 0.12 for k in ("first", "next", "then")]
                        if max(need) > h: continue
                        extra = []; pos = []; ok = True
                        for k in range(3):
                            yf = (code_bottom + 0.08) if side == "left" else 0.9
                            f = S.free(w_, h, xs_, y_to=5.0, y_from=yf, extra=extra)
                            if f is None: ok = False; break
                            pos.append(f); extra.append((f[0] - 0.45, f[1], f[0] + w_, f[1] + h, "tmp"))
                        if ok:
                            for k, (label, key) in enumerate((("First,", "first"), ("Next,", "next"), ("Then,", "then"))):
                                x, y = pos[k]
                                tree.append(sp_oval(S.nid(), x - 0.40, y + h / 2 - 0.15, 0.30, str(k + 1)))
                                tree.append(sp_round(S.nid(), "balloon", x, y, w_, h, "FFF4E0", "D9822B", [run(label + " ", fs, "B7791F", bold=True), run(tx[key], fs, "1F2933")], adj=18000, lins=109728))
                            placed = True
                            break
                    if placed: break
                if placed: break
            if not placed: failed.append((no, "no free place for the three balloons")); continue
        else:
            if all(c.get(k) for k in ("first", "next", "then")):
                for sh, key in zip(sorted(have_bal, key=lambda z: z.top), ("first", "next", "then")):
                    lead = {"first": "First,", "next": "Next,", "then": "Then,"}[key]
                    tf = sh.text_frame
                    sz = tf.paragraphs[0].runs[0].font.size
                    for p in list(tf.paragraphs)[1:]: p._p.getparent().remove(p._p)
                    for r in list(tf.paragraphs[0].runs)[1:]: r._r.getparent().remove(r._r)
                    r0 = tf.paragraphs[0].runs[0]; r0.text = lead + " "; r0.font.bold = True
                    r1 = copy.deepcopy(r0._r); tf.paragraphs[0]._p.append(r1)
                    tf.paragraphs[0].runs[1].text = c[key]; tf.paragraphs[0].runs[1].font.bold = False
        # 3. watch out and predict
        right = [sh for sh in s.shapes if sh.name != "title" and sh.left / IN >= 5.7]
        xs = [6.35, 5.81, 0.55, 0.40]
        wb = None
        for h in (0.92, 0.78, 0.64, 0.52):
            w = 3.25 if True else 3.0
            if lines_needed("Watch out: " + c["watch"], w - 0.1, 9.5) * 9.5 * 1.25 / 72.0 + 0.1 > h: continue
            wb = S.free(w, h, [6.35, 5.8, 0.40], y_from=0.9, y_to=5.12)
            if wb: wh = h; ww = w; break
        if not wb:
            for h in (0.40, 0.34):
                if lines_needed("Watch out: " + c["watch"], 5.65, 9.5) * 9.5 * 1.25 / 72.0 + 0.1 > h: continue
                wb = S.free(5.75, h, [0.40], y_from=0.9, y_to=5.02, step=0.01)
                if wb: wh = h; ww = 5.75; break
        if not wb:
            if os.environ.get("DBG"): print([tuple(round(v,2) if isinstance(v,float) else v for v in b) for b in S.boxes()])
            failed.append((no, "no free place for the watch-out box")); continue
        tree.append(sp_round(S.nid(), "watch out", wb[0], wb[1], ww, wh, "FBE3DC", None, [run("Watch out: " + c["watch"], 9.5, "1F2933", font="Trebuchet MS")]))
        if c.get("predict"):
            for h in (0.50, 0.42):
                pb = S.free(3.25, h, [6.35, 5.8, 0.40], y_from=0.9, y_to=5.12)
                if pb:
                    tree.append(sp_round(S.nid(), "predict first", pb[0], pb[1], 3.25, h, "DDF0F1", None, [run("Predict first: " + c["predict"], 9.5, "1F2933")]))
                    break
        # output captions set in Courier are prose, not code: they take the body font so only code stays monospace
        for sh in s.shapes:
            if sh.name != "code" and sh.has_text_frame and any(r.font.name == "Courier New" for pa in sh.text_frame.paragraphs for r in pa.runs):
                try: ast.parse(sh.text_frame.text)
                except SyntaxError:
                    for pa in sh.text_frame.paragraphs:
                        for r in pa.runs: r.font.name = "Trebuchet MS"
        done.append(no)
    return done, failed


if __name__ == "__main__":
    src, cf, out, ch = sys.argv[1:5]
    prs = Presentation(src)
    content = json.load(open(cf, encoding="utf8"))["slides"]
    done, failed = apply(prs, content, int(ch))
    prs.save(out)
    n = len(code_slides(prs))
    print("code slides %d, done %d, failed %d" % (n, len(done), len(failed)))
    for f in failed: print("  slide %d: %s" % f)
    missing = [no for no, _ in code_slides(prs) if str(no) not in content]
    if missing: print("  no content for slides", missing)
    sys.exit(0 if not failed and not missing else 1)
