# On Simony — John Wyclif

*Tractatus de simonia* (c. 1379-80): Wyclif's treatise on simony, the buying and selling of spiritual
things. A translated book (EDITION-RULES.md section 8): the Latin of the Wyclif Society's edition
(1898) is the Classic, our English translation the Modern.

## Layout

| Path | What it is |
| --- | --- |
| `source/de-simonia-1898.thml.xml` | our Latin transcription (ThML), the 1898 side-notes as division heads |
| `source/editorial.py` | settings: a Latin text (no modernizing), eight chapters |
| `source/SOURCES.md` | the base, how the Latin and the English were made, witnesses |
| `chapters/typ/chapter-1..8.typ` | the Latin, from the TEI |
| `chapters/modern/chapter-1..8.typ` | our English translation, side-note for side-note |
| `on-simony.typ` | the Latin edition (PDF; not for sale in print) |
| `on-simony-modern.typ` | the English translation (print) |
| `cover.typ`, `cover-modern.typ` | cover (draft, type only, until the image is chosen) |
| `ebook-front.html`, `ebook-front-modern.html` | ebook front matter |

The English drafts are kept in `work/wyclif-de-simonia/draft/` (Markdown); `md2modern.py` there makes
`chapters/modern` from them.
