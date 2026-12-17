# Sources: John Wyclif, On Simony (Tractatus de simonia)

A translated book (EDITION-RULES.md section 8, the editor 2026-12-13, card #273): the Latin is the
Classic (site and PDF, not printed for sale); our English translation is the Modern.

## Base

**Iohannis Wyclif Tractatus de simonia**, edited by Dr. Herzberg-Fränkel and Michael Henry Dziewicki
(London: Wyclif Society, Trübner, 1898), pp. 1-113: the only printed edition. Scan: archive.org
`iohanniswycliftr16wycl` (cached in `work/wyclif-de-simonia/sources/scan-1898/`; printed p. N = PDF
p. N+44). Public domain.

## Our Latin (`de-simonia-1898.thml.xml`)

- Begun from the Simony Reading Room's transcription (Conley Owens, simony.sellingjesus.org; public
  domain by its author's wish, the editor 2026-12-13), one file per printed page.
- Checked word by word against the 1898 page images: a three-way vote with the scan's own OCR and our
  Tesseract (Latin) reading; 227 fixes where both OCRs agreed, then every other disagreement and every
  page read on the image (about 975 more). Logs: `work/wyclif-de-simonia/latin-check/` (corrections.tsv,
  logs/all-corrections.tsv). Then a second, independent full read of every page (2026-12-17), every
  first-pass change rechecked on the image: 19 more fixes, 3 of them first-pass changes undone, and the
  side-notes read again (all as printed, but the four above); the print's italics marked (51 canon and
  decretal titles). Logs: latin-check/logs/pass2-*.tsv, sidenotes-*.tsv, suspect-*.tsv, italics.tsv.
  The corrected pages were also handed back to the Reading Room.
- The 1898 editors' English side-notes are each chapter's headings, one division per note, read from the
  page image with their spelling; four plain misprints in them corrected (involve -> involved, must ->
  most, infectad -> infected, he -> be). Where a note stands beside the middle of a paragraph, the
  paragraph is divided there (121 places; list in `work/wyclif-de-simonia/classic/REPORT.md`).
- 1898 page breaks kept as `pb` (113 pages). Left out: running heads, the editors' apparatus of
  manuscript variants and their source notes (their source identifications are in the English notes).
- Three spaces before a colon (the 1898 thin space) closed up.

## Our English (`chapters/modern`)

Translated from the corrected Latin by Claude, chapter by chapter (the editor 2026-12-13: "You can
translate"), under MODERN-ENGLISH-RULES.md and the editor's answers on cards #273, #274: more modern
English keeping Wyclif's voice; Scripture from the BSB, Wyclif's Latin-Bible wording kept with the BSB in
a note where his argument rests on it (16 places); the 1898 side-notes as headings (spelling modernized);
the 1898 editors' source identifications and our own explanatory notes as footnotes. Our notes (162) were
fact-checked against sources (work/wyclif-de-simonia/review/fact-check-ch*.md; 24 corrected or trimmed)
and approved by the editor. A meaning check on a 20% sample against the Latin found one error (fixed).
Drafts and review: `work/wyclif-de-simonia/` (STATE.md).

## Witnesses

- The Simony Reading Room's English translation: a cross-check of ours, chapter by chapter, never the base.
- The scan's OCR and our Tesseract reading (above).
- Not consulted: T. A. McVeigh's translation (Fordham, 1992), in copyright.
