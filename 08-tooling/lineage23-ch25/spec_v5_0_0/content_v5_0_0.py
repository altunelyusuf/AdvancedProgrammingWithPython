"""Chapter 25 deck content, version 5.0.0 (SEN0414, Lineage 23): the words of the deck "Threads". Every sub-subject of the chapter has its own concept slide, titled "Concept: ..." and placed
before its example: a one-sentence definition (IN SHORT) and a few rows that say what the parts are and do, when to use the tool and what goes wrong; the full explanation in sentences
is in the notes of the slide. No everyday comparison is used anywhere. The stories, the recorded timings, the five interpreters and the resources are those of version 4.0.0.
Slide order: 1 title, 2 route, 3 questions, then five parts, the two tables, practice, summary, resources. The notes are in notes_v5_0_0.py."""
__version__ = "5.0.0"
import content_v4_0_0 as OLD

STORIES = dict(OLD.STORIES)
STORIES["dijkstra"] = dict(OLD.STORIES["dijkstra"], prose=[
    "Edsger W. Dijkstra, a Dutch computer scientist, invented the semaphore in 1962 or 1963.",
    "He and his team were then developing an operating system for the Electrologica X8, which became known as the THE multiprogramming system.",
    "The picture shows him. The Semaphore of the example is the same counter: two acquires pass, and the third waits for a release."])
STORIES["munroe"] = dict(OLD.STORIES["munroe"], prose=[x.replace("The downloader of this part works like the book's project, but a local stand-in answers and xkcd.com is never contacted.", "The downloader examples of this part are a short form of the book's project; the real xkcd.com is never contacted.") for x in OLD.STORIES["munroe"]["prose"]])
COMPARES = OLD.COMPARES
RESOURCES, RESOURCES_SUB, RESOURCES_TAKEAWAY, RESOURCES_ROWS = OLD.RESOURCES, OLD.RESOURCES_SUB, OLD.RESOURCES_TAKEAWAY, OLD.RESOURCES_ROWS

PARTS = {
    1: ("Part 1: Starting, waiting and ending threads", "What a thread is, why the lock matters, and how to start, wait for and end one", [
        ("shared", "Threads share the memory of their program"), ("gil", "The global interpreter lock lets one thread run Python code at a time"),
        ("create", "target, args and kwargs make a thread; start() and join() run and wait for it")]),
    2: ("Part 2: The multithreaded downloader", "Threads that ask for ranges of comic numbers", [
        ("printed", "The printed listing never calls start(): the function never runs, and join() raises"),
        ("fixed", "With start() two threads ask for 16 of 18 numbers")]),
    3: ("Part 3: Threads that share data", "Races, locks, deadlocks, semaphores, queues and events", [
        ("race", "Two threads read 0 and both write 1 without a lock"), ("lock", "A lock makes the read and the write one step"),
        ("queue", "A queue hands items over and an Event gives a signal")]),
    4: ("Part 4: Pools of threads", "A pool starts and reuses threads; a Future carries the result or the error back", [
        ("pool", "map() keeps the order of the inputs"), ("future", "A Future can be read, given a callback or cancelled"),
        ("asc", "as_completed() gives the results in the order of finishing")]),
    5: ("Part 5: Processes, asyncio and choosing a tool", "Programs of their own, tasks on one thread, and the recorded measurements", [
        ("proc", "A process has its own copy of the variables"), ("async", "asyncio overlaps waiting on one thread")]),
}

PLAN = [("title",), ("route",), ("questions",),
        ("divider", 1), ("analogy", "C1"), ("code", "shared"), ("analogy", "C2"), ("code", "gil"), ("analogy", "C3"), ("code", "iobound"), ("analogy", "C4"), ("code", "create"),
        ("analogy", "C5"), ("code", "startjoin"), ("code", "once"), ("analogy", "C6"), ("code", "daemon"),
        ("divider", 2), ("analogy", "A2"), ("story", "munroe"), ("code", "printed"), ("code", "fixed"),
        ("divider", 3), ("analogy", "C7"), ("story", "therac"), ("code", "race"), ("analogy", "C8"), ("code", "lock"), ("analogy", "C9"), ("code", "dead"), ("story", "dijkstra"),
        ("analogy", "C10"), ("code", "sem"), ("analogy", "C11"), ("code", "queue"), ("analogy", "C12"), ("code", "event"),
        ("divider", 4), ("analogy", "C13"), ("story", "blackout"), ("code", "pool"), ("analogy", "C14"), ("code", "future"), ("code", "future2"), ("code", "future3"),
        ("analogy", "C15"), ("code", "asc"),
        ("divider", 5), ("analogy", "C16"), ("story", "athlon"), ("code", "proc"), ("analogy", "A5i"), ("analogy", "C17"), ("code", "async"),
        ("compare", "record"), ("compare", "envs"), ("practice",), ("summary",), ("resources",)]

