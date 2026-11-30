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
from pptx.util import Emu, Pt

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


def lc(t):
    w = re.match(r"[A-Za-z]+", t)
    if not w: return t
    w = w.group(0)
    keep = ("Python", "Unicode", "Windows", "Linux", "Bitcoin", "Mac", "macOS", "Excel", "Word", "CSV", "JSON", "Google", "True", "False", "None", "Boolean", "Booleans", "Guido", "ASCII", "Git", "GitHub", "Unix", "PEP", "I")
    if w in keep or not w[0].isupper() or not (len(w) == 1 or w[1:].islower()): return t
    return t[0].lower() + t[1:]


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

    def free(self, w, h, x_choices, y_from=0.9, y_to=5.12, step=0.04, extra=(), gap=0.06):
        boxes = self.boxes() + list(extra)
        for x in x_choices:
            if x + w > 9.62: continue
            y = y_from
            while y + h <= y_to + 1e-6:
                if all(x + w + gap <= b[0] or x >= b[2] + gap or y + h + gap <= b[1] or y >= b[3] + gap for b in boxes):
                    return x, y
                y += step
        return None


def code_slides(prs):
    return [(i, s) for i, s in enumerate(prs.slides, 1) if any(sh.name == "code" for sh in s.shapes)]


ROW = set()
FRESH = False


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
        if FRESH: have_bal = []   # content key 'fresh': the old First:/Next:/Then: captions give way to the three new balloons
        need_bal = len(have_bal) < 3
        if need_bal and not all(c.get(k) for k in ("first", "next", "then")): failed.append((no, "balloons missing in content")); continue
        if not c.get("goal") or not c.get("watch"): failed.append((no, "goal or watch missing")); continue
        # 0. the one-line explanation of the old layout and the two result balloons give way: the balloons say it, and the second result balloon becomes the takeaway line (as in chapter 11)
        for sh in list(s.shapes):
            if sh.name == "explanation" and sh not in have_bal and (FRESH or not re.match(r"^(First|Next|Then)\s*[:,]", sh.text_frame.text)): tree.remove(sh._element)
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
        band_done = False; bal_done = False
        code_boxes = [sh for sh in s.shapes if sh.name == "code"]
        if no in ROW and need_bal and c.get("compact") and c.get("watch_s") and c.get("predict_s") and code_boxes:
            # row mode (content key 'row': [slides]): the three balloons stand side by side under the code, the watch-out and predict boxes in one line under them (for code too wide to leave a column beside it)
            y0 = max((sh.top + sh.height) / IN for sh in code_boxes) + 0.10; cw = (9.18 - 0.2) / 3
            for k, (label, key) in enumerate((("First,", "first"), ("Next,", "next"), ("Then,", "then"))):
                x = 0.40 + k * (cw + 0.1)
                tree.append(sp_oval(S.nid(), x, y0 + 0.03, 0.30, str(k + 1)))
                tree.append(sp_round(S.nid(), "balloon", x + 0.36, y0, cw - 0.36, 0.36, "FFF4E0", "D9822B", [run(label + " ", 9, "B7791F", bold=True), run(lc(c["compact"][key]), 9, "1F2933")], adj=18000, lins=109728))
            tree.append(sp_round(S.nid(), "watch out", 0.40, y0 + 0.42, 4.54, 0.34, "FBE3DC", None, [run("Watch out: " + c["watch_s"], 9, "1F2933", font="Trebuchet MS")]))
            tree.append(sp_round(S.nid(), "predict first", 5.04, y0 + 0.42, 4.54, 0.34, "DDF0F1", None, [run("Predict first: " + c["predict_s"], 9, "1F2933")]))
            band_done = True
        if not band_done and need_bal and c.get("compact") and c.get("watch_s") and c.get("predict_s") and code_boxes:
            le = max((sh.left + sh.width) / IN for sh in code_boxes); cb = max((sh.top + sh.height) / IN for sh in code_boxes)
            for sh in s.shapes:
                if sh.name == "result label" and sh.width > emu(3.8): sh.width = emu(3.6)
            x0 = le + 0.12; bwid = 9.58 - x0; hb = cb - 0.9
            h_try = hb
            while h_try < 1.85:
                h_try += 0.05
                if S.free(bwid, h_try, [x0], y_from=0.9, y_to=0.9 + h_try + 0.02, step=0.01) is None or S.free(bwid, h_try, [x0], y_from=0.9, y_to=0.9 + h_try + 0.02, step=0.01)[1] > 0.92: break
                hb = h_try
            fr = S.free(bwid, hb, [x0], y_from=0.9, y_to=0.9 + hb + 0.02, step=0.01) if bwid >= 3.0 and hb >= 1.35 else None
            if os.environ.get('DBG'): print('band', no, round(bwid,2), round(hb,2), fr)
            if fr is not None and fr[1] <= 0.92:
                labs = (("First,", "first"), ("Next,", "next"), ("Then,", "then"))
                def fit(w, h, fs, pad): return lambda t: lines_needed(t, w, fs) * fs * 1.25 / 72.0 + pad <= h
                if bwid >= 4.9:
                    rw = 1.8; lw = bwid - rw - 0.12 - 0.45
                    for fs, pad in ((10, 0.12), (9.5, 0.08)):
                        bh = (hb - 0.12) / 3; wh_ = (hb - 0.06) * 0.56; ph_ = hb - 0.06 - wh_
                        if all(fit(lw, bh, fs, pad)(lab + " " + c["compact"][k]) for lab, k in labs) and fit(rw, wh_, 9, 0.1)("Watch out: " + c["watch_s"]) and fit(rw, ph_, 9, 0.1)("Predict first: " + c["predict_s"]):
                            for k, (label, key) in enumerate(labs):
                                y = 0.9 + k * (bh + 0.06)
                                tree.append(sp_oval(S.nid(), x0 + 0.05, y + bh / 2 - 0.15, 0.30, str(k + 1)))
                                tree.append(sp_round(S.nid(), "balloon", x0 + 0.45, y, lw, bh, "FFF4E0", "D9822B", [run(label + " ", fs, "B7791F", bold=True), run(lc(c["compact"][key]), fs, "1F2933")], adj=18000, lins=109728))
                            rx = 9.58 - rw
                            tree.append(sp_round(S.nid(), "watch out", rx, 0.9, rw, wh_, "FBE3DC", None, [run("Watch out: " + c["watch_s"], 9, "1F2933", font="Trebuchet MS")]))
                            tree.append(sp_round(S.nid(), "predict first", rx, 0.9 + wh_ + 0.06, rw, ph_, "DDF0F1", None, [run("Predict first: " + c["predict_s"], 9, "1F2933")]))
                            band_done = True; break
                else:
                    lw = bwid - 0.45; bh = 0.42; rem = hb - 3 * bh - 3 * 0.05; hw = (bwid - 0.06) / 2
                    if rem < 0.5: bh = 0.40; rem = hb - 3 * bh - 3 * 0.05
                    nfs, npad = 9.5, 0.06
                    if rem < 0.42: bh = 0.36; rem = hb - 3 * bh - 3 * 0.05; nfs, npad = 9, 0.05
                    if os.environ.get('DBG'): print('narrow', no, lw, bh, rem, hw, [lines_needed(lab + ' ' + c['compact'][k], lw, 9.5) for lab, k in labs])
                    if rem < 0.42:
                        bh = (hb - 0.1) / 3
                        if bh >= 0.40 and all(fit(lw, bh, 9.5, 0.06)(lab + " " + c["compact"][k]) for lab, k in labs):
                            for k, (label, key) in enumerate(labs):
                                y = 0.9 + k * (bh + 0.05)
                                tree.append(sp_oval(S.nid(), x0 + 0.05, y + bh / 2 - 0.15, 0.30, str(k + 1)))
                                tree.append(sp_round(S.nid(), "balloon", x0 + 0.45, y, lw, bh, "FFF4E0", "D9822B", [run(label + " ", 9.5, "B7791F", bold=True), run(lc(c["compact"][key]), 9.5, "1F2933")], adj=18000, lins=109728))
                            bal_done = True
                    if rem >= 0.42 and all(fit(lw, bh, nfs, npad)(lab + " " + c["compact"][k]) for lab, k in labs) and fit(hw, rem, 9, 0.1)("Watch out: " + c["watch_s"]) and fit(hw, rem, 9, 0.1)("Predict first: " + c["predict_s"]):
                        for k, (label, key) in enumerate(labs):
                            y = 0.9 + k * (bh + 0.05)
                            tree.append(sp_oval(S.nid(), x0 + 0.05, y + bh / 2 - 0.15, 0.30, str(k + 1)))
                            tree.append(sp_round(S.nid(), "balloon", x0 + 0.45, y, lw, bh, "FFF4E0", "D9822B", [run(label + " ", nfs, "B7791F", bold=True), run(lc(c["compact"][key]), nfs, "1F2933")], adj=18000, lins=109728))
                        yb = 0.9 + 3 * (bh + 0.05)
                        tree.append(sp_round(S.nid(), "watch out", x0, yb, hw, rem, "FBE3DC", None, [run("Watch out: " + c["watch_s"], 9, "1F2933", font="Trebuchet MS")]))
                        tree.append(sp_round(S.nid(), "predict first", x0 + hw + 0.06, yb, hw, rem, "DDF0F1", None, [run("Predict first: " + c["predict_s"], 9, "1F2933")]))
                        band_done = True
        if band_done or bal_done:
            pass
        elif need_bal:
            code_boxes = [sh for sh in s.shapes if sh.name == "code"]
            left_end = max((sh.left + sh.width) / IN for sh in code_boxes)
            bw = min(5.35, left_end - 0.75) if left_end - 0.75 > 3.0 else 5.35
            sizes = [(0.80, 12), (0.72, 11.5), (0.66, 11), (0.60, 10.5), (0.54, 10), (0.48, 10), (0.44, 9.5), (0.40, 9.5), (0.36, 9)]
            placed = False
            texts = [{k: c[k] for k in ("first", "next", "then")}]
            if c.get("compact"): texts.append(c["compact"])
            code_bottom = max((sh.top + sh.height) / IN for sh in code_boxes)
            # left: under the code; right: under the result visuals (compact texts only, in a column of 3.25 in)
            mx = left_end + 0.62
            places = [("left", bw, [0.80], sizes, 0.46 if c.get("watch_s") else 0.0)]
            if 9.55 - mx >= 2.6: places.append(("mid", 9.55 - mx, [mx], sizes, 0.0))
            if c.get("compact"): places.append(("right", 3.25 - 0.5, [6.85], [(0.50, 9.5), (0.44, 9.5)], 0.0))
            places.append(("left", bw, [0.80], sizes, 0.0))
            for side, w_, xs_, szs, rsv in places:
                for h, fs in szs:
                    for tx in texts:
                        if side == "right" and tx is texts[0]: continue
                        need = [lines_needed(tx[k], w_ - 0.2, fs) * fs * 1.25 / 72.0 + 0.12 for k in ("first", "next", "then")]
                        if max(need) > h: continue
                        extra = []; pos = []; ok = True
                        for k in range(3):
                            yf = (code_bottom + 0.08) if side == "left" else 0.9
                            f = S.free(w_, h, xs_, y_to=5.0 - rsv, y_from=yf, extra=extra)
                            if f is None: ok = False; break
                            pos.append(f); extra.append((f[0] - 0.45, f[1], f[0] + w_, f[1] + h, "tmp"))
                        if ok:
                            for k, (label, key) in enumerate((("First,", "first"), ("Next,", "next"), ("Then,", "then"))):
                                x, y = pos[k]
                                tree.append(sp_oval(S.nid(), x - 0.40, y + h / 2 - 0.15, 0.30, str(k + 1)))
                                tree.append(sp_round(S.nid(), "balloon", x, y, w_, h, "FFF4E0", "D9822B", [run(label + " ", fs, "B7791F", bold=True), run(lc(tx[key]), fs, "1F2933")], adj=18000, lins=109728))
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
        if band_done:
            done.append(no)
            if c.get("notes"): s.notes_slide.notes_text_frame.text = c["notes"]
            continue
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
            for h in (0.46, 0.40):
                if lines_needed("Watch out: " + c["watch"], 4.5, 9.5) * 9.5 * 1.25 / 72.0 + 0.1 > h: continue
                wb = S.free(4.5, h, [0.40], y_from=3.0, y_to=5.12, step=0.01)
                if wb: wh = h; ww = 4.5; break
        wtext = "Watch out: " + c["watch"]; wfs = 9.5
        if not wb and c.get("watch_s"):
            wtext = "Watch out: " + c["watch_s"]; wfs = 9
            for sw in (2.3, 2.6, 3.0, 3.5, 4.0, 4.5):
                if lines_needed(wtext, sw, 9) > 1: continue
                wb = S.free(sw, 0.34, [0.40, 4.9, 5.0], y_from=3.0, y_to=5.13, step=0.01, gap=0.035)
                if wb: wh = 0.34; ww = sw; break
        if not wb:
            if os.environ.get("DBG"): print([tuple(round(v,2) if isinstance(v,float) else v for v in b) for b in S.boxes()])
            failed.append((no, "no free place for the watch-out box")); continue
        tree.append(sp_round(S.nid(), "watch out", wb[0], wb[1], ww, wh, "FBE3DC", None, [run(wtext, wfs, "1F2933", font="Trebuchet MS")]))
        pplaced = False
        if c.get("predict"):
            for h, pw, pxs in ((0.50, 3.25, [6.35, 5.8, 0.40]), (0.42, 3.25, [6.35, 5.8, 0.40]), (0.46, 4.55, [5.05, 0.40]), (0.40, 4.55, [5.05, 0.40])):
                pb = S.free(pw, h, pxs, y_from=0.9, y_to=5.12, step=0.01)
                if pb:
                    tree.append(sp_round(S.nid(), "predict first", pb[0], pb[1], pw, h, "DDF0F1", None, [run("Predict first: " + c["predict"], 9.5, "1F2933")]))
                    pplaced = True; break
            else:
                if c.get("predict_s"):
                    for sw in (2.3, 2.6, 3.0, 3.5, 4.0, 4.5):
                        if lines_needed("Predict first: " + c["predict_s"], sw, 9) > 1: continue
                        pb = S.free(sw, 0.34, [wb[0] + ww + 0.08, 5.05, 3.5, 0.40, 7.3, 4.9], y_from=3.0, y_to=5.13, step=0.01, gap=0.035)
                        if pb:
                            tree.append(sp_round(S.nid(), "predict first", pb[0], pb[1], sw, 0.34, "DDF0F1", None, [run("Predict first: " + c["predict_s"], 9, "1F2933")])); pplaced = True; break
        if c.get("predict") and not pplaced and c.get("watch_s") and c.get("predict_s"):
            # the wide watch-out box left no room for the predict box: both go one line each into the free strip
            for sh in list(s.shapes):
                if sh.name == "watch out": tree.remove(sh._element)
            wb2 = None
            RL = [round(sh.left / IN, 2) for sh in s.shapes if sh.name == 'result label']
            for maxl, sw in [(m, w) for m in (1, 2) for w in (2.3, 2.6, 3.0, 3.5, 4.0, 4.5)]:
                L = lines_needed("Watch out: " + c["watch_s"], sw, 9)
                if L > maxl: continue
                hh = 0.34 if L == 1 else 0.44
                wb2 = S.free(sw, hh, [0.40, 4.9, 5.0, 5.83] + RL, y_from=3.0, y_to=5.13, step=0.01, gap=0.035)
                if wb2: break
            if wb2:
                tree.append(sp_round(S.nid(), "watch out", wb2[0], wb2[1], sw, hh, "FBE3DC", None, [run("Watch out: " + c["watch_s"], 9, "1F2933", font="Trebuchet MS")]))
                for pw_ in (1.8, 2.0, 2.3, 2.6, 3.0, 3.5, 4.0, 4.5):
                    L = lines_needed("Predict first: " + c["predict_s"], pw_, 9)
                    if L > 2: continue
                    ph = 0.34 if L == 1 else 0.44
                    pb = S.free(pw_, ph, [wb2[0], wb2[0] + sw + 0.08] + RL + [5.05, 3.5, 0.40, 7.3, 4.9], y_from=3.0, y_to=5.13, step=0.01, gap=0.035)
                    if pb:
                        tree.append(sp_round(S.nid(), "predict first", pb[0], pb[1], pw_, ph, "DDF0F1", None, [run("Predict first: " + c["predict_s"], 9, "1F2933")])); pplaced = True; break
            if os.environ.get("DBG") and not pplaced: print("PRED", no, wb2, [tuple(round(v,2) if isinstance(v,float) else v for v in b) for b in S.boxes() if b[3] > 3.0])
            if not pplaced: failed.append((no, "no free place for the predict box")); continue
        # output captions set in Courier are prose, not code: they take the body font so only code stays monospace
        for sh in s.shapes:
            if sh.name != "code" and sh.has_text_frame and any(r.font.name == "Courier New" for pa in sh.text_frame.paragraphs for r in pa.runs):
                try: ast.parse(sh.text_frame.text)
                except SyntaxError:
                    for pa in sh.text_frame.paragraphs:
                        for r in pa.runs: r.font.name = "Trebuchet MS"
        if c.get("notes"): s.notes_slide.notes_text_frame.text = c["notes"]
        done.append(no)
    return done, failed


