#!/usr/bin/env python3
"""Proves the exam generator's templates before a page is published.

  python3 -I -B sen0414_examgen_verify_v1_0_0.py --templates <templates .js> --instances 60 [--guard <private pool json> ...] [--limit 0.5]

For every template, node generates --instances instances from seeds 1..N with the templates' own code. Then, in this Python:
  - a choice item's program is run in a fresh folder holding its starting files and folders; its output must equal the item's computed
    answer, and the four options must be different;
  - a gap item is run with every way of placing its bank entries into its gaps; exactly one placement, the keyed one, may print the expected output;
  - a code-ordering item is run in every order of its lines; exactly one order, the keyed one, may print the expected output;
  - a thread program is also run with the browser shim (each thread runs to completion when it is started, a pool runs each job when it is
    submitted); its output must be the same as with real threads, because the page runs it that way;
  - sentence-gap, matching and ordering items are checked for shape: distinct entries, keys inside the bank or list, five premises with
    five different answers;
  - every instance is measured against every item of each guarded pool by the text of its stem, code and entries; a similarity at or above
    --limit fails.
Exit 0 only if every instance of every template passes. Generic for any templates file that follows this interface."""
__version__ = "1.0.0"
import argparse, contextlib, difflib, io, itertools, json, os, re, subprocess, sys, tempfile

SHIM = r'''
import threading as _th, concurrent.futures as _cf
def _start(self):
    if getattr(self, '_shim_started', False):
        raise RuntimeError('threads can only be started once')
    self._shim_started = True
    self.run()
_th.Thread.start = _start
_th.Thread.join = lambda self, timeout=None: None
_th.Thread.is_alive = lambda self: False
class _Pool:
    def __init__(self, max_workers=None, **kw): pass
    def submit(self, fn, *a, **kw):
        f = _cf.Future()
        try: f.set_result(fn(*a, **kw))
        except BaseException as e: f.set_exception(e)
        return f
    def map(self, fn, *its): return [fn(*a) for a in zip(*its)]
    def shutdown(self, wait=True, **kw): pass
    def __enter__(self): return self
    def __exit__(self, *a): self.shutdown()
_cf.ThreadPoolExecutor = _Pool
'''

