# A Day of Sacred Rest (John Owen, 1671): sources

## Base

**EEBO-TCP A53694** (`source/A53694.tcp.xml`, untouched; CC0; sha256 3821f076…, TCP repo commit
5694a0b, 2014-12-23): *Exercitations concerning the Name, Original, Nature, Use and Continuance
of a Day of Sacred Rest. Wherein the Original of the Sabbath from the Foundation of the World, the
Morality of the Fourth Commandment, with the Change of the Seventh Day are enquired into.
Together with an Assertion of the Divine Institution of the Lord's Day, and Practical Directions
for its due Observation. By John Owen, D.D.* London: Printed by R. W. [Robert White] for Nath.
Ponder, at the Peacock in Chancery Lane near Fleetstreet, 1671. Octavo. Wing O751, ESTC R25514.
[16], 255, [1], 353-454, [2] p., portrait (text continuous: p. 255 is followed by p. 353). TCP
phase 1, keyed from EEBO image set 42186 (Early English books 1641-1700, reel 1291:7), the Union
Theological Seminary copy. About 104,900 words; 236 gaps (218 Greek or Hebrew, 16 illegible
letters or words, 2 duplicate film frames); no macrons; no margin notes keyed as notes.

Chosen by `EDITION-RULES.md` §1.1 (a TCP text exists), and no real choice remains, so no card:

- **The first edition, and the only text Owen gave.** Two printings were made in his lifetime,
  both in 1671 for Ponder: the first edition (the TCP's) and "The second Edition" (ESTC R37738,
  [12], 354, [2] p.). The second is a **page-for-page resetting**: its pages open where the
  first edition's do (236 of 378 TCP page openings found at the top of the matching image of
  its film; the rest unreadable in archive.org's OCR), only the preface reset tighter, the
  pagination put right and the film's duplicate frames absent. **No revision was found**: a
  word collation of the whole TCP against its OCR shows no added, dropped or rewritten passage
  (every long unmatched run checked on the page was OCR failure on a dark frame); the preface's
  last pages read word for word the same; the preface's date moves from "Jan. 11. 1670" to
  "Jan. 11. 1671" (the same day, the year reckoned from 1 January). §1.3 therefore has
  nothing to bring to the editor. Stage 1 uses the second edition as a witness for suspected
  slips (`EDITION-RULES.md` §2), with the first edition's page deciding.
- **No other lifetime printing.** The second volume of the Hebrews Exposition (London 1674),
  where Goold later placed the treatise, does not reprint it (its text searched 2026-12-08; it
  refers once to "a weekly Sacred Rest"). Owen died 24 August 1683.
- **The TCP is a transcription of the scanned copy.** Its 378 page breaks fall exactly at the
  page breaks of the archive.org film of the first edition (scan image k = TCP pb ordinal k-1),
  checked at the portrait, title, preface, pp. 1, 2, 83, 380 and 454, and the advertisement
  (2026-12-08).
- As for The Resurrection of the Dead and the other books in this series: **the 1671 page
  decides; the TCP is its transcription**, corrected to the page in `source/A53694.supplied.xml`
  where the scan shows it wrong.

Structure (the TCP's divisions, which follow the print). Each Exercitation is headed in Latin and
English ("Exercitatio Prima." / "The First Exercitation."; V and VI in English only) and opens
with an `<argument>`, Owen's numbered summary "(1) ... (2) ...", whose numbers recur in the text
as section marks (260 "(n)" in all; 174 "§." marks):

| Part | Heading | Pages (1671) | Words | Argument | Greek/Hebrew gaps | Other gaps |
|---|---|---|---|---|---|---|
| front | portrait; title page (2 Cor 6:8 in Greek; John 5:39); "To the Reader", signed "J. O. Jan. 11. 1670." | [16] | 1,290 | | 1 | 1 word |
| I | Exercitatio Prima / The First Exercitation (differences, principles, the names of the day) | 1-39 | 11,115 | 240 | 79 | 2 duplicate frames |
| II | Exercitatio Secunda / Of the Original of the Sabbath | 40-113 | 20,760 | 256 | 70 | 4 |
| III | Exercitatio Tertia / Causes of the Sabbath | 114-219 | 31,050 | 628 | 28 | 3 |
| IV | Exercitatio Quarta / Of the Judaical Sabbath | 220-255 | 9,500 | 200 | 6 | 0 |
| V | The Fifth Exercitation, Of the Lords-Day | 353-412 | 18,130 | 328 | 30 | 6 |
| VI | Of the Lords-Day, The Sixth Exercitation (practical directions) | 413-454 | 12,520 | 164 | 4 | 1 |
| back | Ponder's advertisement, "These Books following are to be sold by Nath. Ponder" | [2] | 555 | | | 1 letter |

Latin is frequent in I-II (classical and patristic quotations; 30 `<q>`, mostly lines of the
Latin poets on the Jewish Sabbath, Juvenal and Tibullus among them) and lighter after; Greek and Hebrew (218 gaps) cluster in
I-II, the names and texts of the day. Edition: 5.5x8.5 (the editor, 2026-12-08, "today's books
5.5x8.5"); Owen's arguments inset as D-019; outlines in the outline-marks layout (D-018).

## Witnesses

- **The 1671 first edition, the base copy's film** (`work/day-of-sacred-rest/scan-1671/`,
  archive.org `bim_early-english-books-1641-1700_exercitations-concerning_owen-john_1671_0`, 379
  page images, Union Theological Seminary copy). The images the TCP was keyed from. Stage 1
  reads it with Kraken and Tesseract (the light pass, §1.1) and reads every gap, Greek and
  Hebrew included, from it.
- **The 1671 "second Edition"** (ESTC R37738; `work/day-of-sacred-rest/scan-1671-2nd/`,
  archive.org `bim_early-english-books-1641-1700_exercitations-concerning_owen-john_1671`, 367
  images; library not named on the film). Page-for-page reprint, no revision found (above). A
  second setting of the same text: the witness for suspected slips and for words dark or
  clipped on the base film.
- **Goold, *The Works of John Owen*, vol. 19** (Hebrews vol. 2; Johnstone and Hunter, 1854;
  reissued T. & T. Clark, 1862), Part V, "Concerning a Day of Sacred Rest", pp. 263 ff.
  `work/day-of-sacred-rest/goold-1854-v19/` (archive.org `worksofjohnowend0019owen` and
  `owensworks19owenuoft`, PDFs and OCR). Modern spelling, Goold's headings, preface dated 1671
  (the second edition's form). A later witness for hard readings and for the Greek and Hebrew,
  not for letters; its outline marks may serve as the `outline.json` witness, as for Indwelling
  Sin.
- **Monergism**: "An Exposition of the Epistle to the Hebrews, Vol. 2" PDF, which includes the
  treatise (`work/day-of-sacred-rest/web-witnesses/monergism-owen-hebrews2.pdf`). Goold's text,
  not independent.
- **Not found**, checked 2026-12-08: CCEL has no copy. sermonindex.net and Chapel Library did not
  turn up in a search (any copy would be Goold's text). The 1674 Hebrews vol. 2 does not contain
  it; neither do Russell's Works vol. 19 (1826) or a Google-scanned vol. 19 (OCR searched).

## Not included

Goold's headings are his. Ponder's advertisement of his books (back matter) is the publisher's;
whether to keep it is a layout question for stage 2 (`SKIP_DIVISIONS`, as other books).