ROUTE_RUNS = {1: "threads share memory, the lock, creating, start, join, daemons", 2: "the downloader as printed and with start()",
              3: "races, locks, deadlock, semaphores, queues, events", 4: "pools, futures, callbacks, cancelling, as_completed",
              5: "processes, asyncio, the recorded measurements"}
ROUTE_TAIL = ("Summary and links", "what to remember, where next")

QUESTIONS = [
    ("1", "What does a program need to start, wait for and end threads, and where does the book's downloader go wrong?", "Parts 1 and 2 answer it; the summary repeats it on slide %d.", "summary"),
    ("2", "When do threads lose updates or wait for ever, and which tool fits which work: threads, a pool, processes or asyncio?", "Parts 3 to 5 answer it; the table on slide %d and the questions on slide %d close it.", [("compare", "record"), ("practice",)]),
]
QUESTIONS_TAKEAWAY = "Each sub-subject has a concept slide before its example; read the concept first."

BOX_LABEL = "IN SHORT"
TABLE_HEAD = "What it is and does"
CONCEPTS_TAIL = "each explained in plain words"

ANALOGIES = [
    ("C1", "Concept: Threads and shared memory", "A thread is a path of execution inside a program, and all the threads of a program share its memory.", [
        ("Multithreading", "Several threads in one process."),
        ("threading", "The module that makes threads."),
        ("threading.current_thread()", "Returns the running thread; the first is MainThread."),
        ("Shared memory", "All threads change the same variables; fast, and the source of races."),
        ("Goes wrong when", "Two threads change one value at once."),
    ]),
    ("C2", "Concept: The global interpreter lock", "The global interpreter lock (GIL) lets one thread run Python code at a time.", [
        ("The global interpreter lock", "One lock in CPython; a thread needs it to run Python code."),
        ("The free-threaded build", "Python 3.13 and later without the lock."),
        ("sys._is_gil_enabled()", "Tells whether the lock is on."),
        ("PYTHON_GIL=1", "Switches the lock on in that build."),
        ("Goes wrong when", "A program trusts the lock to make n += 1 safe."),
    ]),
    ("C3", "Concept: I/O-bound and CPU-bound work", "Threads help when a program waits, not when it only computes.", [
        ("I/O-bound work", "Mostly waiting; the lock is released, so waits overlap."),
        ("CPU-bound work", "Mostly computing; one thread at a time, so no speed-up."),
        ("time.sleep()", "Waits without the processor; the examples use it."),
        ("Keeping Time, Scheduling Tasks, and Launching Programs", "The chapter heading."),
        ("Goes wrong when", "Threads do CPU-bound work: no speed-up."),
    ]),
    ("C4", "Concept: Creating a thread", "threading.Thread() makes a thread object; target is its function, and args and kwargs are its arguments.", [
        ("threading.Thread()", "Makes the object; nothing runs until start()."),
        ("target=takeANap", "The function to run, written without brackets."),
        ("Passing Arguments to the Thread's Target Function", "Section on args and kwargs."),
        ("args=['Cats', 'Dogs', 'Frogs']", "A list of positional arguments."),
        ("kwargs={'sep': ' & '}", "A dictionary of keyword arguments."),
        ("Goes wrong when", "target=f() with brackets runs f at once."),
    ]),
    ("C5", "Concept: start() and join()", "start() runs the target on a new thread and returns at once; join() waits until that thread has ended.", [
        ("threadObj.start()", "Begins the thread; it can be called once for each Thread object."),
        ("threadObj.join()", "Waits for the end; join(0.1) waits at most 0.1 s."),
        ("threadDemo.py", "The book's first program: a function that sleeps and prints, run on a thread."),
        ("It goes wrong when", "start() is never called: nothing runs, and join() raises RuntimeError."),
    ]),
    ("C6", "Concept: Daemon threads in the background", "A daemon thread is a background thread that is cut off when the last normal thread ends.", [
        ("daemon=True", "Marks the thread as a daemon; it must be set before start()."),
        ("Use it for", "Background work that may be dropped, such as a clock or a log writer."),
        ("It goes wrong when", "The daemon holds a file or a lock: it is stopped without cleanup."),
    ]),
    ("C7", "Concept: Race conditions and lost updates", "A race condition is a result that depends on which thread runs first; the usual form is the lost update.", [
        ("Concurrency Issues", "The book's section on threads that change the same variable."),
        ("Lost update", "Two threads read 0, each adds 1, and both write 1: one addition disappears."),
        ("Why it hides", "It needs a rare timing, so tests pass and the program fails later."),
    ]),
    ("C8", "Concept: Lock, one thread at a time", "A Lock lets one thread at a time run a block, so a read and a write become one step.", [
        ("threading.Lock", "One holder at a time; acquire() takes it, release() gives it back."),
        ("with lock:", "Releases at the end of the block, even after an error."),
        ("threading.RLock", "Its holder may retake it; a plain Lock then deadlocks."),
        ("Goes wrong when", "A thread never releases it: the others wait for ever."),
    ]),
    ("C9", "Concept: Deadlock, threads that wait for ever", "A deadlock is a state in which threads wait for each other for ever, because each holds what another needs.", [
        ("Two locks", "Thread 1 holds A and wants B; thread 2 holds B and wants A; neither goes on."),
        ("Prevention", "Take the locks in the same order everywhere, or give acquire() a timeout."),
        ("Sign", "The program stops printing and uses no processor, but does not end."),
    ]),
    ("C10", "Concept: Semaphore, a counter of threads", "A Semaphore is a counter that lets a fixed number of threads into a block at the same time.", [
        ("threading.Semaphore", "Semaphore(2) lets two pass; the next waits for release()."),
        ("Use it for", "Limiting a shared resource, such as connections."),
        ("Lock and Semaphore", "A Lock behaves as a Semaphore of 1 that only its holder releases."),
        ("Goes wrong when", "Releases and acquires do not match."),
    ]),
    ("C11", "Concept: queue.Queue hands items over", "A queue.Queue hands items from the threads that produce them to the threads that use them, and it does its own locking.", [
        ("queue", "The standard module of queues that threads share."),
        ("queue.Queue", "First in, first out: put() adds an item, and get() waits until an item is there."),
        ("Use it for", "Producers and consumers: threads share items and not variables."),
        ("Goes wrong when", "get() waits on a queue that no thread fills."),
    ]),
    ("C12", "Concept: Event, a signal between threads", "An Event is a flag that threads wait on until another thread sets it.", [
        ("threading.Event", "wait() blocks until set() is called; clear() lowers the flag again."),
        ("Use it for", "A start signal for many threads, or a request to stop."),
        ("Event and Lock", "An Event gives a signal; a Lock protects data."),
        ("Goes wrong when", "set() is never called, so the waiting threads block for ever."),
    ]),
    ("C13", "Concept: ThreadPoolExecutor, a pool of threads", "A ThreadPoolExecutor starts a fixed number of worker threads and reuses them for many tasks.", [
        ("concurrent.futures", "The module with the pools."),
        ("concurrent.futures.ThreadPoolExecutor()", "The worker pool; the with statement shuts it down."),
        ("max_workers", "The number of workers; the default is CPUs plus 4, at most 32."),
        ("executor.map()", "Calls a function for every input; results come in input order."),
        ("Goes wrong when", "A task's error stays hidden until result() is called."),
    ]),
    ("C14", "Concept: Future, a result not ready yet", "A Future stands for a result not ready yet; submit() returns it.", [
        ("executor.submit()", "Starts one call and returns its Future."),
        ("future.result()", "Waits and returns the value, or raises its error."),
        ("done() and cancel()", "done() tells if the call ended; cancel() stops one not started."),
        ("add_done_callback()", "Calls a function with the Future when done."),
        ("Goes wrong when", "cancel() on a running call returns False."),
    ]),
    ("C15", "Concept: as_completed, results as they finish", "as_completed() gives the Futures in the order in which they finish, not the order in which they were submitted.", [
        ("map()", "Results in the order of the inputs; a slow first call holds up the others."),
        ("as_completed()", "Gives each Future as soon as it is done."),
        ("Use it for", "Showing results early, or stopping at the first answer."),
        ("Goes wrong when", "The first answer arrives, but the other calls keep running."),
    ]),
    ("C16", "Concept: Processes with their own memory", "A process is a program with its own memory, its own lock and no shared variables.", [
        ("multiprocessing", "Runs a function in another process, on its own copy of the variables."),
        ("ProcessPoolExecutor", "A pool of worker processes."),
        ("subprocess", "Starts other programs."),
        ("subprocess.Popen()", "Starts a program and returns at once."),
        ("Launching Other Programs from Python", "The book's last section."),
        ("Goes wrong when", "A changed variable never reaches the parent."),
    ]),
    ("A5i", "Sub-interpreters: a pool new in Python 3.14", "A sub-interpreter is an interpreter inside the process, with its own variables and its own lock.", [
        ("InterpreterPoolExecutor", "A pool whose workers are sub-interpreters, new in Python 3.14."),
        ("concurrent.interpreters", "The module for sub-interpreters, new in Python 3.14."),
    ]),
    ("C17", "Concept: asyncio, tasks on one thread", "asyncio runs many tasks on one thread; at an await a task gives way.", [
        ("asyncio", "The module for tasks that overlap their waiting."),
        ("asyncio.gather()", "Runs several awaitable calls together and returns their results in order."),
        ("asyncio.to_thread()", "Runs a blocking call on a worker thread, so the event loop stays free."),
        ("It goes wrong when", "A blocking call such as time.sleep() stalls all tasks."),
    ]),
    ("A2", "The multithreaded XKCD downloader project", "The book's project downloads comics with threads: a function, one thread for each range, and a join for every thread.", [
        ("Project: Multithreaded XKCD Downloader", "A program that downloads many comic pages and their images, with one thread for each range."),
        ("Step 1: Modify the Program to Use a Function", "The download loop becomes a function with a start and an end number."),
        ("downloadXkcd()", "The function that gets the pages from a start to an end and saves their images."),
        ("Step 2: Create and Start Threads", "One thread is made for each range and started."),
        ("Step 3: Wait for All Threads to End", "join() is called for every thread, so the program ends after all are done."),
        ("threadedDownloadXkcd.py", "The book's file name of the finished project."),
    ]),
]

