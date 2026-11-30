import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"start a second thread","The main thread keeps going.","Which line prints first after start()?",
 "A thread is made with a target function and started.","The main program prints End of program before the thread wakes up.","join() waits for the thread; the helper thread has its own name and active_count is 2.",
 "target and start().","Main goes on.","join() waits.","Thread-2 (f).","First after start()?")
cs(8,"pass arguments to a thread","args is a list, kwargs a dictionary.","Is the thread alive afterwards?",
 "args holds the positional arguments; kwargs holds the named ones.","The sep value changes how print joins the words.","A call written as the target runs at once, not in a thread; alive is False.",
 "args and kwargs.","sep changes output.","Call runs at once.","Pass the function.","Alive afterwards?")
cs(9,"start a thread only once","A second start() raises RuntimeError.","Where does a thread error go?",
 "A finished thread cannot be started again.","RuntimeError says threads can only be started once.","An error inside a thread goes to the hook; the main thread continues.",
 "One start only.","RuntimeError.","Hook gets the error.","Main continues.","Where does it go?")
cs(10,"wait with join()","join() can have a timeout.","What does join(0.1) return?",
 "A thread sleeps for 0.6 seconds; join(0.1) waits at most 0.1.","It returns None while the thread is still alive.","join() without a limit waits to the end; a thread never started cannot be joined.",
 "Thread sleeps 0.6.","join(0.1): None.","Not started: error.","Timeout gives None.","join(0.1) returns?")
cs(11,"end the program with daemon threads","A daemon thread does not keep the program alive.","Does late print?",
 "A child program starts a thread with daemon True and with False.","With True only end is printed; with False late is printed too.","The daemon flag cannot be set on a thread that is running.",
 "Two child programs.","True: end only.","Running: RuntimeError.","Daemon is set before.","Does late print?")
cs(15,"see the listing that never starts","Created is not started.","How many pages were requested?",
 "Fourteen threads are created for ranges of ten comics each.","Only join() is called; no thread was started.","join() raises RuntimeError and no page was requested.",
 "14 threads created.","join without start.","0 pages requested.","Forgot start().","Pages requested?")
cs(16,"start the threads and find the gaps","The listing skips every tenth comic.","How many were never requested?",
 "Each thread gets a range of ten, but the ranges start at i.","start() and join() run all fourteen threads.","125 pages were requested; 14 were never requested: 9, 19, 29 and so on.",
 "Ranges of ten.","start and join.","125; 14 missing.","Off by one.","Never requested?")
cs(20,"see a race with and without a lock","Both threads read 0.","What is the result without a lock?",
 "Two threads each read a number, wait and write it plus one.","Without a lock both read 0 and both write 1.","With a lock the read and the write are one step: the result is 2.",
 "Read, wait, write.","No lock: 1.","Lock: 2.","A race condition.","Result without lock?")
cs(21,"count safely with a lock","with lk makes it one step.","Can a Lock be taken twice?",
 "Four threads add 1 a hundred thousand times each, always inside a lock.","The total is exactly 400000.","A Lock cannot be taken again by its owner; an RLock can.",
 "with lk: add.","400000 exactly.","Lock: False; RLock: True.","Use with.","Lock twice?")
cs(22,"see a deadlock","Opposite order waits for ever.","Are the threads alive?",
 "Two locks are taken in opposite orders by two threads.","Each thread holds one lock and waits for the other.","After 0.5 seconds both threads are still alive.",
 "Opposite orders.","Each waits for the other.","Both alive.","Same order avoids it.","Alive?")
cs(24,"limit threads with a semaphore","The limit is the number of places.","How many get in at once?",
 "A BoundedSemaphore lets only a given number of threads in.","Six threads try; the most inside at once is counted.","Semaphore of 2 lets 2 in; a semaphore of 6 lets all 6 in.",
 "Limit of places.","Six try.","2 and 6.","Count the maximum.","Most inside?")
cs(25,"hand over items and signal","A queue hands items over in order.","What does wait() do?",
 "A consumer thread reads from a queue until it gets None.","The five items arrive in order: 0 to 4.","An Event makes a thread wait until set() is called; before set() nothing is seen.",
 "Consumer reads queue.","Items in order.","Event: wait, then woke.","None ends it.","wait() does?")
cs(29,"collect results from a pool","map keeps the input order.","Which order does as_completed give?",
 "A pool of three threads runs f, which sleeps less for bigger n.","map returns the results in input order: 0, 1, 2.","as_completed gives the finished order: 2, 1, 0; names and the default size follow.",
 "Pool of three.","map: input order.","as_completed: 2, 1, 0.","CPUs set default.","as_completed order?")
cs(30,"get an error from a Future","The error waits in the Future.","What does result() do?",
 "A task that raises is submitted to a pool.","exception() returns the error; result() raises it again.","shutdown with cancel_futures cancels 4 of 5 waiting tasks; 1 ran.",
 "Task raises.","exception(); result().","4 cancelled; 1 ran.","Error is kept.","result() does?")
cs(35,"ask whether the GIL is on","The standard build has the lock.","What does free-threaded print?",
 "sys._is_gil_enabled() tells whether the lock is on.","The standard build prints True; its flag is 0.","A free-threaded build prints False; PYTHON_GIL=1 turns it on.",
 "Ask the flag.","Standard: True.","Free-threaded: False.","Env var sets it.","Free-threaded prints?")
cs(36,"compare a process with a thread","A process has its own copy.","Which one changes d?",
 "A child process and a thread each update the same dictionary.","The child process changes its own copy; the thread changes d to 99.","The start method here is forkserver; poll() is None while the child runs.",
 "Process and thread.","Process: own copy.","Thread: shared.","poll() None.","Which changes d?")
cs(37,"overlap waiting with asyncio","await lets others run.","Which version is fast?",
 "Five tasks each wait 0.2 seconds, with await and with time.sleep.","With await they finish under 0.6 seconds; time.sleep blocks the loop.","asyncio.to_thread() puts a blocking call in a thread: under 0.6 seconds again.",
 "await versus sleep.","await: fast.","to_thread: fast.","Blocking stops all.","Which is fast?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={"16":[["frame",1.13,1.95],["result picture",1.16,1.89],["visual note",3.1,0.22],["table",3.34,0.46,6]]})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
