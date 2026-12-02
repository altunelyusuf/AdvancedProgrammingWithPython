# Task Build of story Deck10: chapter 10 deck 4.7.0 and manifest 1.8.0

Changes against deck 4.6.2 (41 slides both; compared shape by shape: position, size, text, fonts, notes; nothing else differs):
- Slide 25: the result tile "b'caf\xc3\xa9'" is set in Consolas (the tile font of the chapter 11 deck) so that it is no longer counted as a second code frame; the Slide source code item of the page then matches (as in chapter 11, "result tiles not code frames").
- Slide 28: the balloon and the notes no longer say that a shelf "works like a dictionary"; they say it takes keys and values as a dictionary does (owner ruling of 2026-11-24: no analogy).
- Manifest 1.8.0 (a copy of 1.7.0 with its version and its deck field naming deck 4.7.0); the code examples are unchanged.
- The First, Next, Then clause is not applied (CR22_NoFirstBalloon).
Reading with tool 1.1.0 (reading_ch10_after_build_2026-12-02.log): chapter 10 deck items 0 (was 19); the 4 page features remain for story Pages; M1 passes; deck-layout stays NOT RUN for the fonts Trebuchet MS and Consolas.
