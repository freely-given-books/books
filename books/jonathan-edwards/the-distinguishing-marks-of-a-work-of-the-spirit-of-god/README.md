# The Distinguishing Marks of a Work of the Spirit of God — Jonathan Edwards

Edwards's discourse on 1 John 4:1, delivered at New Haven on 10 September 1741, the day after
commencement, and published in Boston the same year "with great enlargements", with the Rev.
William Cooper's preface "To the Reader". In modern spelling from Evans-TCP N03831.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/preface.typ` | Cooper's preface |
| `chapters/typ/sermon.typ` | Edwards's discourse |
| `the-distinguishing-marks-of-a-work-of-the-spirit-of-god.typ` | print edition (imports the `@local/fgbooks` template) |
| `cover.typ` | the Lulu cover wrap on `scripts/plate_cover.typ` (placeholder picture) |
| `ebook-front.html` | ebook front matter |
| `source/N03831.tcp.xml` | Evans-TCP [N03831](https://github.com/textcreationpartnership/N03831), untouched |
| `source/the-distinguishing-marks-of-a-work-of-the-spirit-of-god.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `source/nouns.py`, `source/outline.json` | the book's settings (gap fills among them), lowercased nouns, outline levels |
| `source/review-report.md` | the editor decisions carried from `chapters/typ` into the TEI |
| `source/SOURCES.md` | the printing and witnesses used |

The working files (page images, collation, proofread) are in `~/Projects/fgbooks/work/distinguishing-marks/`.

## Everyday commands

``` sh
$ ./fgb sync distinguishing     # after editing chapters/typ: into the TEI, list the changes
$ ./fgb check distinguishing    # verify
$ ./fgb build distinguishing    # print PDF and checked EPUB into dist/
```
