# Charity and Its Fruits — Jonathan Edwards

Sixteen lectures on 1 Corinthians 13, preached at Northampton in 1738 and first printed from the manuscripts in 1852
(New York: Robert Carter & Brothers), with the introduction of their editor, Tryon Edwards. Our own transcription of that
printing, in modern spelling.

| Path | What it is |
| --- | --- |
| `chapters/typ/` | the 1852 introduction and one file for each lecture |
| `charity-and-its-fruits.typ` | print edition |
| `chapters/modern/` | the Modern English edition's text, paragraph for paragraph with `chapters/typ`; its choices in `source/modern-glossary.md` |
| `charity-and-its-fruits-modern.typ`, `cover-modern.typ`, `ebook-front-modern.html` | the Modern English edition: print, cover, ebook front |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` |
| `ebook-front.html`, `ebook-override.css` | ebook front matter and style |
| `source/CF1852.tcp.xml`, `source/transcription/` | the transcription, as printed, and how it was made |
| `source/charity-and-its-fruits.tei.xml` | enriched TEI edition |
| `source/editorial.py`, `outline.json` | settings, outline levels |
| `source/SOURCES.md`, `review-report.md` | printings used; every decision |

``` sh
$ ./fgb sync jonathan-edwards/charity-and-its-fruits
$ ./fgb check jonathan-edwards/charity-and-its-fruits
$ ./fgb build jonathan-edwards/charity-and-its-fruits
```