TAKEAWAY = {
    "shared": "Threads of one program read and change the same variables.",
    "gil": "The standard build has the lock; the free-threaded build can drop it.",
    "iobound": "Threads overlap waiting; they do not speed up computing.",
    "create": "args is a list, kwargs a dictionary; the target has no brackets.",
    "startjoin": "start() begins the thread; join() waits for its end.",
    "once": "A Thread object starts once; a second start() raises.",
    "daemon": "A daemon thread is cut off when the program ends.",
    "printed": "Without start() no request is made, and join() raises.",
    "fixed": "With start() each range skips its end number.",
    "race": "Without a lock both threads write 1; one addition is lost.",
    "lock": "With a lock both additions count and the result is 2.",
    "dead": "Two locks taken in opposite orders leave both threads waiting.",
    "sem": "A Semaphore of 2 lets two acquires pass and no more.",
    "queue": "A queue hands items over in order; get() waits for them.",
    "event": "An Event holds a thread until set() is called.",
    "pool": "map() keeps the order of the inputs.",
    "future": "result() returns the value or raises the error of the call.",
    "future2": "A callback receives the finished Future.",
    "future3": "A task that has not started can be cancelled.",
    "asc": "as_completed() gives the results in the order of finishing.",
    "proc": "A process changes only its own copy of the variables.",
    "async": "await overlaps waiting; a blocking call stalls every task.",
}