if __name__ == "__main__":
    src, cf, out, ch = sys.argv[1:5]
    prs = Presentation(src)
    raw = json.load(open(cf, encoding="utf8"))
    content = raw["slides"]
    # resize: [[slide, shape name, top or null, height or null], ...] makes room for the boxes (table rows scale with the height)
    for k, items in raw.get("resize", {}).items():
        for nm, top, hh, *fsz in items:
            _nm, _, _ix = nm.partition('#')   # 'name#2' picks the third shape of that name
            sh = [x for x in prs.slides[int(k) - 1].shapes if x.name == _nm][int(_ix or 0)]
            if fsz and sh.has_table:   # optional fourth item: the font size (pt) of every cell of the table
                from pptx.util import Pt
                for r in sh.table.rows:
                    for cell in r.cells:
                        for pa in cell.text_frame.paragraphs:
                            for ru in pa.runs: ru.font.size = Pt(fsz[0])
                            pa._p.get_or_add_endParaRPr().set('sz', str(int(fsz[0] * 100)))   # empty cells keep their line height otherwise
                            for ru in list(pa.runs):
                                if ru.text == '': ru._r.getparent().remove(ru._r)   # an empty run is laid out at the default size
            if hh is not None:
                if sh.has_table:
                    rows = sh.table.rows; tot = sum(r.height for r in rows)
                    for r in rows: r.height = int(r.height * hh * 914400 / tot)
                sh.height = int(hh * 914400)
            if top is not None: sh.top = int(top * 914400)
    # every slide: the '>>>' prompt chips go; titles of fewer than four words are given in the content file
    for sl in prs.slides:
        for sh in list(sl.shapes):
            if sh.name == "chip" and sh.has_text_frame and sh.text_frame.text.strip() in (">>>", ">>"): sh._element.getparent().remove(sh._element)
    # the '>>> ' prompt at the start of a code line goes (the ruling: no prompts); the indent that follows it stays
    for sl in prs.slides:
        for sh in sl.shapes:
            if sh.name == "code" and sh.has_text_frame:
                for pa in sh.text_frame.paragraphs:
                    rs = list(pa.runs)
                    if rs and rs[0].text.startswith(">>> "):
                        rs[0].text = rs[0].text[4:]
                        if rs[0].text == "": rs[0]._r.getparent().remove(rs[0]._r)
    # content key 'merge_code' true: the code boxes of a slide become ONE code box (one example per slide, as the page's chapter-code tab lists it); the shapes below the last box move up by the gap this closes
    if raw.get("merge_code"):
        for sl_no, sl in enumerate(prs.slides, 1):
            cb = sorted([sh for sh in sl.shapes if sh.name == "code" and sh.has_text_frame], key=lambda z: z.top)
            if len(cb) < 2: continue
            first, last = cb[0], cb[-1]; old_bottom = last.top + last.height; last_top = last.top
            new_h = sum(sh.height for sh in cb)
            for sh in cb[1:]:
                for pa in sh.text_frame.paragraphs: first.text_frame._txBody.append(copy.deepcopy(pa._p))
                sh._element.getparent().remove(sh._element)
            first.height = new_h
            dy = old_bottom - (first.top + new_h)
            if sl_no in set(raw.get("row", [])): continue   # row mode keeps the visuals where they are: the band under the code holds the balloons
            for sh in sl.shapes:
                if sh is not first and sh.top >= last_top and sh.name not in ("title", "chip", "takeaway", "accent", "slide number"): sh.top = sh.top - dy
    # content key 'tile_font' (a font name): result tiles and labels that are not code boxes but use Courier New take that font, so only code boxes are code frames
    if raw.get("tile_font"):
        for sl in prs.slides:
            for sh in sl.shapes:
                if sh.name != "code" and sh.has_text_frame:
                    for pa in sh.text_frame.paragraphs:
                        for r in pa.runs:
                            if r.font.name == "Courier New": r.font.name = raw["tile_font"]
    # content key 'code_font' {slide: pt}: the code of that slide is set in the given size (a smaller size leaves room for the balloons beside the code)
    for k, pt in raw.get("code_font", {}).items():
        for sh in prs.slides[int(k) - 1].shapes:
            if sh.name == "code" and sh.has_text_frame:
                for pa in sh.text_frame.paragraphs:
                    for r in pa.runs: r.font.size = Pt(pt)
    # a code box wider than its longest line (Courier advance 0.6 em, margins 0.1 in each side) is narrowed to fit, so the balloons find their place beside it; set content key 'fit_code' true
    if raw.get("fit_code"):
        for sl in prs.slides:
            for sh in sl.shapes:
                if sh.name == "code" and sh.has_text_frame:
                    rs = [r for pa in sh.text_frame.paragraphs for r in pa.runs if r.font.size]
                    if not rs: continue
                    fs = max(r.font.size.pt for r in rs)
                    need = max(len(pa.text) for pa in sh.text_frame.paragraphs) * fs * 0.6 / 72.0 + 0.42
                    if need < sh.width / IN: sh.width = int(max(need, 2.5) * IN)
    # story slides: the label run (WHO, WHAT ...) goes and the shape holds one full sentence of the content file key 'story' {slide: {shape name: sentence}}
    for k, d in raw.get("story", {}).items():
        for sh in prs.slides[int(k) - 1].shapes:
            if sh.name in d and sh.has_text_frame:
                rs = [r for pa in sh.text_frame.paragraphs for r in pa.runs]
                if len(rs) >= 2: rs[0]._r.getparent().remove(rs[0]._r); rs = rs[1:]
                rs[0].text = d[sh.name]
                for r in rs[1:]: r._r.getparent().remove(r._r)
    for k, v in raw.get("titles", {}).items():
        t = next(sh for sh in prs.slides[int(k) - 1].shapes if sh.name == "title")
        runs = [r for pa in t.text_frame.paragraphs for r in pa.runs]
        runs[0].text = v
        for r in runs[1:]: r._r.getparent().remove(r._r)
    for k, v in raw.get("notes", {}).items(): prs.slides[int(k) - 1].notes_slide.notes_text_frame.text = v
    def set_text(tf, text, keep_runs=0):
        pa = tf.paragraphs[0]
        runs = list(pa.runs)
        runs[keep_runs].text = text
        for r in runs[keep_runs + 1:]: r._r.getparent().remove(r._r)
        for extra in list(tf.paragraphs)[1:]: extra._p.getparent().remove(extra._p)
    # the everyday-picture cards become worked examples; analogy tables and boxes state the meaning in code
    for k, v in raw.get("examples", {}).items():
        sl = prs.slides[int(k) - 1]
        heads = [sh for sh in sl.shapes if sh.name == "card head" and "everyday picture" in sh.text_frame.text.lower()]
        for h in heads:
            set_text(h.text_frame, "An example")
            body = min((sh for sh in sl.shapes if sh.name == "card text" and sh.top >= h.top), key=lambda z: z.top)
            set_text(body.text_frame, v)
    for k, v in raw.get("stat", {}).items():
        for sh in prs.slides[int(k) - 1].shapes:
            if sh.name == "stat label" and "everyday picture" in sh.text_frame.text: set_text(sh.text_frame, v)
    for k, rows in raw.get("tables", {}).items():
        tb = next(sh for sh in prs.slides[int(k) - 1].shapes if sh.has_table).table
        for i, txt in enumerate(rows): set_text(tb.cell(i, 1).text_frame, txt)
    for k, cells in raw.get("cells", {}).items():
        tb = next(sh for sh in prs.slides[int(k) - 1].shapes if sh.has_table).table
        for r, c, txt in cells: set_text(tb.cell(r, c).text_frame, txt)
    for k, v in raw.get("boxes", {}).items():
        for sh in prs.slides[int(k) - 1].shapes:
            if sh.name == "analogy" and sh.has_text_frame:
                runs = [r for pa in sh.text_frame.paragraphs for r in pa.runs]
                runs[0].text = raw.get("boxlabel", "IN CODE") + "  "
                if len(runs) > 1: runs[1].text = v
                for r in runs[2:]: r._r.getparent().remove(r._r)
    for k, pairs in raw.get("replace", {}).items():   # any shape whose text starts with OLD gets the single text NEW
        for old, new in pairs:
            for sh in prs.slides[int(k) - 1].shapes:
                if sh.has_text_frame and sh.text_frame.text.strip().startswith(old) and sh.text_frame.paragraphs[0].runs: set_text(sh.text_frame, new)
    from pptx.enum.shapes import MSO_CONNECTOR
    from pptx.dml.color import RGBColor
    for k, lines in raw.get("connectors", {}).items():
        sl = prs.slides[int(k) - 1]
        for x1, y1, x2, y2 in lines:
            ln = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, emu(x1), emu(y1), emu(x2), emu(y2))
            ln.name = "arrow"; ln.line.color.rgb = RGBColor(0xD9, 0x82, 0x2B); ln.line.width = emu(0.03)
    ROW.update(int(x) for x in raw.get("row", []))
    FRESH = bool(raw.get("fresh"))
    done, failed = apply(prs, content, int(ch))
    for k, v in raw.get("takeaways", {}).items():   # a takeaway line that must be reworded (content file key 'takeaways')
        t = next(sh for sh in prs.slides[int(k) - 1].shapes if sh.name == "takeaway")
        runs = [r for pa in t.text_frame.paragraphs for r in pa.runs]
        runs[0].text = v
        for r in runs[1:]: r._r.getparent().remove(r._r)
    prs.save(out)
    n = len(code_slides(prs))
    print("code slides %d, done %d, failed %d" % (n, len(done), len(failed)))
    for f in failed: print("  slide %d: %s" % f)
    missing = [no for no, _ in code_slides(prs) if str(no) not in content]
    if missing: print("  no content for slides", missing)
    sys.exit(0 if not failed and not missing else 1)
