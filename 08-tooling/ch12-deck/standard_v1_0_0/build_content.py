import json
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"move between folders with os.chdir and os.getcwd","The program must go back before the throw-away folder is removed.","What does pwd print inside Desktop?",
 "os.mkdir makes a folder called Desktop inside a throw-away folder.","os.chdir is the cd command and os.getcwd is pwd; the program goes down into Desktop.","It goes back, removes the throw-away folder and prints what pwd showed.",
 "Make a throw-away Desktop.","chdir is cd, getcwd is pwd.","Go back, clean up, print.","Go back before cleaning up.","What does pwd show?")
cs(8,"list files like ls and dir *.exe","The filter looks only at the ending of each name.","Which names pass the .exe filter?",
 "Three empty files are made in a throw-away folder: two programs and a note.","os.listdir lists the names like ls.","The filter keeps the names that end in .exe, like dir *.exe.",
 "Make three empty files.","listdir lists like ls.","endswith keeps .exe names.","Only the ending decides.","Which two names pass?")
cs(9,"read PATH as a list of folders","A folder put first wins the search.","Which number is /usr/bin?",
 "PATH is one text of folders separated by colons; split turns it into a list in search order.","The terminal tries the folders from left to right, so /home/al/Scripts, put first, wins.","The run counts four folders and shows that /usr/bin is number 3.",
 "Split PATH at the colons.","Left to right; first wins.","/usr/bin is number 3.","The first folder wins.","Which number is /usr/bin?")
cs(10,"find the first program that PATH reaches","None means that no folder of the path holds the name.","Which folder does spam come from?",
 "Two folders, a and b, are made inside a throw-away folder.","Each folder gets a program called spam; chmod gives the owner the right to run it.","shutil.which walks the folders in order and returns the first match, or None.",
 "Make folders a and b.","Both get a program spam.","which returns the first or None.","No match gives None.","Which spam is found?")
cs(13,"read the settings file of a virtual environment","The value false is text, not the Boolean False.","What are the two keys?",
 "A virtual environment is a folder with a small pyvenv.cfg file.","Every line is one setting, so a dictionary can hold it.","The result has two entries: home and include-system-site-packages.",
 "A folder with pyvenv.cfg.","One line, one setting.","Two entries in a dictionary.","false is text, not False.","What are the two keys?")
cs(14,"see activate put the environment first on PATH","Outside an environment prefix equals base_prefix, so the test is False.","What is printed last?",
 "activate puts the environment's bin folder first on PATH, so its python and pip are found first.","Outside an environment prefix and base_prefix are equal, so the test prints False.","Inside an environment the same test prints True.",
 "bin goes first on PATH.","Outside: the prefixes are equal.","Inside it prints True.","Outside gives False.","What is printed last?")
cs(15,"pin a package version and find a module","find_spec asks before the import fails.","Is pyperclip found here?",
 "Two equals signs pin a version; partition cuts the text into name, separator and version.","A package is a module you import; find_spec asks whether Python can find one.","The first print shows the name and the version, and pyperclip is reported missing.",
 "== pins a version.","find_spec looks for a module.","pyperclip is missing: True.","Ask before you import.","Is pyperclip found?")
cs(19,"let a program ask about its system","A script started from a file has __file__; this listing has none.","What does the last line show?",
 "os.name tells the family of the operating system; sys.platform is finer.","sys.version_info compares like a tuple, so a program can refuse an old Python.","This listing has no __file__, so the last test prints False.",
 "os.name gives the family.","version_info compares as a tuple.","No __file__ here: False.","No __file__ in a listing.","What does the last line show?")
cs(20,"end with a clear message when a module is missing","sys.exit with a text raises SystemExit.","What is the exit message?",
 "Catch the error to say in your own words what is missing, instead of showing a traceback.","sys.exit with a text raises SystemExit; a real run prints the text to standard error and ends with exit code 1.","The run prints the name of the missing module and the exit message.",
 "Catch the missing module.","sys.exit raises SystemExit.","A clear message, no traceback.","Exit code 1 in a real run.","What is the exit message?")
cs(21,"read the words typed after the program's name","Quotation marks keep two words together as one argument.","How long is argv for the quoted line?",
 "Three ways to start the same script; the shell cuts each typed line into words before Python sees it.","shlex.split cuts a line the way a Unix shell does.","The script's own name is always item 0 of sys.argv.",
 "Three typed lines.","shlex.split cuts like a shell.","Item 0 is the script name.","Quotes join two words.","How long is the quoted one?")
cs(22,"declare the arguments once with argparse","Nothing typed gives the defaults.","What does an empty list give?",
 "Declare each argument once: an optional number that defaults to 4, and a -v switch.","parse_args turns the list of words into named values.","With no words the defaults appear; with 20 -v the density is 20 and verbose is True.",
 "Declare once.","parse_args names the values.","Defaults fill the gaps.","Nothing typed gives defaults.","What does [] give?")
