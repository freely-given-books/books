# Letters — Samuel Rutherford

All 365 of Rutherford's letters, in Andrew A. Bonar's order and with his numbers (cards #285, #286),
each letter from its first printing: the 1664 *Joshua Redivivus, or Mr. Rutherfoord's Letters* (Wing
R2381; EEBO-TCP A57970, untouched in `source/`) for Parts I and II (284 letters), with its preface "To
the Christian Reader" (Robert M'Ward) and the Latin poem *Ad Lectorem in Epistolas*; the Third Part of
the 1675 edition (67 of Bonar's numbers, our own transcription); and Bonar's first edition (1863) for
the 14 letters first printed after 1675. In modern spelling. Print: two 6 x 9 paperbacks, Volume I =
Letters I-CLXXXIV, Volume II = CLXXXV-CCCLXV; ebook and web one book (D-127). The cover image is card
#287; `cover.typ` is a placeholder.

## Assembly in Bonar's order (stage 1d, 2026-12-19)

colophon reads one source per book. The 1664 TCP stays the source; `source/A57970.supplied.xml` (its
supplement) adds the two other transcriptions with `<add src>` (colophon PR #153, `sources.add`):
`R1675-part3.xml` and `B1863-later.xml`. Their divisions come after the 1664 text in the TEI (so the
1664 gap indices in `GAP_FIXES` do not move); `LAYOUT` sets every letter in Bonar's order from
`source/bonar-order.tsv` (Bonar's number, where the text is, the note). Bonar XLIX is the 1675 Third
Part's letter 12 with its letter 7 after it as "Postscript to XLIX", as Bonar prints it.

Each head is Bonar's number in Roman figures (as he heads them) and the addressee line as printed
(the 1664 heads keep their printed number, "(21)"). Under each letter, at the end of its last line, a
note of ours gives its place in the old printings ("‡ In the first printing of the letters (1664), Part
II, letter 36."; "‡ Not in the 1664 printing; first printed in 1675, Part III, Epist. 12."; for the
later letters, where Bonar found them). The 1675 Epist. numbers are the print's own, read from its
running heads: they run 1-68 with our count.

The 284 reviewed 1664 letters (gap fills, errata) were carried whole, by letter, into the new files
(`work/rutherford-letters/tools/assemble.py`, `assemble.sh`), and the proof compares every one with the
text before the assembly: the same, apart from the number in the head, the note, and two stray spaces
before a stop (gap fills) taken out. The files hold runs of whole letters of about 12,000 words, cut
once at fixed letters (`FILE_STARTS` in `editorial.py`, so a letter never moves files as the review
adds words): 23 files, titled by the Bonar numbers they hold ("Letters CI–CXX").

**The 1675 Postscript** (frames 689-705, "The POSTSCRIPT By another Author") is left out. It is not the
1675 editor's address on the letters, like the 1664 preface we print, but a tract of its own by an
unnamed writer to the "Christian Reader" against the separatists of the 1670s, set after the letters;
Bonar does not print it either.

## Letters first printed after 1675

`source/B1863-later.xml` (header `B1863-later.header.xml`, written by
`work/rutherford-letters/tools/build_later.py`): Bonar 283, 290, 306, 307, 325, 327, 336, 337, 340,
343, 346, 355, 356, 365. Bonar took them from the Wodrow manuscripts, the Balcarras Papers, the
Christian Instructor of January 1839 (283, 307) and the Town Council of Edinburgh's original (325, in
Rutherford's own spelling); for 306 and 346 he does not say. The earliest print we hold of each is
Bonar's 1863 edition (vol. II). The text is the Gutenberg transcription of Bonar's 1891 edition,
compared word by word with the 1863 OCR (long s folded); the differences that are not OCR noise were
looked at and the 1863 reading taken (`later/readings-1863.tsv`: "&c." for "etc.", 1863's word order
in 306, "ye" and "them" that 1891 adds, Scripture references that are Bonar's footnotes in 1863 and
run in the text in 1891). Datelines are set as 1863 sets them ("St Andrew's"). Left out: Bonar's
introductions, summaries and footnotes. Stage 2 compared the punctuation with the 1863 OCR
(`work/rutherford-letters/stage2/punct-later.tsv`): the differences are the OCR's (it drops spaced
semicolons, which the 1863 page has) but for 1891's "Mr." and "St." (1863 "Mr", "St", as the 1664
letters print them: restored) and CCCLV's dateline, "the 23d October 1659" on the 1863 page (1891 "23rd").

## Part III (1675), stage 1c: the source

`source/R1675-part3.xml` is our transcription of the Third Part of the 1675 "third edition" (archive.org
`bim_..._rutherfoords-letters-_rutherford-samuel-r_1675`, frames 583-688), marked like the 1664 TCP
(`<div type="LETTER">`, `<head>`, `<opener><salute>`, `<p>`, `<closer><dateline>/<signed>`,
`<pb facs="r1675:FRAME"/>`); `source/R1675-part3.header.xml` is its TEI header (the build script
writes the file from it). It is added to the 1664 TCP by the supplement (above).

**Method.** Three OCR engines read the frames (PaddleOCR-VL, PaddleOCR PP-OCRv6, Kraken CATMuS-Print
with word boxes). `work/rutherford-letters/tools/collate3.py` aligns Paddle and Kraken to PaddleOCR-VL
word by word, frame by frame, and settles each word: two engines agreeing (long s and f folded,
since Paddle reads every long s as f; the long s is written s), else the 1664 printing's own vocabulary
(a reading found there beats one that is not; where VL alone gives a common modern spelling against
Paddle and Kraken agreeing on an old one, the old one stands: VL normalizes). Of ~38,400 words,
29,900 agree in all three; 450 disagreements no rule settled were read by eye on line crops
(`part3/crops/`, two readers); 23 the crop missed, 15 of those settled by context and the engines (`part3/readings.tsv`), 12 still open keep VL's word
(`part3/decisions.tsv`, how = open). Two frames where VL failed (645, 677) were read by eye whole.
Lines VL left out (frames 592, 606, 611, 626, 648, 671) were read on the frame (`part3/inserts.tsv`).
The film shot frames 592-593 twice (594-595 repeat them); the repeat is skipped. The running heads and
catchwords are dropped; the lost drop capitals at letter starts restored (MY, GRace, IF).

**What it does not have.** The source XML has no italics (the OCR does not see them) and no paragraphs
inside a letter (one `<p>`, a new one at a postscript). **Stage 6c (2026-12-19)** read all 68 letters
against the 106 frames (four Opus readers) and restored the print's italics in the reading text (679 runs:
names, places, Scripture quoted or cited, emphases, Latin; `work/rutherford-letters/stage2/claude6c_step.py`,
table `work/rutherford-letters/stage6c/ital.tsv`; checked on frames 600 and 670); the same readers' slips
(wrong, dropped and added words, lost capitals after abbreviations) are fixed there too. Paragraphs inside a
letter are still not marked (the Modern pairs paragraph by paragraph with the Classic).
Salutations and closers were split by rule. The words left open at stage 1c are
settled in stage 2 (`work/rutherford-letters/stage2/part3_step.py`: four read with Bonar as the check,
"guest", "new", "passing", "fain"; the rest kept as read).

