import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(6,"see that an .xlsx file is a zip of parts","The zip is made in memory; no disk file is needed.","How many parts are in the zip?",
 "Workbook() makes a new workbook; save() writes the .xlsx bytes into memory.","An .xlsx file is an ordinary zip archive; the names inside are its parts.","A new workbook holds nine parts, such as the workbook, a sheet and the styles.",
 "A workbook saved in memory.","The names are the parts.","Nine parts in the zip.","Saved in memory.","How many parts?")
cs(8,"list the sheets and find the active one","create_sheet takes an optional position.","Which sheet is active?",
 "A new workbook has one sheet named Sheet; create_sheet adds one at the end or at an index.","load_workbook opens the saved bytes again; sheetnames lists the tabs in order.","The order is Sheet, Sheet3, Sheet2, and Sheet is the active one.",
 "Add sheets; one at index 1.","load_workbook reopens it.","Sheet is active.","An index sets the place.","Which sheet is active?")
cs(11,"read a cell by name and by row and column","cell() counts rows and columns from 1.","What is at row 2, column 2?",
 "append writes one row below the last used row; three rows stand in for the fruit sheet.","A cell is found by its name or by cell(row, column); max_row and max_column give the size.","A1 is Apples, row 2 column 2 is 85, and B3 is the coordinate of row 3, column 2.",
 "append adds rows.","Name or row and column.","A1 Apples; r2 c2 is 85.","Counting starts at 1.","What is at r2 c2?")
cs(13,"convert between column letters and numbers","Letters count like digits without a zero.","What letter is 900?",
 "get_column_letter turns a number into letters; column_index_from_string turns them back.","Column 27 is AA, 900 is AHP and the last column is XFD, number 16384.","There is no column 0: the wrong number raises a ValueError.",
 "Number to letters.","27 is AA; XFD is last.","Column 0 raises ValueError.","No zero digit.","What letter is 900?")
cs(14,"take a slice, a column and the generators","A slice gives a tuple of rows of cells.","How many cells in each row?",
 "A small sheet of three rows and three columns.","A slice such as A1:C2 gives a tuple of rows, each a tuple of cells.","ws['B'] is the whole column B; rows and columns are generators, not lists.",
 "Three rows, three columns.","A slice gives rows.","rows and columns: generators.","Rows of cell tuples.","Cells per row?")
cs(16,"see a cell's data type","A string stays a string; SEPT2 never becomes a date.","What type is B1?",
 "A datetime, a string and a number go into cells as they are.","data_type is d for a date, s for a string and n for a number.","A1 prints as a date, B1 as a string and C1 as a number.",
 "Three Python values.","d, s and n are types.","Date, string, number.","SEPT2 stays text.","What type is B1?")
cs(18,"see that looking at a cell creates it","One look at row 40 raised max_row to 40.","What is max_row afterwards?",
 "A sheet with one value in A1 has one used row.","Only looking at row 40 with cell() creates that cell.","max_row becomes 40, so a loop up to it reaches empty rows.",
 "One value: one used row.","cell(row=40) creates it.","max_row is now 40.","A look creates the cell.","What is max_row?")
cs(19,"read a big file row by row","read_only=True keeps memory small.","Which rows come out?",
 "A stand-in file with five rows and two columns is saved in memory.","read_only=True reads row by row without holding every cell.","iter_rows with values_only gives plain tuples: rows 2 to 4 here.",
 "Five rows, two columns.","read_only saves memory.","Rows 2 to 4 as tuples.","A big file, row by row.","Which rows come out?")
cs(22,"read the census sheet row by row","The loop starts at row 2 because row 1 holds headers.","How many rows are printed?",
 "A header row is written first; the real file has 72,865 tract rows.","Three tracts in two states and two counties are appended.","The loop reads columns B, C and D: state, county and population.",
 "A header row first.","Three tracts appended.","Rows 2 to 4, columns B-D.","Row 1 is the header.","Rows printed?")
cs(23,"tally tracts and population with setdefault","setdefault leaves an existing entry alone.","How many people in Anchorage?",
 "The rows the last loop read are typed in so that this example stands alone.","setdefault creates a missing entry once: first the state, then the county.","Each tract adds one to the count and its population to the sum.",
 "Rows typed in.","setdefault: state, county.","Add one tract each.","Created once only.","People in Anchorage?")
cs(24,"save the tally as a Python file","pformat gives text that is valid Python.","What does exec restore?",
 "The result of the tally of Project 9 is typed in so that this example stands alone.","pformat turns the dictionary into text; the book writes it to census2010.py.","exec reads the text back, and the population of Anchorage is 7155.",
 "A typed-in tally.","pformat makes text.","exec brings allData back.","Valid Python text.","What does exec restore?")
cs(25,"correct prices and keep the formulas","A formula is text that starts with an equal sign.","Which column changes?",
 "Garlic and celery carry wrong prices; each total is a formula.","The correct prices are a dictionary; a name found in it gets its new price in column B.","The formulas in column D stay as they are.",
 "Wrong prices, formulas.","Dictionary of new prices.","Column B changes only.","Formulas stay.","Which column changes?")
