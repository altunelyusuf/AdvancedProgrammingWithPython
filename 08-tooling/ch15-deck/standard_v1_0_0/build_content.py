import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"see what EZSheets knows before the sign-in","IS_INITIALIZED stays False until a sign-in has worked.","Is the program signed in?",
 "uninstall() takes the stand-in for Google out, so the library is as it is before any sign-in.","A scope is a permission the program asks for.","EZSheets asks for the whole spreadsheets scope and the whole drive scope.",
 "Library before any sign-in.","A scope is a permission.","Sheets scope and drive scope.","No sign-in yet.","Signed in?")
cs(8,"read the fields of a token","The token is made up; a real one is a secret.","Which fields does it hold?",
 "A made-up token has the fields of a real one: access token, refresh token and scopes.","to_json lists the fields, one per line.","EZSheets saves the object with pickle in token-sheets.pickle.",
 "A made-up token.","to_json lists fields.","Saved with pickle.","Two secrets and scopes.","Which fields?")
cs(10,"read the sign-in address","No network is used; the flow only builds the address.","What does the address ask for?",
 "The credentials file as a dictionary: an id, a secret and Google's two addresses, here made up.","The flow only builds the address the browser would open.","The address asks for a code, offline access and an S256 challenge.",
 "Credentials as a dictionary.","Flow builds the address.","code, offline, S256.","No network.","What does it ask for?")
cs(12,"derive the challenge from the verifier","Only the hash goes into the address.","Which value is sent?",
 "The program keeps a random secret, the verifier; this one is the example of RFC 7636.","The challenge is the SHA-256 hash of the verifier, written in URL-safe base64.","Only the challenge goes into the address; later Google hashes the verifier again and compares.",
 "Keep a secret verifier.","Hash, then base64.","Challenge is sent.","The hash is public.","Which is sent?")
cs(13,"see that loading a pickle can run code","Never use a token file from someone else.","What prints on loading?",
 "A class can tell pickle what to call when it is loaded; here the call only prints a line.","dumps writes 67 bytes; loads runs the call.","In an attack the call would be any code; EZSheets loads the token file when imported.",
 "__reduce__ names a call.","dumps, then loads.","Loading runs the call.","A pickle can run code.","What prints?")
cs(14,"check a token's lifetime","Times are UTC without a time zone.","Which tokens are valid?",
 "The library compares a token's expiry with the clock.","Three tokens are tried: fresh, stale and a week old.","Only the fresh one is valid; an expired token is renewed with the refresh token.",
 "Expiry against the clock.","fresh, stale, week old.","Only fresh is valid.","UTC, no zone.","Which are valid?")
cs(17,"create and list spreadsheets","Every call is a request to Google.","How many requests were sent?",
 "install() plugs the stand-in for Google in; Spreadsheet() and createSpreadsheet make two spreadsheets.","listSpreadsheets returns a dictionary from id to title.","The recorder counts fourteen requests so far.",
 "Stand-in plugged in.","Dictionary id to title.","14 requests.","A stand-in, not Google.","Requests sent?")
cs(18,"open a spreadsheet by id or by address","getIdFromUrl cuts by position.","What does the short address give?",
 "A stand-in for the public Boringcoin sheet is loaded under a made-up id.","An id or an address opens the same spreadsheet.","getIdFromUrl returns SHEET123, but an address that ends after the id loses a character: SHEET12.",
 "Stand-in under SHEET123.","Id or address.","Short address loses a letter.","Cuts by position.","Short address gives?")
cs(19,"read and set spreadsheet attributes","Only the title can be set.","Which attributes refuse a change?",
 "The title is the only attribute you can change; it is sent to Google at once.","The other three attributes describe the spreadsheet.","Setting id, url or sheetTitles raises AttributeError, which the program prints.",
 "Title is settable.","Three describe it.","id, url, sheetTitles refuse.","Sent at once.","Which refuse?")
cs(22,"upload a file and download in six formats","Odd characters in a title become underscores.","How are the file names changed?",
 "A small file is made in a temporary folder; upload() turns it into a spreadsheet.","Each downloadAs method exports the spreadsheet in one format and saves a file.","Excel, CSV, TSV, PDF, ODS and HTML names are made safe.",
 "A temp folder; upload.","Six downloadAs calls.","Safe file names.","Names made safe.","Names changed how?")
cs(23,"see that delete moves to the Trash","delete() is a PATCH; permanent=True is a DELETE.","Is it still listed?",
 "delete() only moves the spreadsheet to the Trash: a PATCH sets trashed to True.","The spreadsheet is still listed.","delete(permanent=True) sends a DELETE; only then it is gone.",
 "PATCH trashed True.","Still listed.","DELETE removes it.","Trash first.","Still listed?")
cs(26,"read and write a cell","Reading a loaded sheet sends nothing.","How many requests do four reads send?",
 "A stand-in produce sheet: three columns and one row of data.","A cell is 'B2' or (2, 2): column first, counting from 1.","A write is one PUT; the local copy shows 30 until refresh() reads Google's text.",
 "Produce stand-in.","Name or (col, row).","One PUT; refresh reads.","Reads send nothing.","Requests for reads?")
cs(27,"convert addresses and column letters","Letters count like digits without a zero.","What is 999?",
 "convertAddress turns 'A2' into a (column, row) pair and a pair back into a name.","getColumnLetterOf and getColumnNumberOf convert between numbers and letters.","27 is AA, 999 is ALK and ZZZ is 18278, the last column.",
 "Name to pair and back.","Letters to numbers.","27 AA; 999 ALK.","No zero digit.","What is 999?")
