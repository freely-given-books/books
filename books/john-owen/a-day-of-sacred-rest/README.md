# A Day of Sacred Rest — John Owen

*Exercitations Concerning the Name, Original, Nature, Use, and Continuance of a Day of Sacred Rest*
(London: R. W. for Nath. Ponder, 1671; Wing O751), by John Owen (1616-1683): To the Reader and six
exercitations on the Sabbath, written for his commentary on Hebrews and published first on their
own. In modern spelling from EEBO-TCP A53694, checked against the page images of the copy the TCP
was keyed from; every Greek and Hebrew passage the TCP lacked read from the page, with the second
edition of 1671 (a resetting) and Goold's *Works* vol. 19 as checks.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/to-the-reader.typ` | To the Reader |
| `chapters/typ/exercitation-1.typ` … `exercitation-6.typ` | the six exercitations, each with its printed argument set off under the title |
| `a-day-of-sacred-rest.typ` | print edition, 5.5 × 8.5in at 10.5pt (imports the `@local/fgbooks` template) |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` (a placeholder until the cover art is chosen) |
| `ebook-front.html` | ebook front matter |
| `source/A53694.tcp.xml` | EEBO-TCP [A53694](https://github.com/textcreationpartnership/A53694), untouched |
| `source/A53694.supplied.xml` | the TCP's keying slips, corrected to the printed page |
| `source/gaps.py` | the 234 gaps (218 Greek or Hebrew), read on the page images (written by the work folder's `tools/merge_gaps.py`) |
| `source/a-day-of-sacred-rest.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `spelling_book.py`, `nouns.py`, `outline.json` | the book's settings, its own spellings, lowercased nouns, outline levels |
| `source/review-report.md` | the editor decisions carried from `chapters/typ` into the TEI |
| `SOURCES.md` | the printings, the scans and the witnesses |

The working scripts (OCR, gaps, collation, spelling, hand edits) are in
`~/Projects/fgbooks/work/day-of-sacred-rest/`; `stage2/rebuild.sh` remakes `chapters/typ` from the
sources in order.
