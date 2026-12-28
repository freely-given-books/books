# Jerome's Commentary on the Minor Prophets: the print set

2 paperbacks, 6×9, one column, 10 pt, English only, print only; one release unit (`volume.toml`), signed off
together (the editor, 2026-12-28, D-136). The Latin and the English side by side are read on the commentary site.

| Volume | Books |
| --- | --- |
| I | Hosea, Joel, Amos, Obadiah, Jonah, Micah |
| II | Nahum, Habakkuk, Zephaniah, Haggai, Zechariah, Malachi |

## The text

The masters are `../commentaries/<book>/source/<book>.tei.xml`: the Latin of Migne, *Patrologia Latina* 25 (Paris, 1865),
typed by us from pictures of the print (Internet Archive `sanctieusebiihie05jero`), and our own English beside it, with
the notes. Each is its own source: there is no older transcription. Every misprint corrected in the Latin is listed in its header.
The English was made by Claude for Common Weal Press, December 2026, and checked against the Latin (rules: EDITION-RULES.md
section 8; the skill `latin-translation`). All of it is CC0. **A fix goes into the master**, then the print text is made again.

- `make.py`: writes `text/<book>.typ`, the English for print, from the masters; `make.py --check` (part of `./fgb check`)
  says whether it is what they give. It also sets the headings where a commentary's second or third Book begins (its
  preface stands inside a passage of the print) and reads the Bible references of the notes for the index.
- `fit.json`: paragraphs set a hair wider or closer, so that a note stands on the page of its marker. After a change of
  the text or the design it may have to be made again (`work/jerome/print/fit.py`).
- `jerome-print.typ`: Jerome's own settings and heads; the page itself is the template `@local/fgbooks-commentary`, which Gill's
  sets share. `commentary-on-the-minor-prophets-vol-N.typ`: the volumes.
- `cover-vol-N.typ`, `wrap.typ`, `art/face.png`: the covers. The picture is Jerome writing, from Albrecht Dürer's woodcut
  *Saint Jerome in His Study* (1511), Rijksmuseum, Amsterdam, public domain; cropped and toned.

`./fgb build jerome/commentary-on-the-minor-prophets` makes the PDFs and covers from this folder alone.
