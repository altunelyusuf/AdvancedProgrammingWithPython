import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"read the parts of a small PDF","The file starts with a version line and ends with an EOF marker.","How many objects does it hold?",
 "A two-page PDF is packed into text so that it fits a slide; the book's sample files are not needed.","The file starts with a version line and ends with an EOF marker.","startxref names the byte where the table begins: 7 objects, table at byte 639.",
 "A PDF packed as text.","Version line; EOF marker.","7 objects; table at 639.","Packed to fit a slide.","How many objects?")
cs(8,"read page count, size and lock of a PDF","Page numbers count from 0 in code.","How wide is the last page?",
 "A PdfWriter starts empty; three blank pages of different widths stand in for a document.","write() saves into memory; PdfReader reads it back; is_encrypted says whether a password is needed.","The media box is the page's size in points; 72 points make an inch.",
 "Three blank pages.","write, then read.","Widths in points.","Pages count from 0.","Width of the last page?")
cs(9,"compare stream order and layout order","The black box only covers the text.","What is under the black box?",
 "The same sample: page 1 draws world, then Hello; page 2 draws a salary line, then a black box over it.","Stream order is the order of drawing: worldHello.","Layout mode sorts by position, and the text under the black box is still there.",
 "world, then Hello.","Stream order: worldHello.","Box covers; text stays.","Covered, not removed.","What is under the box?")
cs(11,"mend extracted text","The three repairs run in a fixed order.","How many words are in the prompt?",
 "Extracted text often has a ligature, a hyphen at a line end and breaks inside sentences.","Three repairs: swap the ligature, join the hyphenated word, and turn a break into a space unless a sentence ended.","The chapter hands such repairs to a language model; these lines only build the request.",
 "Ligature, hyphen, breaks.","Three repairs.","Only builds the request.","No model is called.","Words in the prompt?")
cs(12,"find an image in a scanned page","A scan is a picture without text.","What does extract_text return?",
 "Pillow saves a small red picture as a one-page PDF; a scan is such a page.","There is no text, so extract_text() returns an empty string; page.images lists the picture.","The loop writes each image's bytes to a file; they open as a 60 by 40 picture.",
 "A picture as a PDF.","No text; one image.","Bytes open as 60 by 40.","A scan has no text.","extract_text returns?")
cs(17,"copy pages by tuple and by list","A tuple is a range; a list is exact.","Which pages does the list copy?",
 "A six-page source; page n is n hundred points wide, so a width tells which page it was.","pick() copies chosen pages into a new writer and reports which pages arrived.","A tuple is a range like range(); a list names the pages exactly.",
 "Six pages, widths 100-600.","pick() reports pages.","Tuple: range; list: exact.","Width tells the page.","Pages from the list?")
cs(18,"merge pages in and fill gaps","A tuple in the wrong place becomes a bookmark title.","Where do pages 700 and 800 land?",
 "Three pages 100, 200 and 300 points wide; add_blank_page adds a page at the end.","A second file of two pages, 700 and 800 wide, is kept in memory.","merge() inserts pages at position 1; a blank page copies its neighbour's size.",
 "Three pages.","Second file in memory.","Merge at 1; blank copies size.","pages= is the keyword.","Where do 700 and 800 land?")
cs(19,"rotate pages in quarter turns","The total is not wrapped at 360.","What is the total after four turns?",
 "A fresh page has rotation 0; add_blank_page() returns the new Page.","rotate() turns the page clockwise and adds the angle to the total: 90, 360, 270, 450.","Only quarter turns are allowed; 45 raises a ValueError.",
 "Start at 0.","Angles add up.","45 raises ValueError.","Not wrapped at 360.","Total after four turns?")
cs(21,"lay one page on another","The later picture lies on top.","How many images after the merge?",
 "A helper makes a one-page PDF holding a picture.","Blue is the document and red the stamp; merge_page() copies the stamp onto the base page.","The page now draws two pictures; the stamp lies on top.",
 "A one-page helper.","Blue base; red stamp.","Two pictures; stamp on top.","Stamp goes over.","Images after merge?")
