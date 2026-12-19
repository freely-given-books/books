# Letters — Samuel Rutherford

*Joshua Redivivus, or Mr. Rutherfoord's Letters* (1664; Wing R2381), the first edition, Parts I
and II: the preface "To the Christian Reader" (Robert M'Ward), the Latin poem *Ad Lectorem in
Epistolas*, 214 letters of Part I and 70 of Part II. In modern spelling from EEBO-TCP A57970,
untouched in `source/`. Stage 1a (machine pass, 2026-12-18): the layout, the machine-pass TEI and
`chapters/typ`, the 1664 errata applied; the gaps are not yet read. A Part III (the 68 extra
letters of the 1675 third edition) waits for the editor's card #285; the layout has room for a
`part-3/` run after Part II, cut the same way. The title, the format (one 6 x 9 volume or two) and
the cover are open cards; `letters.typ` and `cover.typ` are placeholders.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/preface.typ`, `ad-lectorem.typ` | the Preface and the Latin poem |
| `chapters/typ/part-1/letters-01.typ` … `-14.typ` | Part I, 14 files of whole letters (about 12,000 words each) |
| `chapters/typ/part-2/letters-01.typ` … `-05.typ` | Part II, 5 files |
| `letters.typ` | print edition, 6 x 9in at 10.5pt; the PART headings and running heads |
| `cover.typ` | placeholder type cover |
| `source/A57970.tcp.xml` | EEBO-TCP A57970, untouched |
| `source/letters.tei.xml` | the enriched TEI (master) |
| `source/editorial.py` | the settings and `LAYOUT` |
| `SOURCES.md` | base text and witnesses |

## The file split

A letter is a `LETTER` division with its printed head ("To Mr. DAVID DICKSON. (21)"), a salutation
and a closer (place and date, signature); the head is a level-3 heading (`DIV_LEVELS`). Letters run
from 70 to 3,300 words (most 300 to 1,000), so one file per letter would put a page-long letter on
a chapter page of its own, 284 times. Each Part is therefore cut at letter boundaries into the
nearest whole number of equal runs of about 12,000 words (`FILE_WORDS` in `editorial.py`):
Part I in 14 files, Part II in 5, each titled by the printed numbers it holds ("Letters 10–26") and
running-headed "Part I: Letters 10–26". Letters are never split between files. The PART ONE and
PART TWO headings are in `letters.typ` (and `part` in the layout for the ebook contents).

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

* The Latin poem is set one line to a paragraph by the machine pass; it should be one stanza, line
  by line (stage 2).
* Two salutations are printed "MADAM.." (Part II, letters 1 and 5, as the TCP keys them): check on the frame.
* `./fgb check` [6] (rules) shows 11 "holy Ghost/Spirit" capitals for the modernization stage.
* `./fgb build` warns of 14 headings left at a page foot: page-fit is a later stage.

## Everyday commands

``` sh
$ ./fgb check samuel-rutherford/letters     # verify
$ ./fgb build samuel-rutherford/letters     # print PDF, cover and checked EPUB into dist/
```
