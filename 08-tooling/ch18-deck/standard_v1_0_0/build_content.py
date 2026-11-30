import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"see why split(',') is not enough","Quotes protect a comma inside a field.","How many fields does the reader find?",
 "One CSV line has three fields; the third holds a comma, so it is wrapped in double quotes.","split() cuts at every comma and gives four pieces; csv.reader honours the quotes and gives three fields.","A CSV file is a list of records, one per line; a record is a list of fields.",
 "Quoted comma inside.","split: 4; reader: 3.","Records of fields.","Quotes keep a comma.","Fields found?")
cs(8,"read a CSV file into a list of rows","Every value is a string.","What type is the 30?",
 "A small stand-in for the book's example file is written in a fresh temporary folder.","Open the file, pass it to csv.reader() and turn the reader into a list of rows.","data[row][column] picks one value; every value is a string, even the 30.",
 "A temp stand-in file.","reader into a list.","data[row][col]: strings.","newline='' for csv.","Type of the 30?")
cs(9,"read a CSV file row by row","line_num counts lines, not records.","What is Bob's row number?",
 "A StringIO stands in for the open file; Alice's note has a line break inside quotes.","A for loop holds one row in memory; reader.line_num counts lines of the file, not records.","A reader can be used once and has no length; call list() to keep the rows.",
 "StringIO for a file.","line_num counts lines.","Used once; no length.","Quoted break: one record.","Bob's row number?")
cs(10,"skip the header row with next()","A header can span two lines.","What does the tricky header keep?",
 "A CSV text with a header row is read through a reader.","next() takes one row off the reader; what is left is the data.","The line_num test fails when the header spans two lines: its record ends on line 2 and is kept.",
 "A header row.","next() takes the header.","Two-line header is kept.","line_num test can fail.","Tricky header keeps?")
cs(14,"write CSV with writer and writerow","writerow returns the characters written.","What does writerow return?",
 "A StringIO stands in for open('output.csv', 'w', newline='') and the writer wraps it.","writerow() returns how many characters it wrote; it quotes a comma and turns numbers and None into text.","The bytes show the CRLF that ends every record.",
 "StringIO stands in.","Returns 21, 32, 19.","CRLF ends records.","None becomes empty.","What does it return?")
cs(15,"use tabs with delimiter and lineterminator","Words with spaces need no quotes with tabs.","What separates the fields?",
 "delimiter changes the character between fields; lineterminator changes what ends a record.","writerows() writes a list of rows at once.","Read it back with the same delimiter: the rows are the ones that were written.",
 "delimiter, lineterminator.","writerows writes many.","Same delimiter to read.","Tabs need no quotes.","What separates fields?")
cs(16,"see the double-spaced file","Windows turns every line feed into CRLF.","How many records are read back?",
 "Two rows are written twice: as the book advises and as Windows would without newline=''.","A TextIOWrapper asked for CRLF stands in for Windows; it is a stand-in, not a Windows run.","Windows writes CR CR LF, and a reader finds an empty record after every row.",
 "Two rows, twice.","A stand-in for Windows.","CR CR LF: 4 records.","newline='' avoids it.","Records read back?")
cs(17,"compare the six quoting constants","The escape character matters only for QUOTE_NONE.","Which constant escapes the comma?",
 "One row is written six times: it has a space, a comma, a number, None and an empty string.","line() writes the row with one quoting constant and returns the text.","QUOTE_MINIMAL quotes only what must be quoted; QUOTE_NONE escapes the comma instead.",
 "One row, six ways.","line() returns text.","MINIMAL; NONE escapes.","Escape only for NONE.","Which escapes the comma?")
cs(18,"see the byte order mark","utf-8-sig removes the mark.","Where does the mark end up?",
 "Excel's CSV UTF-8 option starts the file with three bytes, a byte order mark.","Decoded as utf-8 the mark stays as an invisible first character; utf-8-sig removes it.","The mark ends up inside the first key, so row['Name'] would raise a KeyError.",
 "Three BOM bytes.","utf-8 keeps; sig removes.","BOM inside the first key.","Pass encoding to open().","Where is the mark?")