cs(29,"get and update whole rows and columns","Each update is one request.","What do the lists hold?",
 "The stand-in produce sheet: a heading and two rows.","getRow and getColumn return lists of text.","updateRow and updateColumn replace a whole line each.",
 "Heading and two rows.","Lists of text.","Update whole lines.","One request each.","What do they hold?")
cs(30,"compare cell-by-cell and column writes","Google limits requests, not values.","How many requests for the column?",
 "A stand-in sheet of one column and eight empty rows, and eight values.","Writing cell by cell sends one PUT for each value: eight requests.","updateColumn sends all eight in one request.",
 "One column, eight rows.","Eight PUTs.","One request.","Limits are on requests.","Requests for column?")
cs(33,"create, move and delete sheets","Sheets are counted from 0.","What does Sheet() print?",
 "Spreadsheet.Sheet() returns nothing in the current library, so it prints None.","createSheet returns the Sheet; a second argument chooses its place.","Setting index moves a sheet; delete() removes one.",
 "Sheet() prints None.","createSheet picks a place.","index moves; delete removes.","Count from 0.","Sheet() prints?")
cs(34,"copy a sheet and clear one","clear() keeps the sheet's size.","What is the size afterwards?",
 "A source sheet with data, and a new empty spreadsheet for the copy.","copyTo adds a Copy of Sheet1 to the other spreadsheet; refresh() reads it.","clear() empties every cell; the sheet keeps its size of 2 rows and 3 columns.",
 "Source and target.","copyTo, then refresh.","clear keeps 2 by 3.","Size is kept.","Size afterwards?")
cs(35,"meet three surprises","Equal ids make equal sheets.","Is a equal to b?",
 "Two sheets are equal when their sheet ids are equal; both first sheets have id 0.","The in operator searches the coordinates, not the values.","A name in a cell is not found, and an empty cell is an empty string, never None.",
 "Two ids, both 0.","in checks coordinates.","Empty cell is ''.","Equal ids, equal sheets.","a equal to b?")
cs(38,"collect addresses from form answers","A set removes duplicates.","How many different addresses?",
 "A form saves each answer as a row; three answers stand in for a real response sheet.","Column 3 holds the addresses; the first item is the heading, so it is cut off.","A set removes the address that answered twice: two remain.",
 "Answers are rows.","Column 3, no heading.","A set removes the repeat.","The heading is cut.","Different addresses?")
cs(40,"see the library retry on a quota error","The pauses are recorded, not slept.","How many tries are made?",
 "The pauses are recorded instead of slept, so the example needs no waiting.","Google answers 429 again and again.","The library pauses 10, 15, ... 45 seconds, tries nine times and gives up with an HttpError.",
 "Pauses recorded.","429 again and again.","9 tries, 220 seconds.","No real waiting.","How many tries?")
cs(43,"audit the Boringcoin ledger","PRE-MINE invents money.","What is the total?",
 "A stand-in for the Boringcoin sheet: sender, recipient and amount.","One walk over the rows: the sender loses the amount, the recipient gains it.","The balances add up to 1,500, the money PRE-MINE created.",
 "Sender, recipient, amount.","Sender loses; recipient gains.","Total is 1,500.","PRE-MINE creates.","What is the total?")
cs(44,"see the audit meet an empty row","int('') cannot read an empty amount.","What stops the audit?",
 "The real sheet is a grid of 1,000 rows, so getRows also returns the empty ones; one added row shows it.","The audit counts three rows and sums the amounts.","int('') raises a ValueError; a guard for an empty first cell avoids it.",
 "Empty rows come back.","Three rows audited.","int('') fails.","A grid of 1,000 rows.","What stops it?")
cs(45,"add one transaction","A name with a space needs quotes.","How many requests?",
 "The program reads sender, recipient and amount from the command line, here set by hand.","Adding a row changes the sheet's size, which costs three requests.","Each of the three cells is one more request: six in all.",
 "Words from argv.","Row added: three requests.","Six requests in all.","Quote a name with a space.","How many requests?")
cs(46,"see two programs lose a row","No error is raised.","Which row do both write to?",
 "Two programs open the same spreadsheet; each keeps its own copy of the row count.","Both count the next row from their own copy.","Both write to row 3 and the second silently replaces the first.",
 "Two copies of the count.","Both count row 3.","The second wins silently.","No error is raised.","Which row?")
cs(48,"find mistakes with a rule","The heading is row 1, so data starts at row 2.","Which row is wrong?",
 "A stand-in for the Bean Count sheet: quantity, price and a typed total.","Check every row against quantity times price.","Row 3 says 130 but the product is 120.",
 "Qty, price, total.","Check qty times price.","Row 3 is wrong.","Data starts at row 2.","Which row is wrong?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={"33":[["first print"," "]]},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={"33":[["result label",4.04,None],["step",4.26,0.26],["step#1",4.52,0.26],["step#2",4.78,0.26],["Rounded Rectangle 8",4.26,0.26],["Rounded Rectangle 9",4.26,0.26],["Rounded Rectangle 10",4.26,0.26],["Rounded Rectangle 11",4.26,0.26],["arrow",4.39,None],["Rounded Rectangle 14",4.52,0.26],["Rounded Rectangle 15",4.52,0.26],["Rounded Rectangle 16",4.52,0.26],["Rounded Rectangle 17",4.52,0.26],["arrow#1",4.65,None],["Rounded Rectangle 20",4.78,0.26],["Rounded Rectangle 21",4.78,0.26],["Rounded Rectangle 22",4.78,0.26],["arrow#2",4.91,None]]})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
