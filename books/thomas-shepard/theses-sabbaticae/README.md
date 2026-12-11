# Theses Sabbaticae — Thomas Shepard

*Theses Sabbaticae. Or, The Doctrine of the Sabbath* (London: T. R. and E. M. for John Rothwell,
1650; Wing S3145; first printed 1649), by Thomas Shepard (1605-1649), pastor at Cambridge in New
England: 373 numbered theses in four parts (the Sabbath's morality, change, beginning and
sanctification), with the author's preface. In modern spelling from EEBO-TCP A59693, checked
against the page images of the copy the TCP was keyed from; a suspected slip of the 1650 follows
the 1649 first printing, a separate setting.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/preface.typ` | The Preface of the Author to the Reader |
| `chapters/typ/part-1-morality.typ` … `part-4-sanctification.typ` | the four parts, each its theses as printed (Part I 207, II 44, III 102, IV 20) |
| `theses-sabbaticae.typ` | print edition, 6 × 9in at 10.5pt (imports the `@local/fgbooks` template) |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` (a placeholder until the cover art is chosen) |
| `ebook-front.html` | ebook front matter |
| `source/A59693.tcp.xml` | EEBO-TCP [A59693](https://github.com/textcreationpartnership/A59693), untouched |
| `source/A59693.supplied.xml` | the TCP's keying slips, corrected to the printed page |
| `source/gaps.py` | the 497 illegible places, read on the page images (written by the work folder's `tools/merge_gaps.py`) |
| `source/theses-sabbaticae.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `spelling_book.py`, `nouns.py`, `outline.json` | the book's settings, its own spellings, lowercased nouns, outline levels |
| `source/review-report.md` | the editor decisions carried from `chapters/typ` into the TEI |
| `SOURCES.md` | the printings, the scans and the witnesses |

The working scripts (OCR, gaps, collation, casing, spelling, hand edits) are in
`~/Projects/fgbooks/work/theses-sabbaticae/`; `stage2/rebuild.sh` remakes `chapters/typ` from the
sources in order.

## Everyday commands

``` sh
$ ./fgb check theses-sabbaticae     # verify
$ ./fgb build theses-sabbaticae     # print PDF, cover and checked EPUB into dist/
```
