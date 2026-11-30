import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"open, ask and close a connection","A closed connection refuses every statement.","What is the answer row?",
 "connect() opens a database; ':memory:' keeps it in RAM only.","execute() sends one statement and fetchone() takes the first row, a tuple.","close() ends the connection, and the next statement raises ProgrammingError.",
 "':memory:' lives in RAM.","execute, fetchone: a tuple.","Closed: ProgrammingError.","The error is caught.","The answer row?")
cs(10,"create a STRICT table and read its schema","STRICT makes each column type a rule.","Which tables are listed?",
 "STRICT makes each column type a rule; NOT NULL refuses a cat without a name.","sqlite_schema is where SQLite keeps its own list of tables.","PRAGMA table_info lists position, name, type, NOT NULL flag, default and key flag.",
 "STRICT: types are rules.","sqlite_schema lists tables.","table_info lists columns.","Made in memory.","Which tables?")
cs(11,"compare a STRICT and a plain table","In a plain table the type is only a preference.","Which table stores Hello?",
 "Two tables have the same column; the first is STRICT, the second plain.","The text Hello goes into both: STRICT refuses it, the plain table stores it.","The text 42 becomes an integer in the STRICT table; typeof names the storage class.",
 "One STRICT, one plain.","Hello: refused or stored.","'42' becomes 42.","Plain type: a preference.","Which stores Hello?")
cs(13,"insert rows and read them back","executemany runs one statement per tuple.","How many rows changed?",
 "A small table of cats is kept in memory.","One row is typed into the statement; executemany adds two more.","fetchall returns a list of tuples; the hidden rowid numbers rows from 1.",
 "Cats table in memory.","One row; then two.","fetchall; rowid from 1.","One run per tuple.","Rows changed?")
cs(14,"see a rowid number reused","Without AUTOINCREMENT a freed number may return.","What id does the new row get?",
 "An INTEGER PRIMARY KEY column is another name for the rowid; SQLite numbers new rows itself.","rowid and id are the same number; row 3 is deleted and a new row is added.","The new row takes number 3 again.",
 "Key is the rowid.","Delete row 3; add one.","New row gets 3.","Freed numbers return.","New id?")
cs(17,"narrow a result with WHERE, ORDER BY, LIMIT","The ? is filled from the tuple.","Who is heaviest of all?",
 "Three cats have a fur colour and a weight in kilograms.","WHERE keeps the black cats and ORDER BY kg DESC puts the heaviest first.","LIMIT 2 stops after two rows: Miguel and Zophie.",
 "Three cats.","WHERE, ORDER BY.","LIMIT 2.","? from a tuple.","Heaviest of all?")
cs(19,"compare LIKE and GLOB","LIKE ignores case for the 26 ASCII letters only.","What does GLOB return for Zo*?",
 "A helper runs a statement and returns its rows, so each line stays short.","1 means a match, 0 none; LIKE ignores case, GLOB does not.","For é and É, LIKE finds no match.",
 "A helper q().","1 matches, 0 not.","LIKE: ASCII only.","GLOB is case sensitive.","GLOB for Zo*?")
cs(20,"see that NULL is not a value","Comparing with NULL is never true.","Which query finds Mandy?",
 "A table for cats and a helper q() that runs a statement.","Mandy's fur is NULL; count(*) counts rows and count(fur) skips the NULL.","= NULL and != 'black' find nothing; only IS NULL finds Mandy.",
 "Table and helper.","count(*) 3, count(fur) 2.","Only IS NULL finds her.","No value is known.","Which finds Mandy?")
cs(22,"change many rows and report them","RETURNING needs SQLite 3.35 or newer.","How many rows are updated?",
 "Three cats with weights; isolation_level=None saves each statement at once.","One UPDATE changes every row the WHERE selects; rowcount says 2.","DELETE ... RETURNING name hands back Jacob, the deleted row.",
 "Autocommit on.","UPDATE: 2 rows.","RETURNING: Jacob.","Needs 3.35.","Rows updated?")
cs(23,"fill placeholders by position and by name","The value travels beside the statement.","What does the name query return?",
 "A ? takes the next value of a tuple; a :name takes the value of that key in a dictionary.","An empty table of cats in memory is filled by the ? form.","The value travels beside the statement, never inside it.",
 "? by position.","Table filled.",":name by key.","Never inside the SQL.","Name query returns?")
cs(24,"see a pasted value rewrite a query","A placeholder keeps the text a plain value.","How many rows does the attack find?",
 "Two cats; a web form asks a visitor for a cat's name.","Pasted into the statement, the text closes the quote and adds OR '1'='1', which is always true: 2 rows.","Bound with a placeholder, the same text is only a name: 0 rows.",
 "Two cats; a form.","Pasted: 2 rows.","Bound: 0 rows.","Always-true clause.","Rows for the attack?")
cs(28,"keep or undo with a transaction","In autocommit, every statement is saved at once.","What is the count after rollback?",
 "In autocommit mode every statement is saved at once unless you open a transaction; n() reads the row count.","Inside the transaction the new row is visible; rollback throws it away.","Commit makes the change permanent and ends the transaction.",
 "Autocommit; n() counts.","Rollback: 0 rows.","Commit: 1 row.","BEGIN opens one.","Count after rollback?")
