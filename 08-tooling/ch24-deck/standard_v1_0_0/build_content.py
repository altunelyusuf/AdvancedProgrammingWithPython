import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(8,"check versions and tools","Speech needs two helper programs.","Is a sound device present?",
 "The program prints the Python version and the version of four packages.","shutil.which() looks for ffmpeg and espeak-ng on the path.","Both are found; the sound device /dev/snd is absent here.",
 "Versions first.","which() finds tools.","Tools yes; sound no.","No sound device.","Sound device?")
cs(9,"queue speech and run it","say() only queues the text.","What does say() return?",
 "Two handlers record when an utterance starts and ends.","say() returns None and nothing has happened yet; runAndWait() speaks.","A second runAndWait() in a child process does not come back within 5 seconds.",
 "Handlers record.","say queues.","Twice: stuck.","runAndWait once.","say() returns?")
cs(13,"list and choose voices","The voice id picks the voice.","How many voices exist?",
 "getProperty('voices') lists the voices: 131 here.","The first voice is Afrikaans, male, with no age.","The second voice is chosen by its id and saves a WAV file of 1.48 seconds.",
 "131 voices.","First: Afrikaans.","Second: Amharic.","setProperty by id.","How many voices?")
cs(14,"measure rate and volume","Rate changes the length.","What does volume 5 give?",
 "measure() speaks the fox sentence at one setting and returns the audio, its seconds and its peak.","Rates from 50 to 400 shorten the audio from 6.46 to 1.26 seconds.","Volume 0.0 gives peak 0; volume 5 is cut at 32768.",
 "measure() speaks.","Rate 50 to 400.","Volume 5 is cut.","Rate sets length.","Volume 5?")
cs(15,"save speech to a WAV file","The file appears after runAndWait().","Is the file there before?",
 "save_to_file() queues the text; before runAndWait() the file does not exist.","The WAV file has 1 channel, 2 bytes per sample and 22050 frames per second.","An mp3 name still gives a WAV file inside: it starts with RIFF and WAVE.",
 "Queue the save.","1 channel; 22050.","mp3 name: WAV.","Run to write.","File before?")
cs(19,"compare the three models","Bigger models are slower to load.","How big is small?",
 "whisper.available_models() lists 14 models.","tiny has 37.2 M parameters, base 71.8 M and small 240.6 M.","The file sizes are 75, 145 and 483 million bytes; cuda is not available.",
 "14 models.","tiny, base, small.","Sizes in bytes.","No cuda here.","How big is small?")
cs(20,"transcribe and measure the errors","Bigger models make fewer errors.","Which model is worst?",
 "pyttsx3 speaks the fox sentence into fox.wav.","Each model transcribes it and wer() scores the text.","tiny scores 0.6; base and small score 0.1.",
 "Speak into a file.","transcribe each model.","tiny 0.6; others 0.1.","Lower WER is better.","Worst model?")
cs(21,"load audio through ffmpeg","load_audio() calls ffmpeg.","What if ffmpeg is missing?",
 "load_audio() returns a float32 array of 40970 samples.","With an empty PATH the call raises FileNotFoundError for ffmpeg.","The array is converted to 16-bit values for the picture.",
 "float32 array.","PATH removed.","FileNotFoundError.","ffmpeg is needed.","If missing?")
cs(22,"let Whisper detect the language","Short clips are guessed wrongly.","What does tiny hear for Turkish?",
 "Three sentences are spoken, one per language, with a tiny and a base model.","The detected language is read from each result.","Turkish is heard as th by both; Italian as ko by tiny; an unknown language raises ValueError.",
 "Three languages.","Read the language.","tr: th; it: ko.","Name the language.","Turkish heard as?")
cs(28,"write subtitle files","Each format has its own time style.","Is docx a format?",
 "Two segments with start and end times stand in for the book's example.","get_writer() writes srt, vtt and tsv files from them.","All three equal the book's files; docx raises KeyError.",
 "Two segments.","srt, vtt, tsv.","Same as the book.","SRT uses a comma.","docx a format?")
cs(29,"make shorter cues with word times","Word times allow shorter lines.","How many blocks result?",
 "A downloaded recording is transcribed with the tiny model.","Without word times 26 segments give 26 blocks.","With word times and max_line_width 30 the result is 31 blocks.",
 "Fetch, transcribe.","26 segments, 26 blocks.","Width 30: 31 blocks.","Word times needed.","How many blocks?")
cs(30,"read the page, not the file","extract_info() downloads nothing.","How many keys are present?",
 "extract_info(URL, download=False) reads the page information only.","7 of the 13 chapter keys are here; thumbnail and channel keys are missing.","sanitize_info() makes it storable: metadata.json holds 55 keys.",
 "download=False.","7 of 13 keys.","55 keys saved.","Page, not file.","Keys present?")
cs(31,"download and convert the audio","download() takes a list.","What does download() return?",
 "The options choose the best audio and convert it to m4a with ffmpeg.","download() returns 0 and one file, downloaded_content.m4a, remains.","A string is accepted too; an address that is nowhere raises DownloadError.",
 "Options: m4a.","Returns 0.","Bad address: error.","A list is expected.","Returns?")
cs(35,"speak every message of a game","Every message is also printed.","How many files are saved?",
 "speak() prints a text and saves it to the next file name.","game() speaks the question and then each guess.","Four files are saved: the first is the longest at 2.57 seconds.",
 "speak prints and saves.","game speaks guesses.","4 files; 2.57 s first.","One file per message.","Files saved?")
cs(36,"speak a 99-verse song","The verse changes with the count.","How long are 99 verses?",
 "bottles() writes the count; verse() builds one verse from it.","say_to() speaks 3 verses and then 99 verses.","3 verses last 18.69 seconds; 99 verses last 708.3 seconds.",
 "bottles, verse.","3 and 99 verses.","18.69 s; 708.3 s.","Time grows with verses.","99 verses?")
cs(38,"turn many addresses into subtitles","A bad address stops the run.","What does a bad address raise?",
 "transcribe_urls() loads the model once for all addresses.","For each address it downloads, transcribes and writes the formats.","The two items give 26 and 17 segments; a bad address raises DownloadError.",
 "Model loaded once.","Download, transcribe, write.","26 and 17 segments.","Load once.","Bad address?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={"22":[["visual note",3.58,0.4]],"28":[["table",2.08,1.85,6]],"29":[["table",1.16,2.8,6]],"30":[["table",1.16,2.8,6]],"35":[["chart",1.16,1.25],["table",2.5,1.5,6]]})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