cs(23,"see argparse refuse a wrong word","The declared type decides what is accepted.","What is refused?",
 "The same parser, now with a required number: the density must be an int.","A word that is not a number is refused with a clear message.","In a terminal the program would also stop with exit code 2.",
 "Density must be an int.","A wrong word is refused.","A terminal exits with code 2.","argparse never guesses.","What is refused?")
cs(26,"keep a command quiet by default","Quiet prints nothing; the default prints only the result.","How many lines does -v print?",
 "Two switches: -v asks for more output and -q for none.","Quiet prints nothing, verbose every step, and the default only the last line.","Run it three ways; short default output is easy for another program to read.",
 "-v more, -q none.","Default: the last line only.","Three runs, three outputs.","Quiet means no lines.","How many lines for -v?")
cs(29,"draw with characters and clear the screen","Here only the text of the clear command is built.","Which numbers do the blocks have?",
 "os.system hands a text to the shell: cls on Windows, clear elsewhere.","chr turns a number into a character and ord turns it back.","Three block characters draw the snow and the ground.",
 "os.system hands text to a shell.","chr and ord convert.","Three blocks draw the scene.","The clear is not run.","Which codes do blocks have?")
cs(30,"see the escape codes behind colour names","This is a stand-in; the real Bext is not installed here.","What does red on blue send?",
 "The eight colour names of Bext, in the order of the numbers 0 to 7.","bext.fg and bext.bg pick a colour by name; the terminal receives numbered escape codes: 30 to 37 and 40 to 47.","The reset code 0 switches the colour back.",
 "Eight names, numbers 0 to 7.","fg 30-37, bg 40-47.","Code 0 resets.","A stand-in, not real Bext.","What does red on blue send?")
cs(32,"draw one frame of the snowstorm","The seed fixes one frame; the book repeats frames forever.","How many flakes are in row 1?",
 "The argument sets the density: the percent of cells that hold snow; the default is 4.","A cell holds snow when a random number from 0 to 99 is below the density.","Five rows of 40 cells make one frame.",
 "Density sets the snow.","Random below density: snow.","Five rows of 40 cells.","The seed fixes the frame.","Flakes in row 1?")
cs(36,"read the launcher script line by line","The first line names the interpreter.","Which program runs the file?",
 "The launcher is a three-line shell script; \"$@\" passes the arguments on.","The lines are numbered: line 1 starts #!, which tells the system which program runs the file.","env then finds bash on PATH.",
 "Three lines, one launcher.","#! names the interpreter.","env finds bash on PATH.","Line 1 starts with #!.","Which program runs it?")
cs(37,"turn a file into a command with chmod u+x","A new file can be read but not run.","How does -rw-r--r-- change?",
 "A throw-away Scripts folder holds the launcher file.","Writing the launcher makes a file that can be read but not run.","chmod u+x gives the owner the right to run it; then which finds it by its bare name on PATH.",
 "A Scripts folder, a launcher.","A new file cannot run.","chmod u+x, then which.","New files cannot run.","How does the text change?")
cs(39,"read a .desktop file with configparser","Every key becomes an item of a dictionary.","What does Exec hold?",
 "A .desktop file is a small settings file that puts a program in the Ubuntu menu; its Exec line says what to run.","configparser reads this kind of file.","Every key becomes an item of a dictionary.",
 "A .desktop file is a menu entry.","configparser reads it.","Keys become dictionary items.","Exec says what to run.","What does Exec hold?")
cs(40,"see that chdir moves only the program","After ccwd .. the terminal itself has not moved.","Where is the terminal afterwards?",
 "ccwd changes folder when it gets an argument, then copies the working directory; a list stands in for the clipboard.","os.chdir moves only the running program.","After ccwd .. the terminal itself has not moved.",
 "Change folder, then copy.","chdir moves only the program.","The terminal stays put.","The terminal does not move.","Where is the terminal?")
cs(41,"print the clipboard only when it changed","CTRL-C raises KeyboardInterrupt, which the except clause catches.","Which texts are printed?",
 "The real program calls pyperclip.paste again and again; here a list of copied texts plays the clipboard.","It prints a text only when it is new, and remembers the last one.","CTRL-C raises KeyboardInterrupt; the except clause catches it, so the program ends quietly.",
 "A list plays the clipboard.","Print only new texts.","Ctrl-C ends it quietly.","Ctrl-C is caught.","Which texts print?")
cs(42,"read the PyInstaller command line","The module name needs two capital letters and --onefile two dashes.","How many words does PyInstaller receive?",
 "shlex.split shows the five words that PyInstaller receives.","-m runs PyInstaller as a module and --onefile asks for one executable.","The build leaves a build folder, a dist folder and a spec file.",
 "Five words are received.","-m module, --onefile one file.","build, dist and a spec file.","Mind the capital letters.","How many words?")
cs(44,"give earlier projects a launcher line","The line forwards the arguments with \"$@\".","What is the chessboard line?",
 "The practice program asks four earlier projects to become commands; one template line serves them all.","format fills the project name into the line.","Each project then runs from any folder.",
 "One template line.","format fills in the name.","Run from any folder.","\"$@\" forwards the arguments.","The chessboard line?")
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=[15,22,36,44],connectors={},resize={})
print("code",len(S))
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