cs(19,"read and write rows as dictionaries","A short row gets None.","What does Bob's Age read?",
 "DictReader uses the first row as keys; a short row gets None for the missing value.","DictWriter writes the header from its field names.","A missing key becomes an empty field.",
 "First row gives keys.","writeheader from names.","Missing key: empty.","Short row: None.","Bob's Age?")
cs(22,"loop through the CSV files","The test is case-sensitive.","Which files are skipped?",
 "Four empty files stand in for the folder; one is text and one has a capital extension.","Loop over the sorted names and skip what does not end in .csv.","C.CSV is skipped because the test is case-sensitive.",
 "Four empty files.","Skip non-.csv.","C.CSV is skipped.","Case-sensitive test.","Which are skipped?")
cs(23,"skip the first row safely","next(reader, None) never raises StopIteration.","What does an empty file give?",
 "Two texts: a file with a header and a row, and an empty file.","next(reader, None) skips the header.","An empty file gives None, not StopIteration.",
 "A file; an empty file.","next(reader, None).","Empty gives None.","A default for next().","Empty file gives?")
cs(24,"write the new CSV files","writerows writes every remaining row.","How many lines remain in f1?",
 "Two small files stand in for the project's folder: each has a header row and some data rows.","A function skips the header with next() and keeps the remaining rows in a list.","writerows() writes every remaining row; each file has one line less.",
 "Two files with headers.","remove_header skips one.","One line less each.","newline='' on write.","Lines left in f1?")
cs(25,"total a column","The values are text, so int() converts them.","What is the North total?",
 "Sales rows carry a region name each; the program adds up the sales per region.","The values are text, so int() converts them before adding.","The dictionary keeps one running total per region: North 180, South 80, East 40.",
 "Rows with a region.","int() converts text.","One total per region.","Values are text.","North total?")
cs(29,"write one record in CSV, JSON and XML","CSV names the columns once.","Which format is the smallest?",
 "The same two people are written three ways; first CSV: a header and one line per person.","JSON repeats the keys for every person; XML repeats opening and closing tags.","CSV is the smallest, 28 characters against 58 and 111.",
 "CSV: header once.","JSON repeats keys.","28, 58, 111 characters.","Structure per record.","Smallest format?")
cs(30,"read JSON into Python values","null becomes None, true becomes True.","What does null become?",
 "loads() reads JSON text and returns Python values: a dictionary with a list inside.","null became None, true became True and the numbers kept their kind.","The list of types shows str, int, NoneType, bool and list.",
 "loads gives a dict.","null: None; true: True.","Types of the values.","Six JSON value types.","What is null?")
cs(31,"write JSON and read it back","A tuple becomes a list; a number key becomes text.","Does the round trip give the original?",
 "dumps() turns a Python value into JSON text: a tuple becomes a list, a number key a string, and non-ASCII letters are escaped.","Reading it back does not give the original: the tuple is a list and the key 1 is the text '1'.","indent=2 spreads the text over several lines for people to read.",
 "dumps: tuple, key, escape.","Not equal to the original.","indent=2 for people.","Tuple becomes list.","Round trip equal?")
cs(32,"see what json.loads refuses","JSON has no NaN, yet it is accepted.","Which texts are refused?",
 "msg() reports what json.loads() says about a text: accepted, or the error and the column.","A trailing comma, single quotes, Python's None and an empty text are all refused.","NaN is accepted, though JSON has no NaN.",
 "msg() reports.","Four are refused.","NaN is accepted.","JSON is strict.","Which are refused?")