cs(28,"write a workbook: title, sheets, remove, save","save replaces an old file without asking.","Which sheets remain?",
 "A new workbook gets a renamed sheet and A1 filled; nothing is on disk yet.","create_sheet puts a sheet at a position; remove takes one away.","save writes the whole workbook; loading it again proves what was written.",
 "Rename; fill A1.","create_sheet, remove.","save, then load.","Nothing on disk yet.","Which sheets remain?")
cs(29,"see that a formula is only text","data_only asks for the stored result.","What is the cached result?",
 "A formula is a string that starts with an equal sign; its data type is f.","data_only=True asks for the result that a spreadsheet program stored.","No program opened the file, so the result is None.",
 "A formula is text; type f.","data_only: stored result.","No cached result: None.","openpyxl never calculates.","Cached result?")
cs(31,"compare ROUND in a spreadsheet and in Python","Python rounds the binary float; a spreadsheet rounds the decimal shown.","Which values differ?",
 "Each text becomes a float for Python's round and a Decimal for the spreadsheet rule.","ROUND_HALF_UP takes a half away from zero.","0.125 is exact and goes to the even digit; the others sit just off the half.",
 "Float versus Decimal.","Half up, away from zero.","Binary floats sit off the half.","Binary versus decimal.","Which values differ?")
cs(33,"insert blank rows and watch the formula","insert_rows does not rewrite references inside formulas.","Where did the sum go?",
 "The practice program reads a row number and a count from sys.argv; a list stands in.","insert_rows puts two blank rows at row 3.","The sum moved to B8 but still says B1:B5.",
 "A list stands in for argv.","Two blank rows at row 3.","Sum at B8; formula unchanged.","References stay put.","Where did the sum go?")
cs(37,"draw a multiplication table with bold headings","The empty corner A1 prints as None.","What is the corner?",
 "N comes from the command line; here it is 4. Font comes from openpyxl.styles.","The first row and column hold the headings 1 to N, in bold.","The other cells hold the products; the corner stays empty.",
 "N is 4; import Font.","Bold headings 1 to N.","Products; corner is None.","The corner is empty.","What is the corner?")
cs(38,"set the font style of cells","A style object cannot be changed.","Which cell shows the default?",
 "Font keeps only the options you give: A1 a size and italic, B3 a name and bold.","A1 has no name and B3 has no size.","Calibri 11 is the default for unstyled cells such as C5; to change one option, assign a new Font.",
 "A1 size, B3 name.","Unset options show None.","C5 shows Calibri 11.","Styles are immutable.","Which shows the default?")
cs(39,"adjust rows and columns","Reading a dimension creates it too.","Which columns are listed?",
 "Row height is in points and column width in characters.","A column can be hidden without being deleted.","Only the rows and columns that were set are listed: B and D, and row 5.",
 "Points and characters.","Hidden, not deleted.","Listed: B, D and row 5.","A read creates it.","Which are listed?")
cs(40,"merge and unmerge cells","A merged cell is read-only.","What is G2 after the merge?",
 "merge_cells joins F1:I3 into one; only the top-left cell is a real Cell.","The other eleven are MergedCell objects; writing to one raises AttributeError.","After unmerge_cells the text stays top-left and the others are ordinary cells again.",
 "Merge F1:I3.","G2 refuses a write.","Unmerge: text stays top-left.","Eleven MergedCells.","What is G2?")
cs(41,"freeze rows and columns","The named cell is the first one that scrolls.","What does C2 freeze?",
 "Three settings are tried, each on a new sheet.","The pane's xSplit and ySplit tell what is frozen.","A2 freezes row 1, B1 freezes column A and C2 freezes both.",
 "A2, B1 and C2.","xSplit and ySplit.","A2 row; B1 column; C2 both.","First cell to scroll.","What does C2 freeze?")
cs(44,"add a bar chart to a sheet","Reference names cells by their corners.","How many charts are on the sheet?",
 "Ten squares in column A are the data of the chart.","Reference names the cells; Series wraps them with a title; BarChart is the chart.","append puts the series in; add_chart places it with its corner at C2.",
 "Ten squares in A.","Reference, Series, BarChart.","append, then add_chart.","Corner cells name a block.","How many charts?")
cs(45,"give a Reference its corners","The order is column first, then row.","What does row_2 cover?",
 "Reference needs a worksheet and four numbers that name the corners of a block.","The order is min_col, min_row, max_col, max_row.","Column B gives B1 to B10 and the row gives A2 to J2.",
 "A sheet and four numbers.","Column before row.","B1:B10 and A2:J2.","The book says row first.","What does row_2 cover?")
cs(46,"look inside a saved chart","A chart is XML; an application draws it.","Which parts hold the chart?",
 "A new sheet, and the two pieces of openpyxl that a chart needs.","A small chart of three values is added to the sheet.","The saved zip has a drawing part and a chart part of its own.",
 "New sheet, chart tools.","Three values charted.","A drawing and a chart part.","XML describes it.","Which parts?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
