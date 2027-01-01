# Lex, Rex — Samuel Rutherford

*Lex, Rex: The Law and the Prince* (London: John Field, 1644; Wing R2386), by Samuel Rutherford
(c. 1600-1661): the preface and forty-four Questions on the power of kings and the rights of the
people. In modern spelling from EEBO-TCP A57975, checked against page images of the Oxford copy of
the 1644 printing (the Bodleian's complete scan, with its fuller list of errata) and the 1843
Edinburgh reprint. Pp. 154-155 and 376-377 are missing from every scan found; they rest on the
TCP and the 1843 reprint.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/preface.typ` | The Preface |
| `chapters/typ/question-01.typ` … `question-44.typ` | the forty-four Questions, each with its printed head |
| `lex-rex.typ` | print edition, 6 × 9in at 10.5pt (imports the `@local/fgbooks` template) |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` (a placeholder until the cover art is chosen) |
| `ebook-front.html` | ebook front matter |
| `source/A57975.tcp.xml` | EEBO-TCP [A57975](https://github.com/textcreationpartnership/A57975), untouched |
| `source/A57975.supplied.xml` | the TCP's keying slips, corrected to the printed page |
| `source/gaps.py` | the illegible places, read on the page images (written by the work folder's `tools/merge_gaps.py`) |
| `source/lex-rex.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `outline.json` | the book's settings and outline levels |
| `source/review-report.md` | the editor decisions carried from `chapters/typ` into the TEI |

The table of contents and the errata list of the print are not reproduced; the errata are applied
in the reading text (`~/Projects/fgbooks/work/lex-rex/errata-applied.md`). The working scripts (OCR,
gaps, collation, errata, punctuation marks, outline) are in `~/Projects/fgbooks/work/lex-rex/`.

## Everyday commands

``` sh
$ ./fgb check lex-rex     # verify
$ ./fgb build lex-rex     # print PDF, cover and checked EPUB into dist/
```