**Count.** 68 letters, Epist. 1-68 as the print numbers them (stage 1d found letter 44, "For GRISSAL
FULLERTOWN", Bonar 339, run into letter 43: its "For" stood alone at the top of frame 649). They match
67 of Bonar's numbers one to one; Part III letter 7 ("I have not time this day to write") is printed
by Bonar as a postscript to his XLIX (Part III letter 12). `work/rutherford-letters/order/letters.tsv`
maps all 365 Bonar numbers to their source, old place and file.

**Long s and f (stage 1d).** The first collation settled an s/f choice by the 1664 vocabulary alone,
which made every "if" an "is" (Paddle reads long s as f). Now VL's letters stand where its word is a
word of the 1664 text and not rare beside the other form; about 95 "if" restored, with seed/feed, wise/wife
and the like; ten where VL misread were set by context (`part3/readings.tsv`, "s/f by context").

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/preface.typ`, `ad-lectorem.typ` | the Preface and the Latin poem |
| `chapters/typ/letters-01.typ` … `-23.typ` | the 365 letters in Bonar's order, runs of whole letters (about 12,000 words each) |
| `letters-vol-1.typ`, `letters-vol-2.typ` | the two print volumes, 6 x 9in at 10.5pt (written by `source/make_volumes.py`) |
| `letters.typ` | all 365 in one print file, a working proof only (not built; also from `make_volumes.py`) |
| `cover.typ` | placeholder type cover, the ebook's; `cover-vol-1.typ`, `cover-vol-2.typ` call it with the volume |
| `source/A57970.tcp.xml` | EEBO-TCP A57970 (1664), untouched |
| `source/A57970.supplied.xml` | its supplement: adds the two files below |
| `source/R1675-part3.xml` | the 1675 Third Part, our transcription |
| `source/B1863-later.xml` | the 14 later letters, from Bonar 1863 |
| `source/bonar-order.tsv` | Bonar's order: number, source, note under the letter |
| `source/letters.tei.xml` | the enriched TEI (master) |
| `source/editorial.py` | the settings and `LAYOUT` |
| `SOURCES.md` | base text and witnesses |


## Letter numbers

Part I has 214 letters numbered 1–215 and Part II 70 numbered 1–71. **No. 74 of Part I is the
printer's skip, not a lost letter**: letter 73 runs from p. 156 to p. 157 and letter 75 begins on
p. 157, the pages follow one another (frames 208–210 of the film) with no leaf between. **No. 13 of Part II** is likewise a skip in the numbering: letter 12 ends on p. 450 (frame
502) and letter 14 begins at the top of the next frame (503), whose page is printed "453", so
pp. 451–452 were skipped in the pagination too, with no leaf missing. The printed numbers are kept
in the headings. (The 1675 third edition has not yet been consulted for either place; it is a
witness for the stage-1b collation.)

## Errata

The errata leaf is not printed; its 30 corrections are applied in the reading text, three kept
open (`work/rutherford-letters/errata.md`).

## Settings and known edges of the machine pass

* The Latin poem is set one line to a paragraph by the machine pass; one stanza, line by line, is a
  layout matter for the page-fit stage (a `#linebreak()` in chapters/typ is not stored).
* The two salutations printed "MADAM.." (Part II, letters 1 and 5) are set "MADAM." in stage 2.
* `./fgb build` warns of headings left at a page foot and short chapter ends: page-fit is stage 4.

## The reading edition (stage 2, 2026-12-19)

Made by `work/rutherford-letters/stage2/stage2.sh` from the stage 1 chapters/typ (commit 085b382a);
hand edits to chapters/typ belong in one of its steps. `source/spelling_book.py` is the book's
`SPELLING` (964 printed forms: Lex, Rex's table where the word occurs, rule proposals the dictionary
vouches for, words read by hand); `spell_step.py` makes the same change in the review copy, so the
machine pass and chapters/typ agree and the changes are `#auto`. Kept as printed, as in Lex, Rex:
his Scots words (casten, dyvour, compear, frist, niffer, glooms, toom ...), period grammar (keeped,
striken, washen, builded), Latin, names. "thorow" is "through" here (every one of its 44 places).
`edits_step.py`: & to "and" (9,838; "et" in the Latin, `latin_step.py`), then to "than" after a
comparative (428), possessives (Christ's, God's, Lord's, men's, King's ...: 437), compounds (my self
to myself ...: 480), elided forms (fram'd to framed). Then refstyle, four references whose verse is
not the one quoted (`refs_step.py`), "the holy Ghost" to "the Holy Ghost" (11), the old printing's
number after each head in one form "(89)", the Part III and later-letters readings above.
`stage2/residue_check.py` lists what is left of the old letter forms (only "vv." for verses).

## Everyday commands

``` sh
$ ./fgb check samuel-rutherford/letters     # verify
$ ./fgb build samuel-rutherford/letters     # both print PDFs, covers and checked EPUB into dist/
```
