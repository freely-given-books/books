# Some Thoughts Concerning the Present Revival of Religion in New England — Jonathan Edwards

Edwards's treatise of 1742 on the revival of 1740 to 1742, in five parts (Boston: S. Kneeland and T. Green). In modern
spelling from Evans-TCP N04004, corrected to the page images of the same printing.

| Path | What it is |
| --- | --- |
| `chapters/typ/` | the preface and one file for each part |
| `some-thoughts-concerning-the-revival.typ` | print edition |
| `chapters/modern/` | the Modern English edition's text, paragraph for paragraph with `chapters/typ`; its choices in `source/modern-glossary.md` |
| `some-thoughts-concerning-the-revival-modern.typ`, `cover-modern.typ`, `ebook-front-modern.html` | the Modern English edition: print, cover, ebook front |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` |
| `ebook-front.html`, `ebook-override.css` | ebook front matter and style |
| `source/N04004.tcp.xml`, `N04004.supplied.xml` | the transcription, untouched, and its corrections |
| `source/some-thoughts-concerning-the-revival.tei.xml` | enriched TEI edition |
| `source/editorial.py`, `nouns.py`, `spelling_book.py`, `gap_fixes.py`, `outline.json` | settings, gap readings, outline levels |
| `source/SOURCES.md`, `errata.md`, `review-report.md` | printings used; the print's own errata; every decision |

``` sh
$ ./fgb sync jonathan-edwards/some-thoughts-concerning-the-revival
$ ./fgb check jonathan-edwards/some-thoughts-concerning-the-revival
$ ./fgb build jonathan-edwards/some-thoughts-concerning-the-revival
```
