# Sermons to Ministers — Jonathan Edwards

Edwards's four printed sermons to and about ministers, in the order he preached them: *The Great Concern of a
Watchman for Souls* (1743, with the Charge given by Mr. Hopkins), *The True Excellency of a Minister of the
Gospel* (1744), *The Church's Marriage to Her Sons, and to Her God* (1746) and *Christ the Great Example of
Gospel Ministers* (preached 1749, printed 1750). In modern spelling from Evans-TCP. The volume's title is a
working title.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/watchman.typ`, `charge.typ` | the first sermon and the Charge printed with it |
| `chapters/typ/excellency.typ`, `marriage.typ`, `example.typ` | the other three sermons |
| `sermons-to-ministers.typ` | print edition: a part page for each sermon, with its title-page lines |
| `chapters/modern/` | the Modern English edition's text, paragraph for paragraph with `chapters/typ`; its choices in `source/modern-glossary.md` |
| `sermons-to-ministers-modern.typ`, `cover-modern.typ`, `ebook-front-modern.html` | the Modern English edition: print, cover, ebook front |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` |
| `ebook-front.html` | ebook front matter |
| `source/N0*.xml` | the four Evans-TCP transcriptions, untouched; `N05154.supplied.xml` joins them |
| `source/sermons-to-ministers.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `source/nouns.py`, `source/outline.json` | settings and gap readings, lowercased nouns, outline levels |
| `source/SOURCES.md`, `source/review-report.md`, `source/proofread-report.md` | printings used; decisions; how it was read |

The working files are in `/data/fgbooks/work/ministers-sermons/`.

## Everyday commands

``` sh
$ ./fgb sync jonathan-edwards/sermons-to-ministers
$ ./fgb check jonathan-edwards/sermons-to-ministers
$ ./fgb build jonathan-edwards/sermons-to-ministers
```
