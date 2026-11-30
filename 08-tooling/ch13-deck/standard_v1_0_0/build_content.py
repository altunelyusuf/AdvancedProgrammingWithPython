import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(6,"cut a URL into its five named parts","The fragment is kept by the browser and not sent to the server.","Which part holds the key?",
 "urlsplit cuts one address into named parts; this one asks a weather API for the place Boston.","The loop prints each part with its name: scheme, netloc, path, query and fragment.","The query holds q=Boston&appid=KEY; the fragment top stays in the browser.",
 "urlsplit cuts the address.","Print each named part.","Query holds the key.","Fragment stays local.","Which part holds the key?")
cs(7,"write and read percent codes","A plus sign and %2C turn back into a space and a comma.","What does a space become?",
 "quote writes a space as %20 and a comma as %2C, because an address may not hold them.","parse_qs reads the name=value pairs back into a dictionary of lists.","The plus sign and %2C return as a space and a comma.",
 "quote writes %20 and %2C.","parse_qs reads pairs back.","Codes turn back to text.","+ and %2C turn back.","What is a space?")
cs(8,"name a status code and its class","The first digit is the class of the reply.","Which class is 404?",
 "Every reply starts with a three-digit status code.","HTTPStatus names the code, and division by 100 gives the class.","Two is success, three redirection, four a client error and five a server error.",
 "Every reply has a code.","HTTPStatus gives the phrase.","Code // 100 is the class.","First digit is the class.","Which class is 404?")
cs(9,"name your program in the user agent","A server can tell a script from a browser by this header.","What is the default name?",
 "Python's own downloader announces itself as Python-urllib.","A Request with a headers dictionary carries your own name instead.","A polite program names itself, ideally with a contact.",
 "Default: Python-urllib.","Request carries a header.","Name yourself: MyBot/1.0.","Scripts can be refused.","What is the default?")
cs(10,"ask robots.txt before fetching","can_fetch is a request, not a lock.","Which paths are refused?",
 "RobotFileParser reads the rules of a robots.txt, here given as a list of lines.","can_fetch answers True or False for each path.","Only /project/x/ is allowed; /simple/ and /account/ are refused.",
 "Parse the rule lines.","can_fetch tests each path.","One True, two False.","A request, not a lock.","Which are refused?")
cs(12,"wait between pages as the site asks","The fake clock shows the pause without really waiting.","When is page b fetched?",
 "Crawl-delay is a pause in seconds; Request-rate is pages per seconds.","The parser returns a pause of 2 and a rate of 3 pages per 20 seconds.","A fake clock shows one fetch, then a pause of two seconds.",
 "Site states its pace.","Pause 2; rate 3 per 20.","Fake clock, no real wait.","No real waiting.","When is page b?")
cs(17,"ask your own browser to show a page","open shows a page but cannot read it.","What does open return?",
 "A recording stand-in replaces open, so no window opens here.","open returns True when a browser was started.","The recorder holds the address; the program never sees the page.",
 "A stand-in records.","open returns True.","The page is not read.","No window opens.","What does open return?")
cs(18,"build a map address from command-line words","Item 0 of argv is the script name.","How many words are in argv?",
 "argv holds the typed words, with the script name first; the list is typed in by hand.","Join the words after the script name and percent-encode them.","The search address plus the quoted text is the map address.",
 "argv: eight words.","Join argv[1:], quote.","Add to the search address.","Script name comes first.","How many words?")
cs(19,"read a reply's type and body","A data: address needs no network.","How many bytes are in the body?",
 "urlopen fetches an address; a data: address carries its text inside.","The reply has a content type and a body of bytes.","decode turns the sixteen bytes into the text Romeo and Juliet.",
 "data: needs no network.","Type and body of bytes.","decode makes text.","No network is used.","How many bytes?")
cs(21,"stop on a bad reply","A code of 400 or more is an error.","Which codes stop the run?",
 "The stand-in raises an error for a code of 400 or more and names the problem.","Call it after every download; a good reply passes quietly.","404 and 500 stop the program before an error page is saved.",
 "400 or more raises.","Check every download.","404 and 500 stop.","Check before saving.","Which codes stop?")
cs(22,"save a download in chunks","Each chunk is written in binary mode.","How long is the last chunk?",
 "A downloaded file is bytes; a short body stands in for a large file.","iter_content hands out the body in pieces of a chosen size.","write returns the bytes saved: 16, 16 and 10.",
 "Bytes stand in for a file.","iter_content yields pieces.","write gives 16, 16, 10.","Binary mode.","Last chunk length?")
cs(25,"read a JSON reply into data","The top level of the reply is a dictionary.","What is the weather?",
 "json.loads turns the JSON text into dictionaries, lists, numbers and strings.","Reach inside with keys and list positions, one step at a time.","The run prints Boston and Clouds, and the dictionary's three keys.",
 "loads makes data.","Keys and positions.","Boston, Clouds.","Top level: a dict.","What is the weather?")