cs(29,"see that a failing statement changes nothing","A statement is atomic.","How many rows remain?",
 "A table whose column refuses NULL; n() reads the number of rows.","Three rows in one statement; the third breaks the rule, so the whole statement is refused.","The rows 1 and 2 were undone too; a good insert then adds two.",
 "NOT NULL column.","Whole statement refused.","0 rows, then 2.","All or none.","Rows remaining?")
cs(31,"commit or roll back with a with block","A with block commits or rolls back.","How many rows are left?",
 "A table that refuses NULL, and n(), which reads the row count.","Leaving the with block without an error commits the insert.","An error inside the block rolls back every change in it, the good row 2 too.",
 "NOT NULL; n().","No error: commit.","Error: roll back.","Rows left: 1.","Rows left?")
cs(32,"see that with conn does not close","closing() closes at the end of its block.","Does the connection still answer?",
 "A with block on the connection ends a transaction; it does not close the connection.","contextlib.closing() closes the connection at the end of its block.","Then the next statement is refused with ProgrammingError.",
 "with does not close.","closing() closes.","Next statement refused.","Still answers.","Still answers?")
cs(34,"alter and drop tables","DROP COLUMN needs SQLite 3.35.","What does the old row hold in kg?",
 "A table with one row shows what the changes do.","A column is added and one is renamed; the old row keeps NULL in the new column.","DROP COLUMN, DROP TABLE IF EXISTS and DROP TABLE leave nothing: the count is 0.",
 "One row.","ADD, RENAME.","DROP: nothing left.","Old row: NULL.","kg for the old row?")
cs(36,"see which searches use an index","SEARCH uses an index, SCAN reads every row.","Which query searches?",
 "An index on the fur column is a sorted list that points to the rows.","EXPLAIN QUERY PLAN says how SQLite would run a query; the first word is kept.","Only the query on the indexed column searches; the other two scan.",
 "Index on fur.","EXPLAIN QUERY PLAN.","SEARCH, SCAN, SCAN.","SEARCH or SCAN.","Which searches?")
cs(37,"see a database file and VACUUM","DELETE keeps the space; VACUUM gives it back.","Is the file smaller after DELETE?",
 "A new folder and a path in it; no database file exists yet.","connect() creates the file; 2,000 rows of 100 characters fill it.","DELETE leaves the file as big as before; VACUUM rebuilds it smaller.",
 "No file yet.","connect() makes it.","DELETE same; VACUUM smaller.","Space is kept.","Smaller after DELETE?")
cs(41,"switch on foreign keys","Foreign keys are off until you switch them on.","Is meal 99 accepted?",
 "SQLite does not enforce foreign keys until you switch them on, once per connection.","ing.meal_id must name a row of meals; REFERENCES points to its primary key.","Meal 1 exists, so flour is accepted; meal 99 does not, so salt is refused.",
 "Off until switched on.","meal_id must exist.","Flour in; salt refused.","Once per connection.","Meal 99 accepted?")
cs(42,"compare INNER JOIN and LEFT JOIN","The number in cat_id is the id of the cat.","Who is missing from INNER JOIN?",
 "Two tables: the cats, and the vaccinations they received.","Mandy has no vaccination yet; cat_id holds the id of the cat.","INNER JOIN drops Mandy; LEFT JOIN keeps her with None for the vaccine.",
 "Cats and vaccinations.","Mandy has no shot.","INNER drops; LEFT keeps.","cat_id is an id.","Who is missing?")
cs(43,"copy a database with backup","The copy is a snapshot.","How many rows after a later change?",
 "A memory database with two cats; memory databases vanish when the program ends.","backup() copies every page of the source into a database in a file.","The copy is a snapshot: a later change to the source does not reach it.",
 "Two cats in memory.","backup() copies pages.","Copy stays at 2.","A snapshot.","Rows after a change?")
cs(44,"turn a database into SQL text","iterdump yields statements one line at a time.","What does the dump start with?",
 "A database with one table and one row.","iterdump() yields the SQL statements that rebuild the database.","executescript() runs the whole text at once; the new database holds the same row.",
 "One table, one row.","iterdump gives SQL.","executescript replays it.","One line at a time.","How does it start?")
cs(45,"copy a closed database file","Commit and close before copying.","Why close first?",
 "A database file in a new folder, opened with connect() and a path.","Commit and close first: a copy of a file that is being written can be broken.","The file is an ordinary file, so shutil copies it; the copy opens like any database.",
 "A file in a new folder.","Commit and close.","shutil.copyfile.","Close, then copy.","Why close first?")
cs(48,"find bad data with a join","Year-month-day text compares correctly.","Whose shot is dated before birth?",
 "Two cats and their shots are typed in; Toby's FVRCP shot is dated before his birth.","Dates written year-month-day compare correctly as text.","LEFT JOIN, GROUP BY and HAVING find Zophie and Toby with fewer than two kinds.",
 "Two cats typed in.","Text dates compare.","Zophie and Toby.","Toby's FVRCP.","Whose shot is early?")
cs(49,"find meals you can cook","A meal with none missing can be cooked.","Which meal can be cooked?",
 "One table holds a meal and one ingredient per row.","Two meals and what they need; have is what the kitchen holds.","For each meal count the missing ingredients; the Omelette has none missing.",
 "One ingredient per row.","have: egg, butter...","Omelette has none missing.","None missing.","Which can be cooked?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