def run_child(code, files, dirs, shim=False, timeout=20):
    with tempfile.TemporaryDirectory() as d:
        for name, text in (files or {}).items():
            p = os.path.join(d, name); os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8", newline="\n") as f: f.write(text)
        for name in dirs or []:
            os.makedirs(os.path.join(d, name), exist_ok=True)
        src = (SHIM + "\n" + code) if shim else code
        try:
            r = subprocess.run([sys.executable, "-I", "-B", "-c", src], cwd=d, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return None
        if r.returncode != 0:
            return None
        return "\n".join(l.rstrip() for l in r.stdout.strip().splitlines())

def batch(codes, files, dirs, shim=False):
    """Runs many variants of one program in one child process, each in a fresh folder; returns their outputs (None on error)."""
    driver = r'''
import sys, io, os, json, tempfile, contextlib
J = json.loads(sys.stdin.read())
res = []
for code in J["codes"]:
    with tempfile.TemporaryDirectory() as d:
        for n, t in J["files"].items():
            p = os.path.join(d, n); os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w", encoding="utf-8", newline="\n").write(t)
        for n in J["dirs"]:
            os.makedirs(os.path.join(d, n), exist_ok=True)
        old = os.getcwd(); os.chdir(d); buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                exec(compile(code, "<v>", "exec"), {"__name__": "__main__"})
            res.append("\n".join(l.rstrip() for l in buf.getvalue().strip().splitlines()))
        except BaseException:
            res.append(None)
        finally:
            os.chdir(old)
print(json.dumps(res))
'''
    pre = SHIM if shim else ""
    r = subprocess.run([sys.executable, "-I", "-B", "-c", pre + driver], input=json.dumps({"codes": codes, "files": files or {}, "dirs": dirs or []}),
                       capture_output=True, text=True, timeout=600)
    return json.loads(r.stdout)

def fill(code, words):
    for i, w in enumerate(words, 1):
        code = code.replace("[[%d]]" % i, w)
    return code

def text_of(it):
    parts = [it.get("stem", ""), it.get("code", ""), it.get("text", "")] + list(it.get("premises", [])) + list(it.get("responses", [])) + list(it.get("steps", []))
    parts += it.get("listing") or []
    if isinstance(it.get("options_or_blanks"), list):
        parts += [str(x) for x in it["options_or_blanks"]]
    return re.sub(r"\s+", " ", " ".join(parts).lower()).strip()

def check(it):
    bad = []
    t, files, dirs = it["type"], it.get("files"), it.get("dirs")
    if t == "mcq":
        out = run_child(it["code"], files, dirs)
        if out != it["out"]:
            bad.append("prints %r, computed answer %r" % (out, it["out"]))
        if len(set(it["options"])) != 4 or it["options"][it["answer"]] != it["out"]:
            bad.append("options are not four different ones with the answer among them")
        if it.get("threads"):
            o2 = run_child(it["code"], files, dirs, shim=True)
            if o2 != out:
                bad.append("the browser shim prints %r, real threads %r" % (o2, out))
    elif t == "blank":
        perms = list(itertools.permutations(range(len(it["bank"])), len(it["answer"])))
        outs = batch([fill(it["code"], [it["bank"][i] for i in p]) for p in perms], files, dirs)
        hits = [list(p) for p, o in zip(perms, outs) if o == it["expect"]]
        if hits != [it["answer"]]:
            bad.append("placements giving the expected output %s, keyed %s" % (hits, it["answer"]))
        if it.get("threads"):
            o2 = batch([fill(it["code"], [it["bank"][i] for i in it["answer"]])], files, dirs, shim=True)[0]
            if o2 != it["expect"]:
                bad.append("the browser shim prints %r" % o2)
    elif t == "order" and it.get("code_order"):
        perms = list(itertools.permutations(range(len(it["steps"]))))
        outs = batch(["\n".join(it["steps"][i] for i in p) for p in perms], files, dirs)
        hits = [list(p) for p, o in zip(perms, outs) if o == it["expect"]]
        if hits != [list(range(len(it["steps"])))]:
            bad.append("orders giving the expected output %s" % hits)
    elif t == "order":
        if len(set(it["steps"])) != len(it["steps"]) or len(it["steps"]) != 5:
            bad.append("an ordering needs five different steps")
    elif t == "cloze":
        n = len(re.findall(r"\[\[\d+\]\]", it["text"]))
        if n != len(it["answer"]) or len(set(it["bank"])) != len(it["bank"]) or len(set(it["answer"])) != n or max(it["answer"]) >= len(it["bank"]):
            bad.append("gaps, keys and bank do not fit together")
    elif t == "match":
        if len(it["premises"]) != 5 or len(set(it["responses"])) != 5 or sorted(it["answer"]) != list("ABCDE"):
            bad.append("a match needs five premises with five different answers")
    return bad

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--templates", required=True); a.add_argument("--instances", type=int, default=60)
    a.add_argument("--guard", action="append", default=[]); a.add_argument("--limit", type=float, default=0.5)
    a.add_argument("--only", default="")
    o = a.parse_args()
    js = ("const G=require(%s);const N=%d;const only=%s;const out=[];for(const t of G.templates){if(only&&!only.split(',').includes(t.id))continue;"
          "for(let s=1;s<=N;s++){try{out.push(G.make(t,s*7919+13))}catch(e){out.push({tid:t.id,seed:s,error:String(e.message)})}}}"
          "process.stdout.write(JSON.stringify(out))") % (json.dumps(os.path.abspath(o.templates)), o.instances, json.dumps(o.only))
    items = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
    guard = []
    for g in o.guard:
        d = json.load(open(g, encoding="utf-8"))
        for s in d.get("sets", [{"items": d}]):
            guard += s["items"]
    gtext = [text_of(f) for f in guard]
    fails, worst, per = [], (0.0, ""), {}
    for it in items:
        per.setdefault(it["tid"], [0, 0])[0] += 1
        if "error" in it:
            fails.append("%s seed %s: %s" % (it["tid"], it["seed"], it["error"])); per[it["tid"]][1] += 1; continue
        bad = check(it)
        tt = text_of(it)
        for g in gtext:
            r = difflib.SequenceMatcher(None, tt, g).ratio()
            if r > worst[0]: worst = (r, it["tid"])
            if r >= o.limit: bad.append("too close to a guarded item (%.2f)" % r)
        if bad:
            per[it["tid"]][1] += 1
            fails += ["%s seed %s: %s" % (it["tid"], it["seed"], b) for b in bad]
    for tid, (n, f) in per.items():
        print("%-14s %3d instances  %s" % (tid, n, "PASS" if not f else "FAIL %d" % f))
    for f in fails[:40]:
        print("FAIL", f)
    distinct = len(set(text_of(i) for i in items if "error" not in i))
    print("templates %d, instances %d, distinct instances %d, guarded items %d, highest similarity %.2f (%s)" % (len(per), len(items), distinct, len(guard), worst[0], worst[1]))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
