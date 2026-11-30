import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"check versions and the display","The display must answer.","What is the screen size?",
 "The program prints the Python version and the version of four packages.","pyautogui.size() asks the display for its width and height.","The screen is 1920 by 1080; the pointer starts at its centre.",
 "Versions first.","size() asks the display.","1920x1080; centre.","A display must exist.","Screen size?")
cs(8,"start without a screen","No screen means no import.","Which error appears?",
 "A child process runs without the DISPLAY variable.","The import fails with a KeyError for DISPLAY.","Under Wayland a screenshot raises a PyScreeze exception; a normal child works.",
 "No DISPLAY set.","KeyError: DISPLAY.","Wayland: PyScreeze error.","Check the display.","Which error?")
cs(9,"see whether a window notices","Both kinds reach the window.","What is flagged for SendEvent?",
 "A watch window records the events it receives.","A click and a key press from pyautogui arrive as ordinary events.","An event sent by SendEvent carries a True flag; both reach the entry.",
 "Watch window records.","click, press w.","SendEvent: flag True.","Entry gets wq.","Flag for SendEvent?")
cs(13,"measure the PAUSE","PAUSE follows most calls.","Which calls wait?",
 "PAUSE is 0.1 seconds by default and FAILSAFE is True; the program sets 0.3.","waits() times a call and tests for more than 0.25 seconds.","moveTo, click and press wait; position and onScreen do not.",
 "PAUSE 0.1 default.","waits() times a call.","Three wait; two do not.","Set PAUSE yourself.","Which wait?")
cs(14,"trigger the fail-safe","Four corners stop the script.","Does (1, 1) raise?",
 "FAILSAFE_POINTS lists the four corners of the screen.","A move that starts in a corner raises FailSafeException; (1, 1) does not.","A changed display size shows only in a new process.",
 "Four corners.","Corner raises.","(1, 1) is safe.","New size: new process.","Does (1, 1) raise?")
cs(19,"count the steps of a move","A longer duration means more steps.","How many events for 1.0 second?",
 "A move is repeated with several durations; Motion events are counted.","Durations 0 and 0.1 give 1 event; 0.25 gives 6; 0.5 gives 11.","1.0 second gives 21; positions outside the screen are clamped.",
 "Count Motion events.","1, 1, 6, 11, 21.","Outside: clamped.","Duration sets steps.","Events at 1.0?")
cs(20,"compare the click calls","Each call sends different events.","What does doubleClick send?",
 "A helper show() prints the events each call produced.","click() gives one press; the button argument picks the button.","doubleClick adds a DoubleClick event; a slow second click does not.",
 "show() prints events.","button picks button.","DoubleClick event.","interval matters.","doubleClick sends?")
cs(21,"draw a spiral with drag()","Each drag is a press and a release.","How many drag calls?",
 "The loop drags right, down, left and up with a shrinking distance.","32 drag calls draw the spiral; the ink stays inside a box.","The watch window counted 30 presses and 30 releases.",
 "Four drags per round.","32 calls.","30 presses, 30 releases.","Shrinking distance.","Drag calls?")
cs(22,"count the lines of a scroll","The step differs between Tk versions.","How many lines does -1 move?",
 "lines_moved() scrolls a text window and measures the top line.","Tk 9 moves 1, 3, 5 and 19 lines for clicks of -1, -2, -3 and -10.","Tk 8.6 moves more: 2, 5, 8 and 29.",
 "Scroll a text window.","Tk 9: 1, 3, 5, 19.","Tk 8.6: 2, 5, 8, 29.","Versions differ.","Lines for -1?")
cs(27,"read the screen and a pixel","pixel() needs x and y.","What colour is the pixel?",
 "screenshot() returns a picture of the whole screen.","pixel() reads one colour; the corner pixel is black.","pixelMatchesColor() with tolerance 1 accepts the near colour.",
 "A picture of the screen.","pixel(x, y).","Tolerance 1 matches.","Two arguments.","Pixel colour?")
cs(28,"find a button on the screen","locateAll finds every match.","How many buttons are found?",
 "The button is cut out of a screenshot and saved as submit.png.","locateOnScreen() returns a box; locateAllOnScreen() returns every match.","Two buttons are found; click(boxes[1]) presses the second.",
 "Save the button.","locate gives a box.","Two matches.","click takes a box.","How many found?")
cs(29,"find a picture that is not exact","Confidence needs OpenCV.","Which setup finds the off picture?",
 "The button picture is saved exactly and with one changed pixel.","Four calls are tried in three environments.","With OpenCV, confidence=0.9 finds it; without OpenCV it is not implemented.",
 "exact and off.","Four calls.","OpenCV needed.","Old version: None.","Which finds it?")
cs(34,"type into a window","A key name is typed as a key.","What does shift plus 4 give?",
 "write() types a string; a list may hold key names such as left.","Two left presses place X and Y before the ab.","shift plus 4 gives a dollar sign; hotkey ctrl a then delete clears the text.",
 "write a string.","Names in a list.","shift 4: $.","hotkey clears.","Shift plus 4?")
cs(35,"try a wrong key name","A wrong name raises nothing.","Is the text typed?",
 "KEYBOARD_KEYS holds 194 names; press and keyDown get a wrong name.","Neither raises an error and nothing is typed.","In write(), nokey is skipped and the accent of café is lost.",
 "194 key names.","No error raised.","nokey skipped; é lost.","Check the name.","Typed?")
cs(37,"use hotkey and the clipboard","Keys go down, then up in reverse.","What order do keys go up?",
 "hotkey() presses the keys down in order and releases them in reverse.","ctrl a and ctrl c copy the text; pyperclip.paste() reads it.","ctrl v pastes it again, so the text doubles.",
 "Down in order.","Copy and paste().","Text doubles.","Reverse order up.","Up order?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={"21":[["frame",1.13,1.25],["result picture",1.16,1.19],["table",2.5,1.3,6]],"27":[["frame",1.13,1.06],["result picture",1.16,1.0],["table",2.25,1.5,6]],"28":[["frame",1.13,1.34],["result picture",1.16,1.28],["table",2.55,1.1,6]],"34":[["table",2.15,1.3,6]],"29":[["table",1.16,2.0,6]]})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
