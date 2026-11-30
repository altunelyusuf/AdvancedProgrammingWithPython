import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"turn a date into the epoch count","The 32-bit end is in 2038.","What does second 0 print?",
 "timegm() turns a UTC date into the seconds counted from 1 January 1970, 00:00 UTC.","Second 0 is the epoch; 2**31 - 1 is the last second a signed 32-bit counter holds.","One second later the counter wraps to the most negative number: December 1901.",
 "timegm: date to count.","0 is 1970; 2**31-1 is 2038.","Wraps to 1901.","32 bits end in 2038.","Second 0 prints?")
cs(8,"compare the three clocks","Only monotonic clocks suit durations.","Which clock can be set by hand?",
 "get_clock_info() tells whether a clock only moves forward and whether the system can set it.","Two lists stand in for clocks: a wall clock set back gives a negative difference.","To time a duration, use a monotonic clock and compare with a bound.",
 "get_clock_info().","Lists stand in for clocks.","Monotonic for durations.","time() can be set.","Which can be set?")
cs(10,"see what sleep() promises","sleep() promises a minimum only.","What does sleep() return?",
 "sleep() pauses at least the time asked and returns None.","A loop that sleeps after its work adds the work to every round; a fixed tick does not.","3600 rounds drift by about 72 seconds; the fixed tick does not.",
 "Pause at least 0.2.","Work adds to each round.","Drift: 3670.98 vs 3599.0.","Minimum, not exact.","Returns?")
cs(11,"build a stopwatch with laps","Each lap is the clock minus the last lap.","What is lap 2 in total?",
 "A list holds the time, so key presses can be simulated; the real program calls time.time().","Each press adds a gap to the clock; a lap is the clock minus the last lap.","The total is the clock minus the start: 3.56, 8.63, 17.68, 19.11.",
 "A list as clock.","Lap = clock - last.","Total = clock - start.","Gaps are simulated.","Total at lap 2?")
cs(15,"do timedelta arithmetic","A timedelta has no months.","What are the .seconds?",
 "A timedelta stores days, seconds and microseconds: 36548 seconds remain besides 11 days.","There is no month or year unit: their lengths vary.","Thirty years of 365 days are 7 days short of thirty calendar years.",
 "Days, seconds.","No months.","Leap days missing.","seconds is a part.","What are .seconds?")
cs(16,"write a moment as text","%j is the day of the year.","What is %w for Tuesday?",
 "strftime() writes a moment as text; each % directive stands for a part.","12-hour clock, names of weekday and month, day of the year, weekday number.","isoformat() and fromisoformat() store a moment as text and read it back.",
 "strftime directives.","04:29 PM; day 307.","ISO pair round trip.","%w: Sunday is 0.","%w for Tuesday?")
cs(17,"read text into a moment","Two-digit years switch at 69.","Which texts raise ValueError?",
 "strptime() reads text with a format that must match exactly.","Two texts in another form raise ValueError.","The %y directive maps 69 to 1969 and 68 to 2068.",
 "Format must match.","Two raise ValueError.","68 is 2068; 69 is 1969.","Exact match.","Which raise?")
cs(19,"compare naive and aware datetimes","Mixing them raises TypeError.","Are naive and aware equal?",
 "A naive datetime has no zone; replace(tzinfo=UTC) makes an aware one.","They are not equal, and subtracting them raises TypeError.","The same timestamp prints with a different offset in each zone.",
 "naive vs aware.","Not equal; TypeError.","Same moment, three offsets.","Zone is data.","Equal?")
cs(20,"see a day with 23 hours","A wall day is not always 24 hours.","How long is the real day?",
 "A day in New York crosses the spring clock change.","The wall difference is one day; in UTC it is 23 hours.","fold=1 picks the second 01:30 in November: UTC hour 6 against 5, yet they compare equal.",
 "ZoneInfo New York.","wall 1 day; real 23 h.","fold picks the repeat.","Equal despite fold.","Real day length?")
cs(24,"run a program and capture its output","capture_output gives bytes.","What does text=True change?",
 "subprocess.run() starts a child Python process and waits for it.","capture_output collects stdout and stderr as bytes; the return code is 0.","text=True gives str instead of bytes.",
 "A child process.","Bytes, return code 0.","text=True gives str.","stdout and stderr apart.","What changes?")
cs(25,"start a process and wait for it","poll() does not wait.","What does poll() give first?",
 "Popen() starts a process without waiting; poll() asks whether it ended.","poll() gives None while it runs; wait() blocks and gives 0.","A missing program raises FileNotFoundError; check=True raises CalledProcessError.",
 "Popen starts.","None, then 0.","Two errors.","wait() blocks.","poll() first?")
cs(26,"read exit codes","A signal gives a negative code.","What does a killed process give?",
 "code_of() runs a child and returns its exit code.","Normal end is 0, sys.exit(3) is 3, an uncaught error is 1.","A process ended by a signal gives minus the signal number: -9 and -15.",
 "code_of returns code.","0, 3, 1.","-9 and -15.","Signal: negative.","Killed gives?")
cs(27,"see shell injection","Quoting or a list stops it.","Which calls inject?",
 "A name with ; echo INJECTED is put into a command.","With shell=True the shell runs the second command.","shlex.quote() and an argument list both keep it one name.",
 "A hostile name.","shell=True injects.","quote or list is safe.","Never trust names.","Which inject?")
cs(32,"run jobs in time and priority order","Equal times use the priority.","Which job runs first?",
 "A scheduler built on a fake clock runs instantly.","Four jobs are entered with a delay and a priority.","They run by time, then priority: now, two, five-0, five.",
 "Fake clock.","Delay, priority.","now, two, five-0, five.","Lower number first.","Which first?")
cs(33,"find the next cron run","Fields are minute, hour, weekday.","When does the weekday job run?",
 "matches() tests one cron field: a star or a comma list.","next_run() steps forward one minute until all fields match.","Weekdays at 09:30 give Wed 14 Oct; Friday midnight gives Fri 16 Oct.",
 "matches one field.","Step a minute at a time.","Wed 14; Fri 16.","Sunday is 0.","Weekday job runs?")
cs(37,"count down in a loop","The sound needs a sound card.","How many seconds are counted?",
 "A list stands in for the clock so nothing waits.","The loop prints the time left and counts it down.","Five seconds are counted; the alarm sound is not played here.",
 "List as clock.","Print, count down.","5 seconds counted.","No sound card.","Seconds counted?")
cs(38,"line up the lap table","rjust pads on the left.","How wide is the total?",
 "Four rows hold the lap number, the total and the lap time.","rjust() pads each number to a fixed width.","The columns line up: widths 2, 6 and 6.",
 "Four rows.","rjust pads.","Columns line up.","Pad to a width.","Width of total?")
cs(39,"find Friday the 13th","weekday() is 4 for Friday.","Which is the first date?",
 "A loop steps one day at a time from 13 October 2026.","It keeps the days where day is 13 and weekday() is 4.","The first is 2026-11-13 and the tenth is 2032-08-13.",
 "Step day by day.","day 13 and weekday 4.","10 dates found.","4 is Friday.","First date?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
