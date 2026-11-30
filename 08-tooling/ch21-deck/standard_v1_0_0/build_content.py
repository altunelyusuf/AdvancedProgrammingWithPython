import json,sys
S={}
def cs(n,goal,watch,predict,first,nxt,then,cf,cn,ct,ws,ps):
    S[str(n)]=dict(goal=goal,watch=watch,predict=predict,first=first,next=nxt,then=then,compact=dict(first=cf,next=cn,then=ct),watch_s=ws,predict_s=ps)
cs(8,"turn colour names into RGBA values","Every colour is four numbers.","What is CornflowerBlue?",
 "ImageColor.getcolor() turns a name or a hex code into red, green, blue and alpha.","Five spellings give five tuples; alpha is 255, fully opaque.","A mode 1 image of 176 by 176 holds 30976 pixels.",
 "Names and hex codes.","Four numbers each.","176 x 176 = 30976.","Alpha 255: opaque.","CornflowerBlue?")
cs(10,"read a box tuple","A box is left, top, right, bottom.","What is the crop size?",
 "A new white image of 28 by 27 pixels; size, width and height read it.","The box 3, 1, 9, 6 is 6 wide and 5 high: right minus left.","crop() returns a new picture; the original keeps its size.",
 "28 by 27 image.","right - left.","crop gives a copy.","Right edge excluded.","Crop size?")
cs(11,"crop a face","The crop is a copy.","How big is the face?",
 "A tan picture with a black ellipse stands in for the cat photo.","crop() takes the box 60, 30, 141, 111, which is 81 by 81.","The centre pixel of each picture is black.",
 "Ellipse for a face.","Box gives 81 x 81.","Centre is black.","A copy, not a view.","Face size?")
cs(12,"tile a picture with paste()","paste() changes the picture in place.","How many pastes?",
 "A 40 by 40 orange face is pasted over a 200 by 120 sheet.","Two loops step by the face size: 5 columns, 3 rows.","15 pastes; the last pixel is orange; paste() returns None.",
 "40 by 40 face.","Two loops, step 40.","15 pastes; None.","In place.","How many?")
cs(16,"paste with a mask","A mask uses the alpha channel.","What does the masked pixel read?",
 "A red base and a half-transparent blue square.","Pasted plain, the pixel is the square's own value.","Pasted with the square as mask, the colours blend.",
 "Red base, blue square.","Plain: own value.","Masked: blended.","Mask is alpha.","Masked pixel?")
cs(17,"resize, rotate and flip","rotate() cuts the corners.","What does expand=True do?",
 "resize() gives the size asked; rotate(90) keeps the size, expand=True swaps it.","rotate(6) keeps 120 by 80; with expand it grows to 128 by 94.","putpixel() changes one pixel; after rotate(6) the corner is black.",
 "resize sets the size.","expand grows it.","Corner turns black.","Flip keeps the size.","expand=True?")
cs(20,"compare PNG and JPEG","JPEG cannot hold alpha.","Which file is smaller?",
 "A white picture with a green ellipse is saved in memory as PNG and as JPEG.","The two byte counts are compared: PNG 1219, JPEG 3648.","Saving RGBA as JPEG fails with OSError.",
 "Save to memory.","PNG 1219; JPEG 3648.","RGBA to JPEG fails.","No alpha in JPEG.","Smaller file?")
cs(25,"stamp a logo on every picture","Small pictures are skipped.","Which picture is skipped?",
 "A red logo of 40 by 30 stands in; three generated pictures are in the folder.","stamp() skips a picture less than four logos wide and shrinks big ones to 300.","80.png gives None; 300.png and 500.png both come out 300 by 150.",
 "Logo and pictures.","Skip small; shrink big.","80.png is None.","min(1, ...) never enlarges.","Skipped?")
cs(26,"draw shapes","Pixels can be counted by colour.","How many blue pixels?",
 "A white picture and a Draw object; the shapes are a point, a line, a rectangle, an ellipse and a polygon.","getcolors() counts pixels per colour.","The blue rectangle holds 1271 pixels.",
 "Draw on a picture.","Five shapes.","1271 blue pixels.","Edges count too.","Blue pixels?")
cs(27,"measure drawn text","textbbox gives the box before drawing.","How wide is the text?",
 "load_default(size=24) gives a font that needs no file.","textbbox() returns the box of the text without drawing it.","The box is 83 wide and 22 high.",
 "Default font.","textbbox first.","83 x 22.","No font file needed.","Text width?")
cs(31,"hold a picture on a clipboard","copy() stores a copy.","What size is the pasted picture?",
 "A small class holds one picture, as a stand-in for the system clipboard.","copy() stores a copy; paste() returns it.","The picture kept its size 30 by 20 and its orange colour.",
 "A Clipboard class.","copy, paste.","30 x 20, orange.","A stand-in.","Size?")
cs(32,"plot a line and a scatter","Agg draws without a window.","How many lines were drawn?",
 "The Agg backend draws without a window; plot() makes a line, scatter() makes dots.","Title, labels and a legend are added; the figure is saved to memory.","One line, one PathCollection, the title Growth and a file over 1000 bytes.",
 "Agg backend.","Line, dots, labels.","Saved to memory.","No window needed.","Lines drawn?")
cs(33,"draw a bar graph and a pie","A pie wedge is an angle.","How wide is wedge A?",
 "bar() draws one bar per name; its heights are read back.","pie() draws one wedge per name.","The first wedge covers 180 degrees: half of the votes.",
 "bar heights.","pie wedges.","A: 180 degrees.","Votes 5, 3, 2.","Wedge A?")
cs(36,"build the tile maker","The sheet is as large as all tiles.","What size is the sheet?",
 "make_tile() makes a sheet across by down times the face size.","Two loops paste the face at each position.","A 4 by 3 sheet of 50 by 40 faces is 200 by 120; both sample pixels are black.",
 "make_tile function.","Two loops paste.","200 x 120.","Step by face size.","Sheet size?")
cs(37,"centre names on seating cards","Centre means half of the free space.","Is the card changed?",
 "Three cards of 288 by 360 are made, one per guest.","The text width gives x, so the name is centred.","The corner stays white and the pixel under the text is not white.",
 "Three cards.","x from text width.","Corner white; text not.","Centre the text.","Card changed?")
ROW=[int(x) for x in sys.argv[1:]]
out=dict(slides=S,notes={},titles={},examples={},stat={},tables={},cells={},boxes={},boxlabel="IN SHORT",takeaways={},replace={},story={},fresh=True,fit_code=True,merge_code=True,tile_font="Consolas",code_font={},row=ROW,connectors={},resize={"20":[["chart",1.16,1.55],["table",2.8,0.95]],"32":[["chart",1.16,1.5],["table",2.7,0.95]],"37":[["table",2.66,1.3]]})
json.dump(out,open("content_v1_0_0.json","w"),ensure_ascii=False,indent=1)
print("code",len(S))
