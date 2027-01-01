# The Young Man's Guide — Thomas Gouge

*The Young Man's Guide through the Wilderness of This World to the Heavenly Canaan, Shewing Him
How to Carry Himself Christian-like in the Whole Course of His Life* (London, 1676), on
Ecclesiastes 12:1, in modern spelling from EEBO-TCP A41668. Thomas Gouge (1605-1681) was William
Gouge's son; *The Surest and Safest Way of Thriving* is his too.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/epistle.typ` | the Epistle Dedicatory to the youth of England |
| `chapters/typ/chapter-01…30.typ` | the thirty chapters, each "Chapter N" with Gouge's printed head under it |
| `the-young-mans-guide.typ` | print edition, 5.5 × 8.5in (imports the `@local/fgbooks` template) |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` (placeholder until the cover is chosen) |
| `ebook-front.html` | ebook front matter |
| `source/A41668.tcp.xml` | EEBO-TCP [A41668](https://github.com/textcreationpartnership/A41668), untouched |
| `source/the-young-mans-guide.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `nouns.py`, `gap_fixes.py` | the book's settings, lowercased nouns, the TCP's gaps read from the 1676 page images |
| `source/SOURCES.md` | the printings used |

The working scripts (gaps, spelling, hand edits) are in `~/Projects/fgbooks/work/young-mans-guide/`,
run in order by its `rebuild.sh`.

## Everyday commands

``` sh
$ ./fgb check young-mans     # verify
$ ./fgb build young-mans     # print PDF and checked EPUB into dist/
```
