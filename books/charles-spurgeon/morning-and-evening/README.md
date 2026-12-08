# Morning and Evening — Charles Spurgeon

*Morning by Morning: or, Daily Readings for the Family or the Closet* (1866) and *Evening by
Evening: or, Readings at Eventide for the Family or the Closet* (1868): one TEI, three books.
The ebook and the web pages are **Morning and Evening**, day by day (each day's morning reading,
then its evening); the print edition is two volumes, **Morning by Morning** and **Evening by
Evening**, one reading to a page.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/front/preface-morning.typ`, `preface-evening.typ` | the two prefaces (extracted from the TEI) |
| `chapters/typ/readings/MMDD-morning.typ`, `MMDD-evening.typ` | one file per reading, 732 (extracted from the TEI) |
| `morning-and-evening-vol-1.typ` | print volume 1, Morning by Morning (written by `source/make_volumes.py`) |
| `morning-and-evening-vol-2.typ` | print volume 2, Evening by Evening (the same) |
| `reading.typ` | the print design both volumes share, and the `#chapter`/`#text-line`/`#text-ref` macros every chapter file imports (approved 2026-12-06, from `work/morning-and-evening/layout-test/`) |
| `cover-vol-1.typ`, `cover-vol-2.typ` | the two paperbacks' covers: a PLACEHOLDER (panel design, All of Grace's blues) until the editor picks this book's colour and image |
| `cover.typ` | the combined ebook's cover (placeholder, the same design); not printed |
| `ebook-front.html` | ebook front matter (licence, note) |
| `ebook-override.css` | ebook styling on top of `../../resources/css/ebook.css` |
| `art/device-ebook.png` | the press's device, for the ebook's publisher's page |
| `source/morning-and-evening.thml.xml` | the two transcriptions in one ThML book, day by day (`source/transcription/combine.py`): the provenance the pipeline reads |
| `source/transcription/morning-1866.thml.xml` | our transcription (CC0) of Morning by Morning, New York: Sheldon and Company, 1866, with London 1866's wording where it differs |
| `source/transcription/evening-1868.thml.xml` | our transcription (CC0) of Evening by Evening, New York: Robert Carter and Brothers, 1868, with London 1868's wording where it differs |
| `source/transcription/` | the scripts after the transcription: `combine.py`, `capruns.py` (capital runs to small capitals), `modernize.py` (the reg layer's machine pass), `machine_reg.py` (the whole pass in order), `spellsurvey.py` |
| `source/smallcaps.json` | the capital runs set in small capitals (written by `capruns.py`) |
| `source/morneve.ccel.witness.xml` | CCEL's ThML, untouched ([ccel.org/ccel/s/spurgeon/morneve.xml](https://www.ccel.org/ccel/s/spurgeon/morneve.xml)): Spurgeon's revised text, a witness only |
| `source/morning-and-evening.tei.xml` | enriched TEI edition: the first printings' text plus every editorial decision inline |
| `source/editorial.py` | the book's settings and LAYOUT (prefaces, then a file per reading) |
| `source/review-report.md` | the decisions carried from `chapters/typ` into the TEI |

The text is Spurgeon's first text, before his later revision (which CCEL and most modern
editions follow): transcribed from the page images of the New York printings, with the London
first printings' wording where they differ (Morning November 5 and Evening November 22 whole).
How it was made: `work/morning-and-evening/transcription/REPORT.md` and
`transcription-evening/REPORT.md`.

The reading text so far has the machine pass only (`source/transcription/machine_reg.py`):
American spelling (Saviour → Savior, to-day → today, fulness → fullness), the printers'
misprints (confort, agains tthe, dauyhters, nnto ...), compounds the transcription joined at a
line-end hyphen, Scripture references in the edition's style (Joshua v. 12 → Josh 5:12) and the
five whose verse is not the one quoted, and Spurgeon's capital runs in small capitals. Divine
pronouns are as printed.

## Everyday commands

From anywhere in the repository (`./fgb --help` for the rest):

``` sh
$ ./fgb sync morning      # after editing chapters/typ: into the TEI, list the changes
$ ./fgb find morning WORD # every place a word is, as printed and as decided
$ ./fgb page morning      # the side-by-side page (print | edition)
$ ./fgb check morning     # verify
$ ./fgb build morning     # both volumes' PDFs and the combined, checked EPUB into dist/
```

The PDFs and the EPUB are not kept in git: `./fgb build morning` makes them in
`dist/charles-spurgeon/morning-and-evening/`.