cs(26,"convert Kelvin to Celsius and Fahrenheit","The weather API reports Kelvin.","What is 285.44 K in Celsius?",
 "Subtract 273.15 for Celsius, then scale and shift for Fahrenheit.","The format %.1f keeps one decimal.","285.44 Kelvin prints as 12.3 C and 54.1 F.",
 "Minus 273.15 is Celsius.","%.1f keeps one decimal.","12.3 C and 54.1 F.","Kelvin to Celsius.","285.44 K in Celsius?")
cs(27,"build an endpoint address with a secret key","A key is a password; hide it in logs.","Which part is secret?",
 "The endpoint is one service's address; the parameters say which place.","urlencode joins the pairs with ampersands.","The logged copy replaces the key with three stars.",
 "Endpoint plus parameters.","urlencode joins pairs.","Log with the key hidden.","Hide the key in logs.","Which part is secret?")
cs(31,"list the tags and attributes of a page","b sits inside p; a stands beside p.","Which tag has no attributes?",
 "HTMLParser calls handle_starttag for every opening tag.","feed walks through the page text.","Three tags print: p with an id, b with none, a with a class and an address.",
 "A hook for opening tags.","feed walks the page.","p, b and a print.","Nested tags.","Which tag has none?")
cs(32,"select, get text and get an attribute","No match gives an empty list.","How many matches for #a?",
 "ElementTree reads a well-formed page; Beautiful Soup is not part of Python.","A path with an id plays select('#a'); itertext gives the text.","A path with a class and a child finds the link; get reads href.",
 "ElementTree reads the page.","A path plays select.","get reads one attribute.","No match: empty list.","Matches for #a?")
cs(34,"compare a pattern with a parser","The second link has a class before its href.","Which link is missed?",
 "The pattern expects href right after a, so it misses the second link.","A parser reads attributes by name, whatever their order.","Both links are found; keep patterns for plain text.",
 "The pattern misses one.","A parser reads by name.","Parser finds both.","Order of attributes.","Which is missed?")
cs(35,"collect each link of a site once","Other sites are skipped.","How many pages remain?",
 "A page holds relative links, links with a fragment and links to other sites.","urljoin makes each link absolute; urldefrag drops the fragment.","Only same-site links not seen before are kept: two pages remain.",
 "Four kinds of link.","Absolute, no fragment.","Two pages remain.","Other sites skipped.","How many remain?")
cs(36,"find the comic image and the Prev link","Two slashes at the start borrow the scheme.","What is the image address?",
 "The image sits in the element with the id comic; the Prev link has rel prev.","Two paths find the image address and the previous comic.","urljoin makes both full addresses.",
 "Image inside id comic.","Two paths.","urljoin completes them.","Starts with two slashes.","Image address?")
cs(37,"open the first search results","The stand-in records; no tab opens.","How many tabs open?",
 "A recording stand-in replaces open; the results page holds three links.","Select all links, keep the first two and open each.","It prints three found and the two addresses opened.",
 "Stand-in records opens.","Keep the first two.","Three found, two opened.","No tab opens.","How many tabs open?")
cs(41,"see a page that a script builds","The source holds an empty element and a script.","What does the source text show?",
 "This page writes its own text with a script.","requests and a parser see only the empty element.","A browser runs the script; the toy does it by hand.",
 "Empty div plus script.","The parser sees None.","A browser runs the script.","Source has no text.","Text in the source?")
cs(43,"compare find_element and find_elements","Selenium raises NoSuchElementException; here IndexError.","What does find_elements give for h1?",
 "find_elements returns a list, possibly empty; find_element returns the first match.","Two paragraphs are found, and the first says one.","A search for h1 gives an empty list, and find_element fails.",
 "List, maybe empty.","Two found, first is one.","find_element fails on none.","IndexError stands in.","Result for h1?")
cs(44,"follow the four Playwright steps","The real program also calls p.firefox.launch().","What does locator return?",
 "A stand-in page: goto visits an address and locator names an element.","new_page opens a fresh tab.","The with block starts the tool; the steps are start, new page, goto, locator.",
 "A stand-in page.","new_page: a fresh tab.","Four steps in a with block.","Real locator waits.","What does locator give?")
cs(46,"wait until the element is there","Selenium looks once; Playwright keeps looking.","On which look is the text found?",
 "Each entry of looks is one look: nothing, nothing, then the text.","The function returns the text and its look, or a timeout.","Five looks find the text on the third; two looks time out.",
 "Three looks.","Text and look number.","5 looks win; 2 time out.","Playwright keeps looking.","Which look finds it?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={"44":[["the real program adds"," "]]},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={"44":9},row=ROW,connectors={},resize={"44":[["result label",4.28,None],["Rounded Rectangle 9",4.52,0.38],["arrow",4.71,None],["Rounded Rectangle 11",4.52,0.38],["Rounded Rectangle 13",4.52,0.38],["Rounded Rectangle 15",4.52,0.38],["TextBox 16",4.92,0.16],["TextBox 17",4.92,0.16],["TextBox 18",4.92,0.16],["TextBox 19",4.92,0.16],["visual note",4.92,0.16]]})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
