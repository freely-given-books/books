# The Sabbath’s Sanctification — William Gouge

*The Sabbaths Sanctification* (London: G. M. for Joshua Kirton and Thomas Warren, 1641; Wing
G1395), by "W. G.", William Gouge (1575-1653): a catechism of numbered questions and answers on
keeping the Lord's day, in modern spelling from EEBO-TCP A41671, checked against the page images of
the copy the TCP was keyed from.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/to-the-reader.typ` | To the Reader |
| `chapters/typ/part-1-…part-5-*.typ` | the catechism in the five parts its title page names (the grounds of the morality of the Sabbath, directions for sanctifying it, proofs that the Lord's day is the Christian's Sabbath, aberrations, motives); the print heads none of them, so the titles are the edition's, in the title page's words |
| `the-sabbaths-sanctification.typ` | print edition, 4.25 × 6.875in (the small trim of Sinners and God Glorified) (imports the `@local/fgbooks` template) |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` (a placeholder until the cover art is chosen) |
| `ebook-front.html`, `ebook-override.css` | ebook front matter and styles |
| `source/A41671.tcp.xml` | EEBO-TCP [A41671](https://github.com/textcreationpartnership/A41671), untouched |
| `source/A41671.supplied.xml` | the TCP's keying slips, corrected to the printed page |
| `source/the-sabbaths-sanctification.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `spelling_book.py`, `nouns.py`, `outline.json` | the book's settings, its own spellings, lowercased nouns, outline levels |
| `source/review-report.md` | the editor decisions carried from `chapters/typ` into the TEI |
| `SOURCES.md` | the printing, the scans and the witnesses looked for |

The working scripts (OCR, collation, casing, spelling, hand edits) are in
`~/Projects/fgbooks/work/sabbaths-sanctification/`; `stage2/rebuild.sh` remakes `chapters/typ` from
the sources in order.

## Everyday commands

``` sh
$ ./fgb check sabbaths     # verify
$ ./fgb build sabbaths     # print PDF, cover and checked EPUB into dist/
```
