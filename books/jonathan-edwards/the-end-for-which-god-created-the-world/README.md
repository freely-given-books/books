# The End for Which God Created the World — Jonathan Edwards

The first of Edwards's *Two Dissertations* (Boston, 1765), published alone, with the 1765 editor's preface. In modern
spelling from Evans-TCP N07809, corrected to the page images of the same printing.

| Path | What it is |
| --- | --- |
| `chapters/typ/` | the preface, the introduction, and one file for each section of the two chapters |
| `the-end-for-which-god-created-the-world.typ` | print edition |
| `chapters/modern/` | the Modern English edition's text, paragraph for paragraph with `chapters/typ`; its choices in `source/modern-glossary.md` |
| `the-end-for-which-god-created-the-world-modern.typ`, `cover-modern.typ`, `ebook-front-modern.html` | the Modern English edition: print, cover, ebook front |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` |
| `ebook-front.html` | ebook front matter |
| `source/N07809.tcp.xml`, `N07809.supplied.xml` | the transcription, untouched, and its corrections |
| `source/the-end-for-which-god-created-the-world.tei.xml` | enriched TEI edition |
| `source/editorial.py`, `gap_fixes.py`, `outline.json` | settings, gap readings, outline levels |
| `source/SOURCES.md`, `review-report.md`, `proofread-report.md` | printings used; decisions; how it was checked |

``` sh
$ ./fgb sync jonathan-edwards/the-end-for-which-god-created-the-world
$ ./fgb check jonathan-edwards/the-end-for-which-god-created-the-world
$ ./fgb build jonathan-edwards/the-end-for-which-god-created-the-world
```
