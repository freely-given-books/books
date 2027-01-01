# The Bruised Reed and Smoking Flax — Richard Sibbes

*The Bruised Reed and Smoaking Flax. Some Sermons contracted out of the 12. of Matth. 20. At the
desire, and for the good of weaker Christians* (London: printed by M.F. for R. Dawlman, 1635), the
last printing of Sibbes's lifetime: the text he enlarged after the first edition of 1630.

## Layout

The book has three Parts on the three clauses of Matthew 12:20, from Sibbes's own table of
contents. The second Part is divided by its Uses, the third into six Conclusions. The edition
cuts its chapters at those turns and titles them in the contents' words (`source/editorial.py`,
`FILES`). The chapter titles of the posthumous 1658 printing are not Sibbes's and are not used.

| Path | What it is |
| --- | --- |
| `chapters/typ/epistle-dedicatory.typ` | to Sir Horatio Vere and the Lady Mary Vere |
| `chapters/typ/to-the-reader.typ` | "To the Christian Reader" |
| `chapters/typ/ch01-…`, `ch02-…` | Part I: Christ will not break the bruised reed |
| `chapters/typ/ch03-…` to `ch11-…` | Part II: nor quench the smoking flax (grace little at first, mingled with corruption; the Uses) |
| `chapters/typ/ch12-…` to `ch19-…` | Part III: until he send forth judgment unto victory (the six Conclusions, the general application) |
| `the-bruised-reed.typ` | print edition (`@local/fgbooks` template, 5.5x8.5, 10.5pt) |
| `cover.typ`, `art/wrap.jpg` | the cover wrap (`scripts/plate_cover.typ`); its front panel is the ebook cover |
| `ebook-front.html`, `ebook-override.css` | ebook front matter and styling |
| `source/bruised-reed-1635.tcp.xml` | **the source**: our transcription of the 1635 printing (`source/transcription-report.md`, `source/transcription/`) |
| `source/A12171.witness.xml` | EEBO-TCP A12171, the 1630 first edition, untouched: the transcription's starting text |
| `source/the-bruised-reed.tei.xml` | enriched TEI edition: the 1635 text plus every editorial decision inline |
| `source/editorial.py`, `nouns.py`, `spelling_book.py`, `outline.json` | the book's settings: layout, macrons, case list, spellings, outline levels |
| `source/SOURCES.md` | the base and the witnesses, and the editor's choice of 1635 |
| `source/review-report.md` | the editor decisions (the reading text against the 1635 print) |

## Everyday commands

``` sh
$ ./fgb sync the-bruised-reed      # after editing chapters/typ: into the TEI, list the changes
$ ./fgb find the-bruised-reed WORD # every place a word is, as printed and as decided
$ ./fgb page the-bruised-reed      # the side-by-side page (1635 | edition)
$ ./fgb check the-bruised-reed     # verify
$ ./fgb build the-bruised-reed     # print PDF, cover and checked EPUB into dist/
```

The PDF and the EPUB are not kept in git. The job outputs are in
`~/Projects/fgbooks/work/the-bruised-reed/`: the scans, the OCR, the transcription work, the
proofread.
