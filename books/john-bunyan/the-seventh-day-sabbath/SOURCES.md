# Questions about the Seventh-Day-Sabbath (John Bunyan, 1685): sources

## Base

**EEBO-TCP A30197** (`source/A30197.tcp.xml`, untouched; CC0; sha256 515d095a…, TCP repo commit
cdc82bb, 2014-12-23): *Questions about the Nature and Perpetuity of the Seventh-day-Sabbath. And
Proof, That the First Day of the Week is the True Christian-Sabbath. By John Bunyan. "The Son of
Man is Lord also of the Sabbath day."* London: Printed for Nath. Ponder, at the Peacock in the
Poultry, 1685. Wing B5587, ESTC R17508. [12], 144 p. TCP phase 1, keyed from EEBO image set 48479
(Early English books 1641-1700, reel 525:16), the British Library copy. About 24,100 words; 21
gaps, no macrons, no Greek or Hebrew, no margin notes.

Chosen by `EDITION-RULES.md` §1.1 (a TCP text exists), and no real choice remains, so no card:

- **The only edition in Bunyan's lifetime.** ESTC and Wing record one 1685 edition. Bunyan died
  31 August 1688 with no second edition; Charles Doe's 1692 folio Works does not include it
  (its text searched 2026-12-08); Offor (1853): "first published in the year 1685, and was not
  reprinted until the year 1806". §1.3 (a lifetime revision) has nothing to compare.
- **The TCP is a transcription of the scanned copy.** Its 158 page breaks fall exactly at the
  page breaks of the archive.org film (scan image k = TCP pb k+1; printed p. n = scan n+12),
  checked at the title, the preface's pages, pp. 1, 68, 108 and 144 (2026-12-08).
- As for The Resurrection of the Dead (decisions.toml, editor): **the 1685 printing decides
  everything; the TCP is only its transcription**, corrected to the page in
  `source/A30197.supplied.xml` where the scan shows it wrong.

Structure (the TCP's divisions, which follow the print):

| Part | Heading | Pages (1685) | Words |
|---|---|---|---|
| front | title page; "To the Reader", signed "Joh. Bunyan" | [12] | ~730 |
| Quest. I | Whether the Seventh-day-Sabbath is of, or made known to man by the Law and Light of Nature | 1-9 | 1,410 |
| Quest. II | Whether the Seventh-day-Sabbath, as to man's keeping of it holy, was ever made known to him before the Law (Sinai) | 10-24 | 2,320 |
| Quest. III | Whether when the Seventh-day-Sabbath was given to Israel in the wilderness, the Gentiles were concerned in it | 25-31 | 1,120 |
| Quest. IV | Whether the Seventh-day-Sabbath did not fall, as such, with the rest of the Jewish rites | 32-55 | 3,810 |
| Quest. V | Since it is denied that the Seventh-day-Sabbath is moral, ... what day is it that Christians should set apart for God's worship (the proof of the first day) | 56-144 | 14,770 |

Quest. V carries five objections and three further "Quest." each with its "Answ."
(`div[@type="objection"|"question"|"answer"]`), and the book has 7 lists (numbered points).

## Witnesses

- **The 1685 printing, the base copy's film** (`work/seventh-day-sabbath/scan-1685/`, archive.org
  `bim_early-english-books-1641-1700_questions-about-the-natu_bunyan-john_1685`, 157 page images,
  British Library copy). The images the TCP was keyed from, split into single pages. Stage 1 reads
  it with Kraken and Tesseract (the light pass, §1.1) and settles the 21 gaps from it.
- **Offor, *The Works of John Bunyan*, vol. 2 (1853; scan of the 1855 issue)**, pp. 359-385, with
  his "Editor's Advertisement" and six notes. Modern spelling, from the 1685 (his note 6 cites "the
  original edition"). `work/seventh-day-sabbath/offor-1853-v2/` (archive.org
  `worksofjohnbunya02buny`, PDF pages 387-413, and Project Gutenberg's transcription of the volume,
  with the treatise cut out to `gutenberg-6047-seventh-day-sabbath.txt`). A later witness for hard
  readings, not letters.
- **Online copies of Offor's text**: johnbunyan.org (`seventh-day-sabbath.pdf`) and
  sermon-online.com, cached in `work/seventh-day-sabbath/web-witnesses/`. Not independent.
- **Not found**, checked 2026-12-08: Monergism, CCEL, sermonindex.net and Chapel Library have no
  copy. **Stebbing's *Entire Works*** (1859-62), vols. 1-4 on archive.org: not in their text
  (searched for "perpetuity" and "seventh-day sabbath"). The **1692 folio Works** does not contain
  it. The 1806 "select works" vol. 3 (the first reprint) was not looked for: it is later than
  Offor's source and not a lifetime text.

## Not included

Offor's "Editor's Advertisement" and footnotes are his, not Bunyan's.
