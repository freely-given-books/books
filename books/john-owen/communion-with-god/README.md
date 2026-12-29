# Communion with God — John Owen

*Of Communion with God the Father, Son, and Holy Ghost, Each Person Distinctly, in Love, Grace, and
Consolation* (Oxford: A. Lichfield for Tho. Robinson, 1657; Wing O778), by John Owen (1616-1683). In
modern spelling from EEBO-TCP A53713, checked against the page images of the 1657 printing; every Greek
and Hebrew passage the TCP lacked read from the page, with Goold's *Works* vol. 2 as a check.

## Layout

| Path | What it is |
| --- | --- |
| `chapters/typ/to-the-reader.typ` | To the Reader |
| `chapters/typ/part-1/` … `part-3/` | Communion with the Father (4 chapters), the Son (10, the two digressions of chapter 3 in files of their own), the Holy Ghost (8) |
| `communion-with-god.typ` | print edition, 5.5 × 8.5in (imports the `@local/fgbooks` template) |
| `cover.typ`, `art/` | the Lulu cover wrap: the apple tree among the trees of the wood (Song 2:3) |
| `ebook-front.html` | ebook front matter |
| `chapters/modern/` | the Modern English edition (`MODERN-ENGLISH-RULES.md`), paragraph for paragraph with `chapters/typ` |
| `communion-with-god-modern.typ`, `cover-modern.typ`, `ebook-front-modern.html` | its print edition, cover and ebook front matter |
| `source/modern-glossary.md` | the words it settled on, with the reasons |
| `source/A53713.tcp.xml` | EEBO-TCP [A53713](https://github.com/textcreationpartnership/A53713), untouched |
| `source/A53713.supplied.xml` | the TCP's misreadings corrected to the printed page, and the section numbers of the margin |
| `source/gaps.py` | the 241 gaps (211 Greek or Hebrew), read on the page images |
| `source/communion-with-god.tei.xml` | enriched TEI edition: the printed text plus every editorial decision inline |
| `source/editorial.py`, `spelling_book.py`, `nouns.py` | the book's settings, its own spellings, lowercased nouns |
| `source/outline.json`, `communion.ccel.witness.xml` | the outline levels, and Goold's text whose marks they follow |
| `source/review-report.md` | the editor decisions carried from `chapters/typ` into the TEI |
| `source/SOURCES.md` | the printings, the scans and the witnesses |

The § numbers are those of the 1657 margin, their misnumbering corrected (D-140).
