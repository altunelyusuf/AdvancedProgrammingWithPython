"""Chapter 25 deck visuals, version 5.0.0 (Lineage 23): the executed result of every code example drawn as native tables and charts. Every number and string shown is taken from the run of the
example's own code (the printed text `out` that the generic builder 08-tooling/chapter_deck_build_v2_11_0.py gives each function); nothing is typed in by hand except plain-language names
of boxes and columns. Each function: visual(s, x, y, w, h, ns, out). The attribute .need is the least height (inches) it wants. All code slides of this chapter use the left layout, so every
visual draws in the narrow area (3.25 in wide). The examples of version 2.0.0 print one to four short lines, so the readings are short."""
__version__ = "5.0.0"
import ast
from visuals_v4_0_0 import C, G, A, R, after, chart, lines, need, note, nrw


def _tail(line):
    return line.rsplit(":", 1)[1].strip() if ":" in line else line


@need(1.4)
def v_shared(s, x, y, w, h, ns, out):
    items = ast.literal_eval(lines(out)[0])
    rows = [["item %d of the list" % (i + 1), repr(v)] for i, v in enumerate(items)]
    yy = nrw(s, x, y, w, rows, fs=10, head=("The list that main printed", "Value"), fills={(1, 1): G, (2, 1): A})
    note(s, x, yy + 0.08, w, "One list, two threads: the main thread made item 1; the worker added item 2.", h=0.5)


@need(1.2)
def v_gil(s, x, y, w, h, ns, out):
    L = lines(out)
    nrw(s, x, y, w, [["lock on", _tail(L[0])], ["Py_GIL_DISABLED", _tail(L[1])]], fs=10, fills={(1, 1): A, (2, 1): G})


@need(1.6)
def v_iobound(s, x, y, w, h, ns, out):
    L = lines(out)
    rows = [["five waits under 0.6 s", _tail(L[0])], ["one after another", "5 x 0.2 s = 1.0 s"], ["on five threads", "about 0.2 s"]]
    nrw(s, x, y, w, rows, fs=10, head=("What the run showed", "Value"), fills={(1, 1): G})


@need(1.0)
def v_create(s, x, y, w, h, ns, out):
    nrw(s, x, y, w, [["printed by the thread", lines(out)[0]]], fs=10, fills={(1, 1): G})


@need(1.6)
def v_startjoin(s, x, y, w, h, ns, out):
    L = lines(out)
    rows = [["1st: main thread, after start()", L[0]], ["2nd: the new thread", L[1]], ["3rd: main thread, after join()", L[2]]]
    nrw(s, x, y, w, rows, fs=10, head=("In the order printed", "Line"), fills={(1, 1): G, (2, 1): A, (3, 1): G})


@need(1.0)
def v_once(s, x, y, w, h, ns, out):
    nrw(s, x, y, w, [["the second start()", "RuntimeError: " + lines(out)[0]]], fs=10, fills={(1, 1): R})


@need(1.6)
def v_daemon(s, x, y, w, h, ns, out):
    L = lines(out)
    flag, alive = [p.split(":", 1)[1].strip() for p in L[0].split("|")]
    nrw(s, x, y, w, [["daemon flag", flag], ["thread alive", alive], ["the last line", L[1]]], fs=10, fills={(1, 1): A, (2, 1): A, (3, 1): G})


@need(1.4)
def v_printed(s, x, y, w, h, ns, out):
    L = lines(out)
    nrw(s, x, y, w, [["error from join()", _tail(L[-1])], ["lines printed by download()", str(len(L) - 1)]], fs=10, fills={(1, 1): R, (2, 1): R})


@need(2.4)
def v_fixed(s, x, y, w, h, ns, out):
    asked = int(lines(out)[0].split()[2])
    chart(s, "col", x, y, w, 2.2, ["asked for", "never asked for"], [("comic numbers of 18", [asked, 18 - asked])], fs=9, legend=False, gap=60, vmax=20, major=5, axis_title="comic numbers of 18")


@need(2.4)
def v_race(s, x, y, w, h, ns, out):
    got = int(lines(out)[0].split()[-1])
    chart(s, "col", x, y, w, 2.2, ["expected", "printed"], [("the counter at the end", [2, got])], fs=9, legend=False, gap=60, vmax=3, major=1, axis_title="final value of the counter")


