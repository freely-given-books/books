# A Farewell Sermon — Jonathan Edwards

Edwards's last sermon as pastor of Northampton, on 2 Cor 1:14, preached June 22, 1750, and printed in
Boston in 1751 with his preface. In modern spelling from Evans-TCP N05272; a small book at the trim of
*Sinners* (4.25 x 6.875in).

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/preface.typ` | Edwards's preface, with his letter to Mr. Clark |
| `chapters/typ/sermon.typ` | the sermon; its main parts as edition headings |
| `a-farewell-sermon.typ` | print edition (imports the `@local/fgbooks` template) |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ`: a lit candle in its candlestick, drawn in Typst (the sermon's closing prayer) |
| `ebook-front.html` | ebook front matter |
| `source/N05272.tcp.xml` | Evans-TCP [N05272](https://github.com/textcreationpartnership/N05272), untouched |
| `source/N05272.supplied.xml` | two points corrected to the print |
| `source/a-farewell-sermon.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `source/nouns.py`, `source/outline.json` | the book's settings, its lowercased nouns, its outline levels |
| `source/review-report.md`, `source/proofread-report.md` | the decisions carried into the TEI; how it was read |
| `source/SOURCES.md` | the printing and witnesses used |

The working files (scan, OCR, collation, scripts) are in `~/Projects/fgbooks/work/farewell-sermon/`.

## Everyday commands

``` sh
$ ./fgb sync farewell      # after editing chapters/typ: into the TEI, list the changes
$ ./fgb check farewell     # verify
$ ./fgb build farewell     # print PDF and checked EPUB into dist/
```
