# Charity and Its Fruits: sources

`CF1852.tcp.xml` is the source for colophon, the 1852 print as printed, its own slips included. The reading text
(`../chapters/typ/`) corrects them: `transcription/print-slips.tsv`, 42 places, 15 of them references (one of these, over Lecture XVI, supplied).

**Base:** Jonathan Edwards, *Charity and Its Fruits; or, Christian Love as Manifested in the Heart and Life*, edited by
Tryon Edwards (New York: Robert Carter & Brothers, 1852). Copyright entered 1851; introduction dated New London, November 1851.
Stereotyped by T. B. Smith, printed by R. Craighead. Public domain. No transcription (TCP, Evans) exists: it was first printed in
1852, from the manuscripts. pp. iii-vi introduction, vii-ix contents, 1-530 the sixteen lectures, then ten pages of
the publisher's advertisements (images 546-555: Robert Carter & Brothers' priced list of their books, by author;
not part of the book, left out of the source). No footnotes, no Greek or Hebrew were found by any of the readings.

| Copy | Use |
|---|---|
| Library of Congress, archive.org `charityitsfruits00edw`, 562 images | **the base copy**. Lacks pp. 302-303 (not photographed); pp. 324-325 photographed twice. Otherwise complete and in order |
| Google, archive.org `charityanditsfr01edwagoog`, 564 PDF pages (printed page = PDF page - 18) | the same printing: pp. 302-303, and a check where the base copy has dirt or damage |
| Later Carter printings, archive.org `charityanditsfr02edwagoog` (dated 1854 there) and `charityanditsfr00edwagoog` (1856) | catalogued by mistake as the 1969 Banner of Truth reprint. OCR text kept, not used. For plate corrections, if ever wanted |
| London: James Nisbet & Co., 1852, archive.org `charityitsfruits00edwa`, 392 PDF pages | a separate setting of the same edited text, with British spelling (honour, shew, neighbour) and small changes of wording. Which was set from which is not established. A witness only, never the text |

Left alone: two Banner of Truth 1969 scans (`bwb_C0-BPQ-027`, `charityitsfruits0000edwa`), a modern reprint.

Seen at intake: the contents page gives Lecture XV page 433, in all three readings; the lecture opens on page 436.

## How the text was made

Three machine readings of the base copy (Kraken, PaddleOCR, PaddleOCR-VL) were set against each other, with archive.org's OCR of
both copies and the Nisbet text as outside votes. The 176 places left in doubt, pp. 302-303, the title page and the contents were read
on the page images by Claude, every paragraph start was measured against the left edge of the type, and every line with an italic word,
or a word the slant measure was unsure of, was looked at. Files and rules: `transcription/README.md`.

Measured: fifteen random pages typed by Claude from the pictures alone (3,322 words and numbers, 222 in italics) agree with the settled
text in every word, stop, italic and paragraph start (two italic words the machine had missed there were put right from that trial).
On twenty other random pages every italic was compared with the picture afterwards: 218 words in italics, no mistake.
