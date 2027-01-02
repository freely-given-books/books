# Justification by Faith Alone, and Other Discourses — Jonathan Edwards

Edwards's five discourses of 1738, with his preface, in the order of the print: *Justification by Faith Alone*, *Pressing
into the Kingdom of God*, *Ruth's Resolution*, *The Justice of God in the Damnation of Sinners* and *The Excellency of
Christ*. Printed as *Discourses on Various Important Subjects, Nearly concerning the great Affair of the Soul's Eternal
Salvation* (Boston: S. Kneeland and T. Green). In modern spelling from Evans-TCP N03467, corrected to the page images of
another copy of the same printing.

| Path | What it is |
| --- | --- |
| `chapters/typ/` | the preface; the first discourse in six files, the other four in two each |
| `justification-by-faith-alone.typ` | print edition: a part page for each discourse |
| `chapters/modern/` | the Modern English edition's text, paragraph for paragraph with `chapters/typ`; its choices in `source/modern-glossary.md` |
| `justification-by-faith-alone-modern.typ`, `cover-modern.typ`, `ebook-front-modern.html` | the Modern English edition: print, cover, ebook front |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` |
| `ebook-front.html`, `ebook-override.css` | ebook front matter and style |
| `source/N03467.tcp.xml`, `N03467.supplied.xml` | the transcription, untouched, and its corrections |
| `source/justification-by-faith-alone.tei.xml` | enriched TEI edition |
| `source/editorial.py`, `nouns.py`, `spelling_book.py`, `gap_fixes.py`, `outline.json` | settings, gap readings, outline levels |
| `source/SOURCES.md`, `errata.md`, `review-report.md` | printings used; the print's own errata; every decision |

The transcription's file goes on with *A Faithful Narrative*, which is a book of its own here.

``` sh
$ ./fgb sync jonathan-edwards/justification-by-faith-alone
$ ./fgb check jonathan-edwards/justification-by-faith-alone
$ ./fgb build jonathan-edwards/justification-by-faith-alone
```
