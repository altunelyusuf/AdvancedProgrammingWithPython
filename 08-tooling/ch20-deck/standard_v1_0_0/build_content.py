import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(7,"start the Gmail sign-in","Without a credentials file there is no sign-in.","Is the program logged in?",
 "ezgmail.init() looks for a credentials file in the working folder, here a fresh empty one.","The error says the file is missing; the scope is Gmail's full-access address.","LOGGED_IN stays False: no sign-in took place.",
 "A fresh empty folder.","Missing file error.","LOGGED_IN is False.","Credentials file first.","Logged in?")
cs(8,"send a message with EZGmail","The Gmail service here is a stand-in.","Who is the sender?",
 "A MagicMock replaces the Gmail service, so nothing is sent.","send() builds the message; the call is read back from the mock.","The decoded message shows To, From, Subject and the text.",
 "MagicMock as service.","send() builds a message.","Decode what was sent.","Nothing leaves.","Sender?")
cs(9,"read and search mail","A search returns threads, not strings.","What does the search send to Gmail?",
 "A message dictionary stands in for what Gmail returns.","GmailMessage reads sender, subject and body from it.","search() passes its text as the query q; the empty result is a list.",
 "A message dictionary.","sender, subject, body.","Query is RoboCop.","Threads come back.","Query sent?")
cs(10,"reply to a message","A reply keeps the thread.","Which thread is used?",
 "A message with a sender and a subject stands in for the mail received.","reply() sends a message in the same thread to the sender.","The thread id T1 is kept and the subject stays RoboCop.",
 "A received message.","reply sends in thread.","Thread T1 kept.","Same thread.","Thread used?")
cs(11,"download an attachment safely","A file name from outside is not safe.","Where does the file end up?",
 "A message with one attachment named ../tulips.txt stands in; the mock returns its bytes.","downloadAllAttachments() is asked to save into the folder inbox.","The folder inbox stays empty; tulips.txt lands in the working folder.",
 "A hostile file name.","Save into inbox.","File escapes inbox.","Never trust a name.","Where is it?")
cs(16,"build a message with EmailMessage","Plain text first, then the alternative.","What is the best body?",
 "EmailMessage holds the headers and a plain text body.","add_alternative() adds HTML; add_attachment() adds a file.","walk() lists every part; get_body() prefers html.",
 "Headers and text.","Alternative; attachment.","walk lists parts.","HTML is preferred.","Best body?")
cs(17,"write headers with accents","A header cannot hold a line break.","What is refused?",
 "A subject with a check mark and an address with accents are set.","The subject is encoded on the wire; parseaddr() splits name and address.","A value with a line break and Bcc is refused: header injection.",
 "Accents in headers.","Encoded subject.","Line break refused.","Injection blocked.","What is refused?")
cs(18,"upgrade to an encrypted connection","STARTTLS comes after the greeting.","What is the socket after starttls?",
 "A local test server gets a made-up certificate; nothing leaves this machine.","ehlo() shows that the server offers starttls.","starttls() answers 220 and the socket becomes an SSLSocket.",
 "Local test server.","ehlo shows starttls.","220; SSLSocket.","Encrypt after hello.","Socket type?")
cs(19,"see SMTP refusals","One refusal is a dictionary.","When is an exception raised?",
 "A test server refuses any address that contains the word refused.","sendmail() returns a dictionary of refused recipients when others were accepted.","When all are refused, SMTPRecipientsRefused is raised.",
 "Server refuses one.","Refused ones returned.","All refused: raised.","Check the result.","Raised when?")
cs(20,"compare envelope and headers","Receivers come from the envelope.","Did the boss get the mail?",
 "A test server keeps what it receives; the text has headers for Jon only.","sendmail() takes the sender and the receivers as arguments.","Both receivers got it; the boss is not named in the text.",
 "Server keeps mail.","Envelope lists receivers.","Boss not in text.","Bcc works this way.","Boss got it?")
cs(25,"build a gateway address","Two carriers share one domain.","How many domains are there?",
 "A dictionary maps carriers to gateway domains.","address() joins the number and the domain.","Four carriers use three domains; Verizon and Xfinity Mobile share one.",
 "Carrier to domain.","number plus domain.","4 carriers, 3 domains.","Domains are shared.","How many domains?")
cs(26,"count text segments","The alphabet decides the limit.","Which text needs UCS-2?",
 "A set holds the GSM-7 characters; any other character needs UCS-2.","Limits are 160 or 153 per piece in GSM-7, 70 or 67 in UCS-2.","The dotless i makes the last text UCS-2.",
 "GSM-7 set.","Limits per piece.","Dotless i: UCS-2.","One character changes it.","Needs UCS-2?")
cs(31,"publish with one POST","The request is prepared, not sent.","What is the content type?",
 "A Request is prepared but never sent.","The method, the address and the body are read off it.","The length is 13 and no content type was set.",
 "Prepared request.","POST, address, body.","13; type None.","Nothing is sent.","Content type?")
cs(32,"send title, priority and tags","Headers carry only latin-1.","What fails in a header?",
 "Title, Tags and Priority go in headers of the prepared request.","The three values come back unchanged.","A title with a dotless i cannot be encoded in latin-1.",
 "Three headers.","Values unchanged.","Encode error.","Headers are latin-1.","What fails?")
cs(33,"parse the message stream","One JSON object per line.","How many are messages?",
 "Three lines stand in for the stream: one open event and two messages.","Each line is read with json.loads().","The times are printed in UTC; a missing title shows a dash.",
 "Three stream lines.","loads per line.","Time in UTC.","One object per line.","How many messages?")
cs(34,"measure a topic name","A topic name works like a password.","How many bits does it hold?",
 "A name of 18 letters and digits holds at most about 107 bits.","A guessable 8-letter name holds 47.6 bits.","secrets.token_urlsafe(18) gives 24 characters with 144 bits.",
 "18 characters.","8 letters: 47.6.","token_urlsafe: 144.","Randomness matters.","Bits in name?")
cs(37,"find the unsubscribe link","The link text is the clue.","Which link is found?",
 "A parser class remembers the href of each link it passes.","The data of a link is tested for the word unsubscribe.","Only the first link is kept; the header is split by commas.",
 "Parser remembers href.","Test link text.","One link kept.","Header split.","Link found?")
cs(38,"decide on an umbrella","A missing chance counts as zero.","Is Friday an umbrella day?",
 "Two forecast periods stand in for the weather service answer.","A None chance becomes 0; the umbrella rule is 50 or more.","The word rain is absent from both texts; the chance decides.",
 "Two periods.","None becomes 0.","Chance decides.","Word is not enough.","Friday umbrella?")
cs(39,"control a computer by mail, safely","Only listed commands run.","Which mails run a command?",
 "The password is compared with compare_digest(); the name must be in the allowed list.","Only a listed name starts a program.","A wrong password and an unlisted name are refused; hello runs.",
 "Password first.","Allowed list only.","Only hello runs.","Never run mail text.","Which runs?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