cs(22,"encrypt and decrypt a PDF","A locked file refuses its pages.","What does decrypt return?",
 "encrypt() locks the file with a password; AES-256 is the strong algorithm.","A reader opens a locked file but refuses its pages with an error.","decrypt() answers with a PasswordType; a match says OWNER_PASSWORD here.",
 "encrypt with AES-256.","Pages refused.","wrong: NOT_DECRYPTED.","One password is both.","decrypt returns?")
cs(24,"use two passwords","The user password opens; the owner password may do more.","Which password is the owner's?",
 "One file, two passwords: the user password is for reading, the owner password for whoever controls the file.","decrypt() tells which password matched.","The answers are USER_PASSWORD, OWNER_PASSWORD or NOT_DECRYPTED; each try uses a fresh reader.",
 "User and owner passwords.","decrypt names the match.","Three possible answers.","Fresh reader each time.","Owner's password?")
cs(25,"read which lock was used","AES needs the cryptography package.","Which algorithm is the default?",
 "A helper locks a one-page file with the given options and returns the record of the lock.","None asks for the default, the old RC4; V and R name the scheme.","V=2 R=3 for the default, V=4 R=4 for AES-128 and V=5 R=6 for AES-256.",
 "A helper locks a file.","None gives RC4.","V and R name the scheme.","AES needs cryptography.","Default algorithm?")
cs(27,"find all PDFs and sort them","lower() lets the test see c.PDF too.","Which names are kept?",
 "A folder with three PDF names and a text file, all empty: step 1 needs only names.","listdir() names everything in the folder; lower() lets the test see c.PDF too.","The sort ignores case: A.pdf, b.pdf, c.PDF.",
 "Three PDFs, one text file.","listdir; lower().","Sorted: A, b, c.","Names are enough.","Which names are kept?")
cs(28,"open each PDF, copy and save","The range skips the first page of each file.","How many pages are combined?",
 "Three PDFs of 3, 2 and 4 pages stand in for the folder's files.","Step 2: open each file in sorted order and copy the range (1, number of pages).","Step 3: save; the new file has 6 pages, as the first page of each file is skipped.",
 "Three stand-in files.","Copy range (1, n).","Save: 6 pages.","First page skipped.","Pages combined?")
cs(32,"see that a .docx is a ZIP of XML","The first two bytes are PK.","How many parts are in the file?",
 "A new document with one paragraph is saved into memory; python-docx is imported as docx.","The first two bytes are PK, the mark of a ZIP file; zipfile lists 17 parts.","The text lives in word/document.xml, in XML tags: a paragraph, a run, the text.",
 "One paragraph, saved.","PK marks a ZIP.","Paragraph, run, text.","Imported as docx.","How many parts?")
cs(33,"read paragraphs and runs","Table text is not in the paragraph list.","Which run is bold?",
 "A paragraph of three runs stands in for demo.docx; a run is a stretch of text with one look.","A table with one cell; its text is part of the document but not of any paragraph.","doc.paragraphs lists Paragraph objects with runs; table text sits in doc.tables.",
 "Three runs.","A one-cell table.","Table kept apart.","One look per run.","Which run is bold?")
cs(34,"get the full text of a .docx","Document() takes a name or a file object.","How many words are counted?",
 "A three-paragraph document is saved in memory; the buffer stands in for a file name.","The idea of readDocx.py: open the file, join each paragraph's text with a line break.","The text has 3 lines and 6 words.",
 "Three paragraphs.","Join with line breaks.","3 lines, 6 words.","Buffer for a file name.","Words counted?")
cs(36,"set a paragraph style and a run style","Quote Char matches Quote.","What is the run style?",
 "A paragraph style shapes the whole paragraph; Quote is one of the default template.","A character style shapes a run; Quote Char matches Quote.","The template holds 164 styles of four kinds.",
 "Paragraph style.","Run style.","164 styles.","Quote and Quote Char.","The run style?")