SUMMARY_ANALOGY = "Four claims: start and join, lock shared data, use a pool, know which tool fits."
SUMMARY_POINTS = [
    "A thread runs only after start(), and join() waits for it; the printed downloader never calls start().",
    "Threads share memory, so a shared counter needs a lock; a semaphore, an event and a queue order the threads that wait.",
    "A pool starts and reuses threads, and a Future carries the result or the error back.",
    "Threads overlap waiting; only the free-threaded build sped up CPU work.",
]
SUMMARY_TAKEAWAY = "Two questions of slide 3: how threads start, wait and end; which tool fits which work."
PRACTICE_SUB = "Use the concept slide and the example of each sub-subject"
PRACTICE_ANALOGY = "Each practice question has a short answer; run the code on the chapter page to check it."
PRACTICE = [
    "What happens at join() when start() was never called, and in which order do the lines of the start and join example appear?",
    "What does the race example print without and with a lock, and what does an RLock allow that a Lock does not?",
    "How many acquires pass a Semaphore of 2, and what does get() do on an empty queue?",
    "In which order do map() and as_completed() give their results, and what does result() do with an error?",
    "Which build lost updates in the record, why is a blocking call a problem in asyncio, and which tool fits waiting for answers from a site?",
]
PRACTICE_TAKEAWAY = "Run the examples on the chapter page to check each answer."
