# The 1635 transcription

`bruised-reed-1635.tcp.xml` is our transcription of *The Bruised Reed and Smoaking Flax* (London:
printed by M.F. for R. Dawlman, 1635), the last printing of Sibbes's lifetime, made on 2026-12-01
and dedicated to the public domain (CC0). No TCP text of any printing after 1630 exists. The
scripts and every decision are in `work/the-bruised-reed/` (`scripts/`, `t1635/`).

## The copy

Early English Books microfilm, archive.org
`bim_early-english-books-1475-1640_the-bruised-reed-and-smo_sibbes-richard_1635`: 399 frames, one
printed page each, read from the full-size frames (`_jp2.zip`).
- **Title page.** The film has none. The title page is the 1632 fourth edition's, the nearest
  lifetime printing.
- **Repeated frames.** Frames 40-41 repeat 38-39 and 124-125 repeat 122-123; the first shot of
  each is used.
- **Not transcribed.** The alphabetical table and the list of Scripture places at the end
  (frames 389-398).
- **The contents.** The printed contents (frames 43-50) were read by hand. They keep an earlier
  printing's page numbers, as printed. Their braces are set as nested lists.

## How it was made

1. **The starting text.** EEBO-TCP A12171, the 1630 first edition, had its line-end hyphens
   joined and its 1630 page breaks and margin notes taken out. Its 190 illegible and foreign
   gaps were left to be read from the 1635 page (`scripts/prep.py`).
2. **OCR.** Kraken (CATMuS-Print fondue large) and Tesseract read every 1635 page. Their lines
   were sorted into running head, text, margin and catchword from their positions on the page
   (`scripts/ocrpages.py`).
3. **Word by word.** The 1630 words were aligned with Kraken's reading of 1635, and Tesseract's
   reading with Kraken's (`scripts/align.py`, `decide.py`).
   - Where Kraken read the 1630 word, it stands.
   - Where Kraken and Tesseract agree on another form (2,454 words), that form was taken as
     1635's. These are mostly 1635's own spelling and case: *be* for *bee*, *Christ* for
     *CHRIST*, *spark* for *sparke*, *&* for *and*.
   - **Read by eye on the page image.** 1,267 words, from contact sheets of the word on its
     line (`t1635/words/`, decisions in `t1635/word-decisions.txt`):
     - every word where the three readings differ (993);
     - every agreed form in the italic front matter;
     - every agreed form that is not a known word (283);
     - a random sample of 120 agreed forms, as a measure.
     The italic pages fooled both engines most (*bim* for *him*, *be* for *he*). In the random
     sample, 1 of 120 agreed forms was wrong. In the unknown-word list, 37 of 283 were wrong, all
     corrected.
   - **A local vision model was tried and dropped** (gemma4:31b, choosing among the readings).
     It chose the 1630 spelling where the page shows 1635's (*breake*, *Iudgement*, *neede*) and
     could not be trusted.
4. **Places the alignment could not pair word for word.** 385 of them, mostly OCR noise, were
   read on page crops (`t1635/regions/`, decisions in `t1635/region-decisions.txt`). They include:
   - 1635's added and dropped words: *against*, *doe not*, *hee dyed*, *But*, *this*, *away*;
     *well*, *of their owne damnation*, *since he is so gracious…*;
   - references moved from the text into the margin;
   - and the third part's printed head, "The third part."
5. **The additions.** Seventeen passages 1635 has and 1630 lacks, 3,459 words in all, were
   transcribed whole from the page images (`t1635/additions/aNN.txt`), italics and margin notes
   included. They include:
   - the long passage on Satan's temptations of Christ (ch 7);
   - the opening of the first Conclusion (ch 13);
   - "Weaknesses so considered…" (ch 9);
   - "Neither hereupon must they set light by the gifts of God in others…" (ch 5);
   - and the closing prayer, "Lord Jesus, thou hast promised not to quench the smoaking Flax…"
     (ch 19).
6. **The margin notes.** The 1630 notes were replaced by the 1635 page's (519 notes against
   1630's 378). Every margin of every page was transcribed from the page images, placed at the
   line it stands beside (`t1635/margins/fNNN.json`). This includes the Greek on p. 210
   (μετανοια, φρονεῖν), which the TCP left as a placeholder.
7. **Punctuation.** Where Kraken and Tesseract agree on punctuation against 1630, theirs is taken,
   except a stop before a small letter, which is a speck (`apply.py`, `polish.py`).
8. **By hand.** Finally, 51 places the passes set wrong, each read on the page
   (`t1635/fixups.txt`):
   - word division the TCP keyed wrong (*hearken*, *of his*, *soberly*);
   - Kraken's *vv* for *w*;
   - lines over vowels the OCRs missed (*upō*);
   - stops left doubled where a reference was taken out.
   Also 16 words the TCP keyed with *s* where the print has *f* (*sinfull*, *feares*, *finde*,
   *faith*, *fight*, *for*, *folly*, *fits*, *fetters*), in `t1635/token-fixes.txt`.
9. **The letters the 1635 copy did not print** (six, in margin notes) are given from the 1630
   note at the same place or from the sense, as `<supplied>`.

`scripts/rebuild.sh` remakes the transcription from these files.

## Measure and the full close read

In all, 34,450 of the 1630 text's 37,148 words stand as 1635 prints them. 2,407 are 1635's
spelling or another word, 291 of 1630's are gone, and 3,642 are 1635's own.

**The sample.** Six random pages (frames 87, 162, 217, 246, 288, 299; about 650 words) were read
whole against the page image after step 8 (`work/the-bruised-reed/measure/`). They still held 6
slips, mostly punctuation.

**The full close read.** Because the sample still found slips, the whole transcription was read
page by page against the 1635 page images by two readers (frames 1-199 and 200-388; contents
excepted). Their brief and findings are in `transcription/fullread/`.
- **Clean pages.** 88 of 376.
- **Findings: 554 differences**, applied by `transcription/fullread_apply.py`. Rejected or set by
  hand are listed in `fullread/rejected.txt` and `fixups.txt`. One "correction" was checked and
  rejected: the page has *braised*.
  - 299 punctuation: chiefly a semicolon where we had a comma, and list numbers with their stops
    (1. 2. 3.);
  - 197 italic: whole Scripture phrases unmarked, or italics on the wrong words;
  - 32 words;
  - 15 word divisions;
  - 10 margin notes;
  - 1 capital.
- **Word errors.** The words found wrong were few and of the expected kinds:
  - letters the OCRs share (*locketh* for *looketh*, *Gop* for *GOD*, *meak* for *weak*);
  - a line over a vowel lost or added (*whē*, *givē*, *commād*);
  - "Those therefore [that are enemies of] knowledge", a line the passes dropped;
  - and one margin note missing (p. 158, *A necessitatibus meis, libera me Domine*).

Italics are now the 1635 page's throughout.

## As printed

The orig layer is the 1635 page: its spelling, capitals, misprints (*uot* for *not*,
*speading*, *enccuragements*, *braised*, *smoakine*) and its references as printed.

