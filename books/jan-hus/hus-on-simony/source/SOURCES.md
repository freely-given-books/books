# Sources: Jan Hus, On Simony (O svatokupectví)

A translated book (EDITION-RULES.md section 8, the editor 2026-12-13, card #273; Hus follows Wyclif,
card #275): the Czech is the Classic (site and PDF, not printed for sale); our English translation is
the Modern.

## Base

**Mistr Jan Hus, O svatokupectví**, edited by Václav Novotný (Prague: J. Otto, 1907), pp. 3-156 (his
page numbering skips 78). Scan: a Google scan of the Columbia copy, from
simony.sellingjesus.org/d/hus-simony.pdf (cached in `work/hus-svatokupectvi/sources/scan-1907/`; file
page N = PDF p. N+26). Novotný died 1932: public domain.

## Our Czech (`o-svatokupectvi-1907.thml.xml`)

- Begun from the Simony Reading Room's transcription (Conley Owens; public domain by its author's wish,
  the editor 2026-12-13), one file per page.
- Checked word by word against the 1907 page images: a three-way vote with the scan's own OCR and our
  Tesseract (Czech, tessdata_best) reading; 1,029 fixes where both OCRs agreed, then every other
  disagreement and every page read on the image (1,047 more: accents, Old Czech forms the transcription
  had modernized, dropped words, a few jumbled passages). Then a second, independent full read of every
  page at 400 dpi (2026-12-17), every first-pass change rechecked on the image: about 45 more fixes, 5 of
  them first-pass changes undone; the print's italics marked; where the scan cuts a letter off, Erben's
  1865 edition consulted. Logs: `work/hus-svatokupectvi/czech-check/` (logs/pass2-*.tsv, suspect-*.tsv).
  Committed on branch `hus-czech-fixes` of our copy of the Reading Room, to offer back.
- Novotný's section letters ([A], [B] ...) are each chapter's divisions; his square brackets (words he
  supplies) are kept. Left out: his note numbers and notes (the English gives them), running heads,
  page numbers. His page breaks are kept as `pb`, with his printed numbers.
- Italics: none to carry. Novotný sets the text in roman throughout (no Latin, no italic or spaced
  emphasis; checked on a contact sheet of pages across the book, 2026-12-13); only his section letters are
  italic, and they are the headings here.

## Our English (`chapters/modern`)

Translated from the Czech by Claude (the editor 2026-12-13: "start Hus"), under MODERN-ENGLISH-RULES.md and
the Wyclif choices (cards #273, #274, #275): modern English keeping Hus's voice; Scripture from the BSB,
Hus's own wording kept with the BSB in a note where his argument rests on it; Novotný's notes credited
"(Novotný)"; our own explanatory notes. Our notes (47) were fact-checked against sources
(work/hus-svatokupectvi/review/fact-check.md; 22 corrected or trimmed) and approved by the editor. A
meaning check on a 20% sample against the Czech found one error (fixed). Where Novotný's section letter
falls inside a paragraph, the English starts a paragraph there, as the Czech does. Drafts and review:
`work/hus-svatokupectvi/` (STATE.md).

## Witnesses

- The Simony Reading Room's English translation: a cross-check of ours, chapter by chapter, never the base.
- Erben's edition (Sebrané spisy české, vol. 1, Prague 1865; archive.org `sebranespisyesk01husjuoft`).
- The scan's OCR and our Tesseract reading (above).
- Not consulted: Matthew Spinka's English translation (1953), whose copyright we have not cleared.