cs(33,"write and read JSON files","A string that starts with the mark is refused.","Does load() equal the original?",
 "dump() writes JSON to a file; ensure_ascii=False keeps the letter as it is instead of a \\u escape.","The bytes show the file as stored; load() reads it back and the value equals the original.","Bytes with a byte order mark are accepted; a string that starts with the mark is refused.",
 "dump writes a file.","Bytes; load equals.","BOM: bytes yes, str no.","ensure_ascii=False.","Load equals original?")
cs(37,"read XML: root, children, text, attributes","An empty element has the text None.","What is the type of age?",
 "A small XML document: the car element is empty and the two phone elements carry an attribute.","fromstring() returns the root; looping over it gives its children; an empty element has the text None.","get() reads an attribute and findall() collects every match; text is always a string.",
 "A small XML document.","Root, children, None.","get, findall; text is str.","Convert numbers yourself.","Type of age?")
cs(38,"see whitespace and ParseError","Closing tags must match; there is one root.","Which texts raise ParseError?",
 "The spaces and line breaks between tags are kept as text of the parent and tail of the child.","XML is strict: closing tags must match, there is one root and capital letters count.","All three broken texts raise ParseError.",
 "Spaces stay as text.","Strict rules.","Three errors.","Case counts.","Which raise ParseError?")
cs(39,"write XML with Element and SubElement","Text with < and & is escaped when written.","What happens to a < b?",
 "Element makes the root and SubElement adds a child; the text with < and & is escaped on writing.","tostring() gives one long line; indent() adds line breaks and spaces for people.","ElementTree.write() saves to a file or stream; xml_declaration=True adds the first line.",
 "Element, SubElement.","tostring; indent.","write with declaration.","< becomes &lt;.","What happens to <?")
cs(40,"read a namespace and xsi:nil","i and a:i are different elements.","What is the full attribute name?",
 "The book writes a missing value as xsi:nil; the prefix xsi stands for a web address declared in the document.","ElementTree shows the attribute under its full name in braces; it does not interpret nil: the text is None.","A name in a namespace is written {address}name; i and a:i are different elements.",
 "xsi stands for an address.","Full name in braces.","{address}name.","nil is not interpreted.","Full attribute name?")
cs(41,"read XML as a dictionary with xmltodict","One b gives a string; two give a list.","What does @type mark?",
 "parse() returns a dictionary; the attribute of phone has an @ in front of its key and its text is under #text.","One b gives a string; two b elements give a list; a program must expect both.","unparse() writes the dictionary back as XML and the round trip returns the same dictionary.",
 "@ for attributes.","One: str; two: list.","unparse round trip.","#text holds text.","What does @type mark?")
cs(43,"see entities expand and defusedxml refuse","Each level multiplies the size by ten.","How many characters are produced?",
 "A tiny cousin of the billion laughs attack: entity b stands for ten copies of entity a, and a stands for lol.","The standard parser expands the entities inside the document: 30 characters.","defusedxml raises an error at once for entities, so the document is never expanded.",
 "b is ten copies of a.","ElementTree expands: 30.","defusedxml refuses.","Each level times ten.","Characters produced?")
cs(47,"build a workbook to convert","append adds a row after the last one.","What does B2 hold?",
 "A new workbook has one sheet called Sales; it stands in for the book's spreadsheet files.","append() adds a row after the last one; create_sheet() adds a second sheet.","Save into memory and load again; the numbers stay numbers.",
 "Sheet Sales.","append; create_sheet.","Save, load, read B2.","B2 holds 120.","B2 holds?")
cs(48,"write one CSV file per sheet","Each file is named after the workbook and the sheet.","How many rows in book-Costs?",
 "The same kind of workbook is built in memory: a Sales sheet with two rows and a Costs sheet with one.","Loop over the sheets and write a file for each, named after the workbook and the sheet.","Each row of a sheet becomes one CSV row: Sales 2 rows, Costs 1 row.",
 "Sales and Costs sheets.","One file per sheet.","Sales 2 rows; Costs 1.","Name from the sheet.","Rows in Costs?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
