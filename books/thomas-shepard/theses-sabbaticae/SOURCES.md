# Theses Sabbaticae (Thomas Shepard, 1649/1650): sources

## Base

**EEBO-TCP A59693** (`source/A59693.tcp.xml`, untouched; CC0; sha256 d045adf7…): *Theses
Sabbaticæ. Or, The Doctrine of the Sabbath: wherein the Sabbaths I. Morality. II. Change. III.
Beginning. IV. Sanctification. are clearly discussed. Which were first handled more largely in
sundry Sermons in Cambridg in New-England in opening of the fourth Commandment ... By Thomas
Shepard, Pastor of the Church of Christ at Cambridge in New England.* London: Printed by T. R. and
E. M. for Iohn Rothwell, Sun and Fountain in Pauls Church-yard, 1650. Octavo. Wing S3145, ESTC
R31814. [28], 95, 98-184, [2]; [2], 94, 61-64 p. About 134,600 words; 497 gaps (370 one-letter,
43 Greek or Hebrew, the rest letters, words and spans); keyed from the Union Theological Seminary
copy (EEBO image set 57760).

Chosen by `EDITION-RULES.md` §1.1: a TCP text exists. Recorded 2026-12-08, with Vikunja card #247
(Editor decisions) asking whether the editor would rather have the 1649 first printing as the
base: decided 2026-12-08 (editor chose option 1, "247 do your recommendation"): the 1650 TCP is
the base, the 1649 the witness that decides suspected slips. Why it was a question at all:

- **The 1650 is a new setting, not the 1649 sheets reissued** (checked 2026-12-08 at the title page,
  the preface, Part I pp. 1-3, the passage on 1649 p. 76 / 1650 p. 95, the Part II and Part IV
  title pages, Part IV's pagination and the last page). The 1649 is a quarto, the 1650 an octavo.
  Part I takes 151 pages in 1649 and 184 in 1650. Each has its own misnumbering: 1650 p. 95
  is followed by p. 98, then 204 for 104; 1649's Part IV runs 29-50. Another compositor's spelling
  is on every page: 1649 "sons and heirs", "chiefly", "Christs coming"; 1650 "sonnes and heires",
  "chiefely", "Christs comming". The 1649 title has a third motto, Matt 24:20, which the 1650
  drops. On the Part II title, 1649 has "Master Primrose" and 1650 "Mr. Primrose".
- **The same text.** The wording agrees where compared. The 1650 makes small corrections: on the
  last page, 1649 "more then ever should rise up" becomes 1650 "more then ever, they should
  rise up".
- **Neither is the author's revision.** Shepard died at Cambridge, New England, on 25 August 1649.
  Both printings were made in London by Rothwell's printers. §1.3 (a lifetime revision) does not
  apply.
- **The only 1649 copy online is incomplete.** The Princeton copy lacks Part IV pp. 39-42 (about
  2,070 words). The 1650 film is complete.

Each part has its own title page. The TCP keys them as four `<text>`s in a `<group>`:

| Part | Title | Pages (1650) | Theses | Words | Notes |
|---|---|---|---|---|---|
| front | title page, "The Preface of the Author to the Reader", general contents of Part I | [28] | | 7,970 | 0 |
| I | The Morality of the Sabbath (subtitle: against Gomarus, Primrose, Ironside, Broad ...) | 1-184 | 207 | 83,480 | 104 |
| II | The Change of the Sabbath (against Brabourne and Primrose); title, contents | [2], 1-30 | 44 | 14,660 | 14 |
| III | The Beginning of the Sabbath (five opinions); title, contents | 35-75 | 102 | 19,220 | 9 |
| IV | The Sanctification of the Sabbath; title, contents | 79-94, 61-64 | 20 | 9,250 | 0 |

The editor (2026-12-08): "Shepard, whole book": every part and the prefatory matter.

## Witnesses

- **The 1650 printing, the base copy's film** (`work/theses-sabbaticae/scan-1650/`, archive.org
  `bim_early-english-books-1641-1700_theses-sabbatic-or-th_shepard-thomas_1650`, 313 page
  images). The TCP has one `<pb>` per image (313), so these are the images the TCP was keyed
  from, filmed as single pages. Stage 1 reads it with Kraken and Tesseract (the light pass, §1.1).
- **The 1649 first printing** (Wing S3144, ESTC R232939; quarto, London, T. R. and E. M. for John
  Rothwell, 1649): Princeton Theological Seminary copy, a colour photograph
  (`work/theses-sabbaticae/scan-1649/`, archive.org `thesessabbaticae00shep`, 272 images). It
  lacks Part IV pp. 39-42. This is the early print that decides a suspected slip (§2,
  "The early print decides"), and its clear photographs help read the 1650 film's stains. Because
  it is another setting, it gives words and not letter positions.
- **The 1649 Part III issued on its own** (Wing S3147; `work/theses-sabbaticae/scan-1649-part3/`,
  archive.org `bim_..._the-third-part-the-begi_shepard-thomas_1649`, 42 images). It is the same
  setting as Part III of the 1649 book: a second 1649 copy for Part III.
- **The 1655 printing** (Wing S3146; octavo, London, S. G. for John Rothwel): a third setting,
  posthumous. It adds *Certain Select Cases Resolved* and *The First Principles of the Oracles of
  God*, which are not part of this book. Three copies are cached in
  `work/theses-sabbaticae/scan-1655/`: the EEBO film (521 images) and the John Carter Brown copy
  filmed twice (`thesessabbaticae00shep_0`, `_1`). It is a witness for slips only.
- **The Works of Thomas Shepard, vol. 3** (Boston: Doctrinal Tract and Book Society, 1853),
  which opens with Theses Sabbaticae, all four parts, in modern spelling.
  `work/theses-sabbaticae/works-1853-v3/` (archive.org `worksofthomasshe03shep`, PDF and OCR). A
  later witness for hard readings.
- **CCEL** `shepard/sabbath`: "The Change of the Sabbath", **Part II only** (Theses 1-44), the
  Institute of Practical Bible Education's modern-spelling e-text (2000).
  `work/theses-sabbaticae/ccel/sabbath.thml.xml`. A modern witness for Part II.
- **Monergism and sermonindex.net**, checked 2026-12-08: neither has it. sermonindex's
  `/books/letter-t/` list has no Theses Sabbaticae. Monergism's Sabbath topic, read through the
  Wayback Machine, lists Shepard as an author filter but shows no copy of this work.

## Not included

The 1655's added works (*Certain Select Cases Resolved*, *The First Principles of the Oracles of
God*) are other books. The 1649 title page's third motto (Matt 24:20) is not on the 1650 title
page. The base keeps the 1650 title page as printed.
