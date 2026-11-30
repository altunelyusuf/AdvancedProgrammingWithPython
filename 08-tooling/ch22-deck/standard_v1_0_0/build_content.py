import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"check the OCR engine","The engine is a separate program.","Is eng available?",
 "pytesseract only calls the Tesseract program; it asks for its version.","get_languages() lists the installed language files: 22 here.","eng is in the list; xyz is not.",
 "Ask for the version.","22 languages.","eng True; xyz False.","Engine is separate.","Is eng there?")
cs(9,"read one line of text","The answer ends with a line break.","Is the reading exact?",
 "A picture with one line of text is drawn in memory.","image_to_string() reads it and returns a str.","The text ends with a line break; after strip() it equals the line.",
 "Draw one line.","Returns a str.","Strip, then equal.","Line break at end.","Exact?")
cs(10,"read several lines","Blank lines can appear.","What type is the answer?",
 "The picture im holds three lines drawn one under the other.","The answer is one str with line breaks.","splitlines() gives the lines; a misread letter and an empty line show up.",
 "Three lines.","One str.","Misread, empty line.","splitlines splits.","Answer type?")
cs(11,"read words with positions","Each word has a confidence.","Where is the word total?",
 "The picture im holds one line: Invoice 2026-114 total 482.50.","image_to_data() returns lists in a dictionary.","Each word comes with confidence 96 and its left and top position.",
 "One line of text.","Lists in a dictionary.","Confidence 96.","Skip empty words.","Where is total?")
cs(15,"find the smallest readable size","Below a size the text is unreadable.","From which size does it read?",
 "page() draws the text at a pixel size and score() compares the reading with the truth.","score() is a ratio between 0 and 1.","Sizes 7 and 8 score 0.0; 9 scores 0.95 and 12 scores 1.0.",
 "page() draws text.","score() gives a ratio.","7, 8: 0.0; 12: 1.0.","Size matters.","Readable from?")
cs(16,"find how crooked a page can be","A small tilt is read well.","At which angle does it fail?",
 "page() and score() are those of the size example.","The page is tilted by different angles at size 24.","Up to 6 degrees reads well; 9 degrees scores 0.0.",
 "Same helpers.","Tilt the page.","6 good; 9 fails.","Tilt breaks reading.","Fails at?")
cs(17,"add noise to a page","Noise has a limit.","At which level does it fail?",
 "noisy() adds random values from minus s to s to every pixel.","The generator is seeded, so the result is the same each run.","Up to 100 reads perfectly; 105 scores 0.0.",
 "Random values per pixel.","Seeded: repeatable.","100 good; 105 fails.","A sharp limit.","Fails at?")
cs(22,"clean a picture before reading","Each repair fixes one problem.","Which repair does not help?",
 "A tilted page is rotated back by the same angle.","A small page is enlarged three times with LANCZOS.","Turning the big picture black and white scores only 0.7.",
 "Rotate back.","Enlarge 3 times.","Black and white: 0.7.","Repair what is wrong.","Which does not help?")
cs(23,"limit the characters read","A whitelist limits the alphabet.","What does the whitelist drop?",
 "The picture im holds the line: Call 555-0199 now: 2026.","With no configuration the whole line is read.","With --psm 7 and a digit whitelist only digits and dashes remain.",
 "One line of text.","No config: whole line.","Whitelist: digits.","psm 7: one line.","What is dropped?")
cs(24,"read another language","lang= picks the language file.","What if the language is unknown?",
 "line() draws a text; each language is read as eng and as its own.","ratio() compares the reading with the text.","Reading as the own language gives 1.0; an unknown language raises TesseractError.",
 "Read twice.","ratio compares.","1.0 own; error unknown.","Use lang=.","Unknown language?")
cs(28,"find the mistakes of a reading","The ratio is 0.86.","Which letters are confused?",
 "A reading with look-alike characters is compared with the truth.","get_opcodes() lists what changed.","I and l swap, 0 and O swap: four replacements, ratio 0.86.",
 "Truth and reading.","get_opcodes lists changes.","4 replacements.","Look-alikes.","Confused?")
cs(29,"make a searchable PDF","The PDF holds the text.","What type is the result?",
 "image_to_pdf_or_hocr() returns the PDF as bytes.","The bytes are written to a file.","pdftotext reads the text back: both lines are found.",
 "Bytes, %PDF-.","Write a file.","pdftotext reads it.","Text is searchable.","Result type?")
cs(30,"run NAPS2 from Python","The program may be missing.","What if NAPS2 is not found?",
 "The command is a list of arguments, joined only to print it.","subprocess.run() starts the program with check=True.","If it is not installed, FileNotFoundError names it.",
 "List of arguments.","run with check.","FileNotFoundError.","Not installed here.","If missing?")
cs(34,"read text from the screen","Crop first, then read.","What size is the part?",
 "A Screen class draws a picture as a stand-in for a screenshot.","crop() keeps the band with the text.","The shot is 640 by 300; the part is 640 by 120.",
 "A stand-in screen.","crop the band.","640x300; 640x120.","Crop then read.","Part size?")
cs(35,"scrape text from screens","The loop reads three screens.","How many lines are saved?",
 "screenshot(n) draws page n as a stand-in for a screenshot.","Each screen is cropped, read and appended to output.txt.","The file holds three lines, one per page.",
 "screenshot(n).","crop, read, append.","Three lines.","Append mode.","Lines saved?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