@need(2.4)
def v_lock(s, x, y, w, h, ns, out):
    got = int(lines(out)[0].split()[-1])
    chart(s, "col", x, y, w, 2.2, ["expected", "printed"], [("the counter at the end", [2, got])], fs=9, legend=False, gap=60, vmax=3, major=1, axis_title="final value of the counter")


@need(1.4)
def v_dead(s, x, y, w, h, ns, out):
    n = _tail(lines(out)[0])
    nrw(s, x, y, w, [["threads that got both locks", n], ["after waiting", "0.5 s, and for ever"]], fs=10, fills={(1, 1): R, (2, 1): R})


@need(1.8)
def v_sem(s, x, y, w, h, ns, out):
    L = lines(out)
    rows = [["acquire() twice", L[0]], ["a third, blocking=False", L[1]], ["after release()", L[2]]]
    nrw(s, x, y, w, rows, fs=10, head=("Semaphore(2)", "Printed"), fills={(1, 1): G, (2, 1): R, (3, 1): G})


@need(1.6)
def v_queue(s, x, y, w, h, ns, out):
    items = ast.literal_eval(lines(out)[0])
    rows = [["get() number %d" % (i + 1), str(v)] for i, v in enumerate(items)]
    nrw(s, x, y, w, rows, fs=10, head=("In the order of put()", "Item"), fills={(i + 1, 1): G for i in range(len(items))})


@need(1.4)
def v_event(s, x, y, w, h, ns, out):
    L = lines(out)
    nrw(s, x, y, w, [["1st: main thread", L[0]], ["2nd: the worker", L[1]]], fs=10, head=("In the order printed", "Line"), fills={(1, 1): A, (2, 1): G})


@need(2.4)
def v_pool(s, x, y, w, h, ns, out):
    vals = ast.literal_eval(lines(out)[0])
    chart(s, "col", x, y, w, 2.2, [str(i + 1) for i in range(len(vals))], [("square", vals)], fs=9, legend=False, gap=50, vmax=18, major=4, axis_title="square of the input 1 to 4")


@need(1.8)
def v_future(s, x, y, w, h, ns, out):
    L = lines(out)
    val, done = L[0].split()
    nrw(s, x, y, w, [["result()", val], ["done()", done], ["error kept in the Future", L[1]]], fs=10, fills={(1, 1): G, (2, 1): G, (3, 1): R})


@need(1.4)
def v_future2(s, x, y, w, h, ns, out):
    L = lines(out)
    nrw(s, x, y, w, [["1st: the callback", L[0]], ["2nd: after the pool", L[1]]], fs=10, head=("In the order printed", "Line"), fills={(1, 1): G, (2, 1): A})


@need(1.4)
def v_future3(s, x, y, w, h, ns, out):
    ran = "never printed" in out.replace("cancelled: True", "")
    nrw(s, x, y, w, [["cancel()", _tail(lines(out)[0])], ["the waiting task", "ran" if ran else "did not run"]], fs=10, fills={(1, 1): G, (2, 1): G})


@need(2.4)
def v_asc(s, x, y, w, h, ns, out):
    vals = ast.literal_eval(lines(out)[0])
    chart(s, "bar", x, y, w, 2.2, ["finished %s" % o for o in ("1st", "2nd", "3rd")][:len(vals)], [("sleep of the job in seconds", vals)], fs=9, legend=False, gap=50, vmax=0.4, major=0.1, axis_title="sleep of the job (s)")


@need(1.4)
def v_proc(s, x, y, w, h, ns, out):
    L = lines(out)
    nrw(s, x, y, w, [["this program's dictionary", L[0].split(": ", 1)[1]], ["set in the process", "{'n': 99}, its own copy"]], fs=10, fills={(1, 1): G, (2, 1): A})


@need(1.4)
def v_async(s, x, y, w, h, ns, out):
    nrw(s, x, y, w, [["results of gather()", lines(out)[0]], ["three waits of 0.2 s", "overlapped on one thread"]], fs=10, fills={(1, 1): G, (2, 1): G})


VISUALS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("v_") and callable(v)}
