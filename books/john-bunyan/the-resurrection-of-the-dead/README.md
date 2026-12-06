# The Resurrection of the Dead, and Eternal Judgment — John Bunyan

*The Resurrection of the Dead, and Eternal Judgment: or, the Truth of the Resurrection of the
Bodies, Both of Good and Bad at the Last Day, Asserted and Proved by God's Word* (London: Francis
Smith, [1665]), the first edition and the only one printed in Bunyan's lifetime.

## Layout

The print is one treatise in three printed divisions (the text opened and the truth of the
resurrection, pp. 1-25; "The manner of the Resurrection of the Dead: And first of the Just",
pp. 25-103; "And the Books were opened", pp. 103-190). The edition cuts it into chapters at
Bunyan's own turns ("Having thus in few words ...", "The second Book that will be opened ..."),
titled in his words (`source/editorial.py`, `FILES`).

| Path | What it is |
| --- | --- |
| `chapters/typ/to-the-reader.typ` | Bunyan's address, "Courteous Reader" |
| `chapters/typ/ch01-the-text-opened.typ` | the text (Acts 24:14, 15) opened; what "the dead" and "the resurrection" mean |
| `chapters/typ/ch02-the-truth-of-the-resurrection.typ` | the proofs that the just must rise |
| `chapters/typ/ch03-the-manner-of-the-resurrection-of-the-just.typ` | 1 Cor 15: the seed sown; raised in incorruption, glory, power, a spiritual body; the time of their rising |
| `chapters/typ/ch04-the-saints-account.typ` | the saints give their account, the wood, hay and stubble burnt |
| `chapters/typ/ch05-the-saints-reward.typ` | their reward |
| `chapters/typ/ch06-the-resurrection-of-the-wicked.typ` | the second part of the text: the wicked must rise |
| `chapters/typ/ch07-the-manner-of-the-resurrection-of-the-wicked.typ` | how they rise; the judgment set |
| `chapters/typ/ch08-…` to `ch10-…` | "And the books were opened": the book of the creatures, of God's remembrance, of the law |
| `chapters/typ/ch11-the-witnesses.typ` | God, conscience and men's thoughts as witnesses; the sinner's plea |
| `chapters/typ/ch12-the-book-of-life.typ` | the book of life opened |
| `chapters/typ/ch13-the-sentence.typ` | "Depart from me, ye cursed" |
| `chapters/typ/ch14-the-final-conclusion.typ` | the kingdom delivered up; the final state of good and bad |
| `the-resurrection-of-the-dead.typ` | print edition (`@local/fgbooks` template, 5.5x8.5, 10.5pt) |
| `cover.typ` | the cover wrap (`scripts/plate_cover.typ`); its front panel is the ebook cover. Provisional, type only, until the editor's art |
| `ebook-front.html`, `ebook-override.css` | ebook front matter and styling |
| `source/A30200.tcp.xml` | **the source**: EEBO-TCP A30200, the 1665 printing, untouched |
| `source/A30200.supplied.xml` | the places where the TCP differs from the 1665 page, corrected to the print |
| `source/the-resurrection-of-the-dead.tei.xml` | enriched TEI edition: the 1665 text plus every editorial decision inline |
| `source/editorial.py`, `nouns.py`, `spelling_book.py`, `gap_fixes.py` | the book's settings: layout, case list, spellings, the illegible letters read from the page images |
| `source/SOURCES.md` | the base and the witnesses, and the editor's rule that the 1665 page decides |
| `source/review-report.md` | the editor decisions (the reading text against the 1665 print) |

## Everyday commands

``` sh
$ ./fgb sync resurrection      # after editing chapters/typ: into the TEI, list the changes
$ ./fgb find resurrection WORD # every place a word is, as printed and as decided
$ ./fgb page resurrection      # the side-by-side page (1665 | edition)
$ ./fgb check resurrection     # verify
$ ./fgb build resurrection     # print PDF, cover and checked EPUB into dist/
```

The PDF and the EPUB are not kept in git. Job outputs (the scan, OCR, collation, gap reading,
proofread) are in `~/Projects/fgbooks/work/resurrection-of-the-dead/`.
