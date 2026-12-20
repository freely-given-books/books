# Mr. Rutherford's Letters (Samuel Rutherford, 1664/1675): sources

## Base

**Parts I–II: EEBO-TCP A57970** (`source/A57970.tcp.xml`, untouched; CC0; sha256 e50c2db0…, TCP
repo commit 405efd2, 2014-12-23): *Joshua Redivivus, or Mr Rutherfoord's Letters, Divided in two
Parts. The First, Containing these which were written from Aberdeen ... The Second, Containing,
some which were written from Anwoth ... & others upon diverse occasions afterward, from St Andrews,
London, &c.* [Rotterdam?], 1664 (title: "Printed in the Yeer M DC LXIIII"). Wing R2381, ESTC
R31792. [48], 576 p. TCP phase 1, keyed from EEBO image set 57570 (Early English books 1641-1700,
reel 1513:10). About 245k words; 1,078 illegible gaps, 3 foreign; 9 notes; 286 letters (Part I
215, Part II 71), the long preface "To the Christian Reader", a second short preface, the Latin
poem *Ad Lectorem in Epistolas*, and an errata leaf.

The first edition, published by Robert M'Ward (Rutherford's former amanuensis) three years after
Rutherford's death (1661). No edition was revised by the author, so EDITION-RULES §1.3 (a lifetime
revision) does not apply; each part is based on its first printing.

**Part III (pending the editor's card #285): the 1675 "Third Edition"**, *Mr Rutherfoord's
Letters, The Third Edition, Now divided in three Parts* ("Printed in the Year 1675"), whose Third
Part adds 68 letters (about 52k words) not in 1664 ("Some more Letters of the same Author, from
Anwoth & Edinburgh, before his confinement at Aberdeen; from Aberdeen during his confinement; and
from St Andrewes, &c. after his enlargement"). No TCP exists: own OCR (Kraken + PaddleOCR) of the
scan below, gaps read on the page images.

## Witnesses

- **The 1664 printing** (`work/rutherford-letters/scan-1664/`, archive.org
  `bim_early-english-books-1641-1700_joshua-redivivus_rutherford-samuel_1664`, 627 frames, 800 ppi
  grey, from microfilm IA40313712-53). The film the TCP was keyed from (same reel), split into
  single pages. Kraken + PaddleOCR PP-OCRv6 + PaddleOCR-VL (stage 1).
- **1671, second edition** (archive.org
  `bim_early-english-books-1641-1700_joshua-redivivus-_rutherford-samuel_1671`, 629 frames): a
  reprint of 1664 (Bonar: "very inaccurate"). archive.org OCR text only, in
  `work/rutherford-letters/sources/archive/`; for hard places.
- **1675, third edition** (`work/rutherford-letters/scan-1675/`, archive.org
  `bim_early-english-books-1641-1700_rutherfoords-letters-_rutherford-samuel-r_1675`, 726 frames;
  a second copy/issue `..._mr-rutherfoords-letters_rutherford-samuel_1675`, OCR text only). Base of
  Part III (if chosen); witness to Parts I–II. Same three OCR engines.
- **Bonar, *Letters of Samuel Rutherford*** (Edinburgh, 1891; 365 letters, modern spelling, in
  date order). Project Gutenberg 42557 (`sources/archive/bonar1891-gutenberg-42557.txt`); scan
  archive.org `letterssamuelru00bonagoog`. A later editor's text: wording votes and notes on
  correspondents only.

## Cover

**The portrait** (the editor, card #287, 2026-12-19): Samuel Rutherford, oil on canvas, 17th century,
unidentified painter (Commons: "Unidentified painter / Robert Walker"), St Andrews (Art UK
`samuel-rutherford-16001661-125640`). Public domain. Wikimedia Commons
[File:Samuel Rutherford St. Andrews.jpg](https://commons.wikimedia.org/wiki/File:Samuel_Rutherford_St._Andrews.jpg),
the original file (`imageinfo` url, 2026-12-19): 1200x1263 px, sha1 44290fabd24e6c101879b6585f57830d4082973d,
kept untouched as `art/rutherford-st-andrews.jpg`; the same image as the author page on the site
(commonwealpress `public/authors/SOURCES.md`). Commons offers nothing larger.
`art/fade.py` sets it, unresampled, on a wider canvas of the cover's ground and fades it in
(`art/plate.jpg`), placed 5in wide on the front: 300 ppi.

**Back:** Rutherford's own words, Letter CXXXIV (Aberdeen, March 13, 1637, to John Ewart), quoted from
`chapters/typ/letters-08.typ` (the Modern's back: the same lines from `chapters/modern/letters-08.typ`).