cs(37,"match style kind and name","The name must match letter for letter.","Which line raises KeyError?",
 "The kind must fit the object: a character style on a paragraph raises a ValueError.","The name must match letter for letter; one trailing space and the style is not found.","Without the space, List Number is found.",
 "Kind must fit.","Exact name.","No space: found.","Names match exactly.","Which raises KeyError?")
cs(39,"set bold with three states","None means the style decides.","What does run.strike read back?",
 "True turns bold on, False turns it off and None leaves it to the style.","Italic and underline work like bold.","Strike is not an attribute of a run: setting it does nothing and raises no error; it lives in run.font.",
 "True, False, None.","Italic, underline.","strike lives in font.","No error is raised.","run.strike reads?")
cs(43,"write paragraphs and runs","Keep the returned objects to change them.","How many runs does the paragraph hold?",
 "add_paragraph() returns the new Paragraph; add_run() returns the new Run.","Keep them to change them: the second run is set to italic.","After save, one paragraph holds two runs with their text.",
 "Paragraph, Run returned.","Italic on the run.","1 paragraph; 2 runs.","Keep what is returned.","Runs in the paragraph?")
cs(44,"add headings of levels 0 to 9","Level 0 is the Title style.","What does level 10 do?",
 "add_heading() takes a level; level 0 is the Title style.","Levels 1 to 9 are Heading 1 to Heading 9.","Outside 0 to 9 the call raises a ValueError.",
 "Level 0 is Title.","1-9: Heading n.","10 raises ValueError.","Levels 0 to 9.","What does 10 do?")
cs(45,"add line breaks and page breaks","A break is an item inside a run.","How many page breaks are there?",
 "A break is an item inside a run; WD_BREAK.LINE starts a new line without a new paragraph.","add_page_break() adds a paragraph that holds a page break.","Counting tags in the XML shows one page break among two breaks.",
 "Break inside a run.","Page break paragraph.","1 page break; 2 in all.","Line is not page.","Page breaks?")
cs(47,"add pictures with a width or height","Sizes are stored in EMU; 914400 to the inch.","How wide is the 1 inch picture?",
 "Pillow makes a stand-in for zophie.png: 60 by 80 pixels, kept in memory.","Three ways to place it: as it is, one inch wide, or two centimetres high.","Give a width or a height and the other follows.",
 "A 60 by 80 picture.","As is, 1 inch, 2 cm.","One side given.","914400 EMU per inch.","Width at 1 inch?")
cs(51,"walk a folder tree for PDFs","os.walk visits every folder.","Which paths are found?",
 "A folder tree of two PDF names and a text file stands in for the reader's files.","os.walk visits every folder of the tree.","Each name ending in .pdf, in any case, becomes a full path.",
 "Two PDFs, one text file.","os.walk visits all.","Full paths, any case.","One name has capitals.","Which are found?")
cs(52,"lock a copy, check it, remove the original","Remove the original only after the check.","What does the check say?",
 "One small PDF stands in for a file the program found.","Copy, lock, save under a new name and test the copy with the password.","Only then is the original removed.",
 "A stand-in PDF.","Copy, lock, test.","Then remove original.","Test before removing.","What does the check say?")
cs(53,"print one invitation per guest","A page break follows every card but the last.","How many page breaks?",
 "Three guests; the built-in Title style stands in for the book's template styles.","One card per guest: a line, then the name in the big style.","Three cards need two page breaks; the style name finds the names again.",
 "Three guests.","One card each.","3 guests, 2 breaks.","Title style stands in.","How many page breaks?")
cs(54,"try words until the password fits","Attempts grow with the list.","After how many tries is it found?",
 "A file is locked with a word in capitals; four words stand in for dictionary.txt.","Try each word in lower case and in capitals until decrypt() fits.","CHERRY is found after 6 of at most 8 tries.",
 "Locked: CHERRY.","Lower and upper case.","6 of at most 8.","A list limits the tries.","Tries needed?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
