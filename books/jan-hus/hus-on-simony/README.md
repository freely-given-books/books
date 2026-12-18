# On Simony — Jan Hus

*O svatokupectví* (1413): Hus's Czech treatise on simony, the buying and selling of spiritual
things. A translated book (EDITION-RULES.md section 8): the Czech of Václav Novotný's edition
(1907) is the Classic, our English translation the Modern.

## Layout

| Path | What it is |
| --- | --- |
| `source/o-svatokupectvi-1907.thml.xml` | our Czech transcription (ThML), Novotný's section letters as division heads |
| `source/editorial.py` | settings: an Old Czech text (no modernizing), ten chapters |
| `source/SOURCES.md` | the base, how the Latin and the English were made, witnesses |
| `chapters/typ/chapter-1..10.typ` | the Czech, from the TEI |
| `chapters/modern/chapter-1..10.typ` | our English translation, section for section |
| `on-simony.typ` | the Czech edition (PDF; not for sale in print) |
| `on-simony-modern.typ` | the English translation (print) |
| `cover.typ`, `cover-modern.typ` | cover (draft, type only, until the image is chosen) |
| `ebook-front.html`, `ebook-front-modern.html` | ebook front matter |

The English drafts are kept in `work/hus-svatokupectvi/draft/` (Markdown); `work/wyclif-de-simonia/md2modern.py makes
`chapters/modern` from them.
