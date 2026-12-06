# Sources: The Resurrection of the Dead, and Eternal Judgment (John Bunyan, 1665)

**The 1665 printing is the base, and it decides everything** (the editor, 2026-12-01). It is the
first edition and the only one printed in Bunyan's lifetime, so there is no choice of base
(EDITION-RULES 1).

- EEBO-TCP A30200 is only our transcription of that printing. Wherever the TCP and the 1665 page
  images differ, the page is followed, and the difference is recorded as a correction in
  `A30200.supplied.xml` (`<corrections>`, with the evidence).
- The 1850 reprint, Offor and Monergism are witnesses only. They are used to find places to
  look. No reading is taken from them, and no wording is changed to match them: a later editor's
  change is not a fix.
- A 1665 reading that looks like a misprint is decided from the 1665 page and the sense, and
  recorded as an emendation in the reading text with its evidence. A real wording question goes
  in the batch for the editor.

| Role | Source | File |
| --- | --- | --- |
| **Base** | EEBO-TCP A30200: *The Resurrection of the Dead, and Eternall Judgement* (London: Francis Smith, [1665]; Wing B5581), the first edition, CC0. Keyed from EEBO image set 102285 (British Library copy, microfilm reel 1565:26). | `A30200.tcp.xml` (untouched) |
| Corrections to the transcription | The places where the TCP differs from the 1665 page, each read on the page image. | `A30200.supplied.xml` |
| Scan of the base printing | archive.org `bim_early-english-books-1641-1700_the-resurrection-of-the-_bunyan-john_1665` (the same British Library film, 199 images, one printed page each), read with Kraken (CATMuS-Print fondue large) and Tesseract for the light pass, and every gap and every `▪` read from it. | `work/resurrection-of-the-dead/scan-1665`, `ocr-1665` |
| Witness | *The Greatness of the Soul, Sighs from Hell, and The Resurrection of the Dead* (Philadelphia: American Baptist Publication Society, [1850]), archive.org `greatnessofsouls00buny`, its OCR text. A modernized reprint; places to look only. | `work/resurrection-of-the-dead/witness-1850` |
| Witness | *The Works of John Bunyan*, ed. George Offor (Glasgow: Blackie, 1853-55), vol. 2, archive.org `worksofjohnbunya02buny`, its OCR text. Offor's text, from the 1665 edition with his spelling and some readings of his own; places to look only. | `work/resurrection-of-the-dead/witness-offor` |
| Witness | Monergism's ebook, *The Resurrection of the Dead and Eternal Judgment* (`monergism.com/thethreshold/sdg/bunyan/`, read through the Wayback Machine, 2026-12-01). An Offor-type modernized text (Offor's headings and spelling), not a separate witness of 1665. | `resurrection.monergism.epub` (git-ignored) |
| Not found | CCEL (no copy: 404) and sermonindex.net (no copy listed, 2026-12-01). | |
