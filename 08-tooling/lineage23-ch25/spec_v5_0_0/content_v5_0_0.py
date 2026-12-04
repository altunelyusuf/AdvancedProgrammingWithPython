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
COMPARES = OLD.COMPARES
RESOURCES, RESOURCES_SUB, RESOURCES_TAKEAWAY, RESOURCES_ROWS = OLD.RESOURCES, OLD.RESOURCES_SUB, OLD.RESOURCES_TAKEAWAY, OLD.RESOURCES_ROWS

PARTS = {
    1: ("Part 1: Starting, waiting and ending threads", "What a thread is, why the lock matters, and how to start, wait for and end one", [
        ("shared", "Threads share the memory of their program"), ("gil", "The global interpreter lock lets one thread run Python code at a time"),
        ("create", "target, args and kwargs make a thread; start() and join() run and wait for it")]),
    2: ("Part 2: The multithreaded downloader", "One thread for each range of ten comics, against a local stand-in site", [
        ("printed", "The printed listing never calls start(): no request, and join() raises"),
        ("fixed", "With start() the program asks for 125 of 139 numbers")]),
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
        ("Multithreading", "Several threads in one process, so one part of a program can work while another waits."),
        ("threading", "The standard module that makes and controls threads."),
        ("threading.current_thread()", "Returns the thread that runs this line; the first thread is called MainThread."),
        ("Shared memory", "All threads read and change the same variables, which is fast and the source of races."),
    ]),
    ("C2", "Concept: The global interpreter lock", "The global interpreter lock, the GIL, lets only one thread run Python code at a time in the standard build.", [
        ("The global interpreter lock", "One lock inside CPython; a thread needs it to run Python code."),
        ("The free-threaded build", "Python 3.13 and later without the lock: threads run Python code together."),
        ("sys._is_gil_enabled()", "Tells whether the lock is on."),
        ("PYTHON_GIL=1", "Switches the lock on in the free-threaded build."),
    ]),
    ("C3", "Concept: I/O-bound and CPU-bound work", "Threads help when a program waits for something outside Python, not when it only computes.", [
        ("I/O-bound work", "Mostly waiting for a network, disk or timer; the lock is released, so waits overlap."),
        ("CPU-bound work", "Mostly computing in Python; one thread computes at a time, so threads give no speed-up."),
        ("time.sleep()", "Waits without using the processor; the examples use it as a wait."),
        ("Keeping Time, Scheduling Tasks, and Launching Programs", "The heading of the book's chapter."),
    ]),
    ("C4", "Concept: Creating a thread", "threading.Thread() makes a thread object; target is its function, and args and kwargs are its arguments.", [
        ("threading.Thread()", "Makes the thread object; nothing runs until start()."),
        ("target=takeANap", "The function to run, written without brackets."),
        ("Passing Arguments to the Thread's Target Function", "The book's section on args and kwargs."),
        ("args=['Cats', 'Dogs', 'Frogs']", "A list of positional arguments."),
        ("kwargs={'sep': ' & '}", "A dictionary of keyword arguments."),
    ]),
    ("C5", "Concept: start() and join()", "start() runs the target on a new thread and returns at once; join() waits until that thread has ended.", [
        ("threadObj.start()", "Begins the thread; it can be called once for each Thread object."),
        ("threadObj.join()", "Waits for the end; join(0.1) waits at most 0.1 s."),
        ("threadDemo.py", "The book's first program: a function that sleeps and prints, run on a thread."),
        ("It goes wrong when", "start() is never called: nothing runs, and join() raises RuntimeError."),
    ]),
    ("C6", "Concept: Daemon threads in the background", "A daemon thread is a background thread that does not keep the program alive; it is cut off when the last normal thread ends.", [
        ("daemon=True", "Marks the thread as a daemon; it must be set before start()."),
        ("Use it for", "Background work that may be dropped, such as a clock or a log writer."),
        ("It goes wrong when", "The daemon holds a file or a lock, because it is stopped without cleaning up."),
    ]),
    ("C7", "Concept: Race conditions and lost updates", "A race condition is a result that depends on which thread runs first; the usual form is the lost update.", [
        ("Concurrency Issues", "The book's section on threads that change the same variable."),
        ("Lost update", "Two threads read 0, each adds 1, and both write 1: one addition disappears."),
        ("Why it hides", "It needs a rare timing, so tests pass and the program fails later."),
    ]),
    ("C8", "Concept: Lock, one thread at a time", "A Lock lets one thread at a time run a block of code, so a read and a write of shared data become one step.", [
        ("threading.Lock", "Held by one thread at a time; acquire() takes it and release() gives it back."),
        ("with lock:", "Takes the lock and releases it at the end of the block, also after an error."),
        ("threading.RLock", "A lock that the thread holding it may take again without waiting."),
    ]),
    ("C9", "Concept: Deadlock, threads that wait for ever", "A deadlock is a state in which threads wait for each other for ever, because each holds what another needs.", [
        ("Two locks", "Thread 1 holds A and wants B; thread 2 holds B and wants A; neither goes on."),
        ("Prevention", "Take the locks in the same order everywhere, or give acquire() a timeout."),
        ("Sign", "The program stops printing and uses no processor, but does not end."),
    ]),
    ("C10", "Concept: Semaphore, a counter of threads", "A Semaphore is a counter that lets a fixed number of threads into a block at the same time.", [
        ("threading.Semaphore", "Semaphore(2) lets two acquirers pass; the next waits until release() is called."),
        ("Use it for", "Limiting a shared resource, such as three connections to one server."),
        ("Lock and Semaphore", "A Lock is a Semaphore of 1."),
    ]),
    ("C11", "Concept: queue.Queue hands items over", "A queue.Queue hands items from the threads that produce them to the threads that use them, and it does its own locking.", [
        ("queue", "The standard module of queues that threads share."),
        ("queue.Queue", "First in, first out: put() adds an item, and get() waits until an item is there."),
        ("Use it for", "Producers and consumers: threads share items and not variables."),
    ]),
    ("C12", "Concept: Event, a signal between threads", "An Event is a flag that threads wait on until another thread sets it.", [
        ("threading.Event", "wait() blocks until set() is called; clear() lowers the flag again."),
        ("Use it for", "A start signal for many threads, or a request to stop."),
        ("Event and Lock", "An Event gives a signal; a Lock protects data."),
    ]),
    ("C13", "Concept: ThreadPoolExecutor, a pool of threads", "A ThreadPoolExecutor starts a fixed number of worker threads and reuses them for many tasks.", [
        ("concurrent.futures", "The standard module with thread pools and process pools."),
        ("concurrent.futures.ThreadPoolExecutor()", "The pool of worker threads; the with statement shuts it down."),
        ("max_workers", "The number of worker threads; the default is the number of CPUs plus 4, at most 32."),
        ("executor.map()", "Calls a function for every input; the results come back in the order of the inputs."),
    ]),
    ("C14", "Concept: Future, a result not ready yet", "A Future stands for a result that is not ready yet; submit() returns it at once.", [
        ("executor.submit()", "Starts one call on the pool and returns its Future."),
        ("future.result()", "Waits for the call and returns its value, or raises its error."),
        ("done() and cancel()", "done() tells whether the call has ended; cancel() stops a call that has not started."),
        ("add_done_callback()", "Calls a function with the Future when the call is done."),
    ]),
    ("C15", "Concept: as_completed, results as they finish", "as_completed() gives the Futures in the order in which they finish, not the order in which they were submitted.", [
        ("map()", "Results in the order of the inputs; a slow first call holds up the others."),
        ("as_completed()", "Gives each Future as soon as it is done."),
        ("Use it for", "Showing results early, or stopping at the first answer."),
    ]),
    ("C16", "Concept: Processes with their own memory", "A process is a program of its own with its own memory: it has its own lock and shares no variables.", [
        ("multiprocessing", "Runs a function in another process; it changes its own copy of the variables."),
        ("ProcessPoolExecutor", "A pool of worker processes."),
        ("subprocess", "The module that starts other programs."),
        ("subprocess.Popen()", "Starts a program and returns at once."),
        ("Launching Other Programs from Python", "The last section of the book's chapter."),
    ]),
    ("A5i", "Sub-interpreters: a pool new in Python 3.14", "A sub-interpreter is an interpreter inside the process, with its own variables and its own lock.", [
        ("InterpreterPoolExecutor", "A pool whose workers are sub-interpreters, new in Python 3.14."),
        ("concurrent.interpreters", "The module for sub-interpreters, new in Python 3.14."),
    ]),
    ("C17", "Concept: asyncio, tasks on one thread", "asyncio runs many tasks on one thread; a task gives way at each await, so waiting overlaps without more threads.", [
        ("asyncio", "The standard module for tasks that overlap their waiting on one thread."),
        ("asyncio.gather()", "Runs several awaitable calls together and returns their results in order."),
        ("asyncio.to_thread()", "Runs a blocking call on a worker thread, so the event loop stays free."),
        ("It goes wrong when", "A task calls a blocking function such as time.sleep(), and all tasks stall."),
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
    "fixed": "With start() the ranges skip every tenth number.",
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
