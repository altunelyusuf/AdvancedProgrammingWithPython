"""Chapter 25 deck examples, version 2.0.0 (SEN0414, Lineage 23): the 22 code examples of the deck "Threads", in slide order, in five parts. Each example teaches ONE sub-subject
and is a short program of at most 8 lines that runs as printed: no test-harness line (no child-program helper, no result holder named box, no repr() of the result), and
every printed value is one that does not depend on how long the program took. Every example is run by the generic builder 08-tooling/chapter_deck_build_v2_11_0.py with the
interpreter of the chapter (Python 3.14.6); its printed text is what the result slide shows. The hidden setup lines (lab25) give an example its own folder; the comic site is
replaced by a local stand-in (127.0.0.1) and xkcd.com is never contacted. Version 1.0.0 had 17 examples of 7 to 18 lines that taught three to eight things each."""
__version__ = "2.0.0"

LAB = ["from lab25_v1_0_0 import *", "begin()"]
DL = ["from lab25_v1_0_0 import *", "begin()", "serve()"]

EXAMPLES = [
    # ------------------------------------------------------------ part 1: what a thread is, and how to start, wait for and end one
    dict(id="shared", name="Threads share memory", title="A second thread changes the list of the first", part=1, visual="shared", layout="left",
         setup=LAB, concepts=["Multithreading", "threading", "threading.current_thread()"],
         groups=[(["import threading", "data = [0]", "def add():", "    data.append(threading.current_thread().name)",
                   "t = threading.Thread(target=add, name='worker')", "t.start(); t.join()", "print(data)"],
                  "The worker thread appended to the list that the main thread made: both use the same memory.")]),
    dict(id="gil", name="The global interpreter lock", title="The standard build has the lock", part=1, visual="gil", layout="left",
         setup=LAB, concepts=["The global interpreter lock", "The free-threaded build", "sys._is_gil_enabled()", "PYTHON_GIL=1"],
         groups=[(["import sys, sysconfig", "flag = sysconfig.get_config_var('Py_GIL_DISABLED')", "print('lock on:', sys._is_gil_enabled())", "print('free-threaded build:', flag)"],
                  "Python asks its own interpreter whether the global interpreter lock is on and whether it is the free-threaded build.")]),
    dict(id="iobound", name="Waiting overlaps, computing does not", title="Five waits of 0.2 s end together", part=1, visual="iobound", layout="left",
         setup=LAB, concepts=["time.sleep()", "Keeping Time, Scheduling Tasks, and Launching Programs"],
         groups=[(["import threading, time", "def wait():", "    time.sleep(0.2)", "ts = [threading.Thread(target=wait) for _ in range(5)]", "t0 = time.time()",
                   "for t in ts: t.start()", "for t in ts: t.join()", "print('five waits under 0.6 s:', time.time() - t0 < 0.6)"],
                  "Five threads wait at the same time, so the five waits take about 0.2 s and not 1 s.")]),
    dict(id="create", name="Creating a thread", title="target is the function; args and kwargs are its arguments", part=1, visual="create", layout="left",
         setup=LAB, concepts=["threading.Thread()", "target=takeANap", "Passing Arguments to the Thread's Target Function", "args=['Cats', 'Dogs', 'Frogs']", "kwargs={'sep': ' & '}"],
         groups=[(["import threading", "def greet(name, mark='.'):", "    print('Hello, ' + name + mark)",
                   "args, kw = ['Ada'], {'mark': '!'}", "t = threading.Thread(target=greet, args=args, kwargs=kw)", "t.start()", "t.join()"],
                  "The list args gives the positional arguments and the dictionary kwargs the keyword arguments of the target.")]),
    dict(id="startjoin", name="start() and join()", title="start() begins the thread; join() waits for its end", part=1, visual="startjoin", layout="left",
         setup=LAB, concepts=["threadObj.start()", "threadObj.join()", "threadDemo.py"],
         groups=[(["import threading, time", "def nap():", "    time.sleep(0.2); print('thread done')", "t = threading.Thread(target=nap)",
                   "t.start(); print('main goes on')", "t.join(); print('after join')"],
                  "The main thread goes on after start(); join() holds it until the thread has printed its line.")]),
    dict(id="once", name="A thread starts once", title="A second start() raises an error", part=1, visual="once", layout="left",
         setup=LAB, concepts=[],
         groups=[(["import threading", "def f(): pass", "t = threading.Thread(target=f)", "t.start(); t.join()", "try:", "    t.start()", "except RuntimeError as e:", "    print(e)"],
                  "A Thread object runs its target once; a new run needs a new Thread object.")]),
    dict(id="daemon", name="Daemon threads", title="A daemon thread does not keep the program alive", part=1, visual="daemon", layout="left",
         setup=LAB, concepts=["daemon=True"],
         groups=[(["import threading", "from time import sleep", "t = threading.Thread(target=sleep, args=[5], daemon=True)", "t.start()", "print('daemon:', t.daemon, '| alive:', t.is_alive())",
                   "print('the program ends now, it does not wait 5 s')"],
                  "The thread sleeps for 5 s, but as a daemon it is cut off when the main thread ends.")]),
    # ------------------------------------------------------------ part 2: the downloader
    dict(id="printed", name="The downloader as printed", title="The listing never starts the threads", part=2, visual="printed", layout="left",
         setup=LAB, concepts=["Project: Multithreaded XKCD Downloader", "Step 1: Modify the Program to Use a Function", "downloadXkcd()", "threadedDownloadXkcd.py"],
         groups=[(["from threading import Thread", "def download(start, end):", "    print('asking for', start, 'to', end)",
                   "t = Thread(target=download, args=(1, 9))", "try:", "    t.join()", "except RuntimeError as e:", "    print('join failed:', e)"],
                  "A Thread object is made, but without start() the function never runs, and join() raises an error.")]),
    dict(id="fixed", name="The downloader with start()", title="With start() it skips every tenth comic", part=2, visual="fixed", layout="left",
         setup=LAB, concepts=["Step 2: Create and Start Threads", "Step 3: Wait for All Threads to End"],
         groups=[(["from threading import Thread", "asked = []", "def download(start, end):", "    asked.extend(range(start, end))",
                   "a = Thread(target=download, args=(1, 9))", "b = Thread(target=download, args=(10, 19))",
                   "a.start(); b.start(); a.join(); b.join()", "print('asked for', len(asked), 'of 18 numbers')"],
                  "Each thread asks for the numbers of its range, but range(1, 9) stops at 8 and range(10, 19) at 18, so 9 and 19 are never asked for.")]),
    # ------------------------------------------------------------ part 3: threads that share data
    dict(id="race", name="A race condition", title="Two threads read 0 and both write 1", part=3, visual="race", layout="left",
         setup=LAB, concepts=["Concurrency Issues"],
         groups=[(["import threading, time", "n = [0]", "def add():", "    v = n[0]; time.sleep(0.05); n[0] = v + 1",
                   "a, b = [threading.Thread(target=add) for _ in range(2)]", "a.start(); b.start(); a.join(); b.join()", "print('two additions give', n[0])"],
                  "Both threads read 0 before either writes, so each writes 1 and one addition is lost.")]),
    dict(id="lock", name="A lock", title="A lock makes the read and the write one step", part=3, visual="lock", layout="left",
         setup=LAB, concepts=["threading.Lock", "threading.RLock"],
         groups=[(["import threading, time", "n, lock = [0], threading.Lock()", "def add():", "    with lock:", "        v = n[0]; time.sleep(0.05); n[0] = v + 1",
                   "a, b = [threading.Thread(target=add) for _ in range(2)]", "a.start(); b.start(); a.join(); b.join()", "print('two additions give', n[0])"],
                  "The with statement lets one thread at a time run the three steps, so both additions count.")]),
    dict(id="dead", name="A deadlock", title="Two locks in opposite orders wait for each other", part=3, visual="dead", layout="left",
         setup=LAB, concepts=[],
         groups=[(["import threading, time", "a, b, done = threading.Lock(), threading.Lock(), []", "def go(x, y):",
                   "    x.acquire(); time.sleep(0.1); y.acquire(); done.append(1)", "for p in ((a, b), (b, a)):",
                   "    threading.Thread(target=go, args=p, daemon=True).start()", "time.sleep(0.5)", "print('threads that got both locks:', len(done))"],
                  "Each thread takes one lock and then asks for the one the other holds; after 0.5 s no thread has both.")]),
    dict(id="sem", name="A semaphore", title="A Semaphore of 2 lets two acquirers in", part=3, visual="sem", layout="left",
         setup=LAB, concepts=["threading.Semaphore"],
         groups=[(["import threading", "s = threading.Semaphore(2)", "print(s.acquire(), s.acquire())", "print(s.acquire(blocking=False))", "s.release()",
                   "print(s.acquire(blocking=False))"],
                  "A Semaphore of 2 is a counter of 2: two acquires pass, the third finds none, and release() gives one back.")]),
    dict(id="queue", name="queue.Queue", title="A queue hands items from one thread to another", part=3, visual="queue", layout="left",
         setup=LAB, concepts=["queue", "queue.Queue"],
         groups=[(["import queue, threading", "q = queue.Queue()", "def producer():", "    for i in range(3): q.put(i * i)",
                   "threading.Thread(target=producer).start()", "print([q.get() for _ in range(3)])"],
                  "The producer thread puts three items in; the main thread gets them out in the same order, waiting when the queue is empty.")]),
    dict(id="event", name="An Event", title="An Event holds a thread until another sets it", part=3, visual="event", layout="left",
         setup=LAB, concepts=["threading.Event"],
         groups=[(["import threading", "go = threading.Event()", "def worker():", "    go.wait(); print('worker released')",
                   "t = threading.Thread(target=worker); t.start()", "print('main sets the event'); go.set(); t.join()"],
                  "The worker waits at go.wait(); it runs on only after the main thread has called go.set().")]),
    # ------------------------------------------------------------ part 4: pools of threads
    dict(id="pool", name="ThreadPoolExecutor", title="map() runs a function on every input in a pool", part=4, visual="pool", layout="left",
         setup=LAB, concepts=["concurrent.futures", "concurrent.futures.ThreadPoolExecutor()", "executor.map()", "max_workers"],
         groups=[(["from concurrent.futures import ThreadPoolExecutor", "def square(n):", "    return n * n", "with ThreadPoolExecutor(max_workers=3) as pool:",
                   "    print(list(pool.map(square, [1, 2, 3, 4])))"],
                  "Three worker threads share the four inputs; map() returns the results in the order of the inputs.")]),
    dict(id="future", name="A Future: result, done, exception", title="submit() returns a Future at once", part=4, visual="future", layout="left",
         setup=LAB, concepts=["executor.submit()", "future.result()"],
         groups=[(["from concurrent.futures import ThreadPoolExecutor", "with ThreadPoolExecutor(1) as pool:", "    f = pool.submit(pow, 2, 10)",
                   "    print(f.result(), f.done())", "    bad = pool.submit(int, 'x')", "    print(type(bad.exception()).__name__)"],
                  "result() waits for the value; the error of a call is kept in its Future and is read with exception().")]),
    dict(id="future2", name="A Future: callback", title="A callback receives the finished Future", part=4, visual="future2", layout="left",
         setup=LAB, concepts=[],
         groups=[(["from concurrent.futures import ThreadPoolExecutor", "def show(fu):", "    print('callback got', fu.result())",
                   "with ThreadPoolExecutor(1) as pool:", "    pool.submit(pow, 2, 5).add_done_callback(show)", "print('pool closed')"],
                  "add_done_callback() calls show() with the Future when the task is done, before the pool closes.")]),
    dict(id="future3", name="A Future: cancel", title="A task that has not started can be cancelled", part=4, visual="future3", layout="left",
         setup=LAB, concepts=[],
         groups=[(["import time", "from concurrent.futures import ThreadPoolExecutor", "with ThreadPoolExecutor(1) as pool:", "    pool.submit(time.sleep, 0.3)",
                   "    waiting = pool.submit(print, 'never printed')", "    print('cancelled:', waiting.cancel())"],
                  "The only worker is busy sleeping, so the second task waits; cancel() removes it before it runs.")]),
    dict(id="asc", name="as_completed", title="as_completed() gives each result when it is ready", part=4, visual="asc", layout="left",
         setup=LAB, concepts=[],
         groups=[(["import time", "from concurrent import futures", "def nap(s):", "    time.sleep(s); return s",
                   "with futures.ThreadPoolExecutor(3) as pool:", "    jobs = [pool.submit(nap, s) for s in (0.3, 0.1, 0.2)]",
                   "    print([f.result() for f in futures.as_completed(jobs)])"],
                  "The jobs were submitted as 0.3, 0.1, 0.2, and the results come in the order in which the jobs finished.")]),
    # ------------------------------------------------------------ part 5: processes and asyncio
    dict(id="proc", name="A process", title="A process changes only its own copy of the variables", part=5, visual="proc", layout="left",
         setup=LAB + ["import multiprocessing as _m", "_m.set_start_method('fork', force=True)"], concepts=["multiprocessing", "subprocess", "subprocess.Popen()", "ProcessPoolExecutor", "Launching Other Programs from Python"],
         groups=[(["import multiprocessing as mp", "data = {'n': 0}", "def change():", "    data['n'] = 99",
                   "if __name__ == '__main__':", "    p = mp.Process(target=change)", "    p.start(); p.join()", "    print('after the process:', data)"],
                  "The child process set n to 99 in its own copy; the dictionary of this program is unchanged.")]),
    dict(id="async", name="asyncio", title="asyncio overlaps waiting on one thread", part=5, visual="async", layout="left",
         setup=LAB, concepts=["asyncio", "asyncio.gather()", "asyncio.to_thread()", "InterpreterPoolExecutor", "concurrent.interpreters"],
         groups=[(["import asyncio", "async def pause(i):", "    await asyncio.sleep(0.2)", "    return i", "async def main():",
                   "    print(await asyncio.gather(pause(1), pause(2), pause(3)))", "asyncio.run(main())"],
                  "Three coroutines wait together on one thread; gather() returns their results in the order they were given.")]),
]

BY_ID = {e["id"]: e for e in EXAMPLES}


def code_lines(ex):
    return [l for g, _ in ex["groups"] for l in g]


def run_text(ex):
    """the hidden setup lines first (they give the example its own folder), then the shown code"""
    return "\n".join(ex.get("setup", []) + code_lines(ex)) + "\n"


def code_text(ex):
    return "\n".join(code_lines(ex)) + "\n"
