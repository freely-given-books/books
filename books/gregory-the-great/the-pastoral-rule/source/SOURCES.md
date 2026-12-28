# Sources: The Pastoral Rule

## Barmby's English (`barmby-1895.thml.xml`)

**The Book of Pastoral Rule**, translated by James Barmby, in *A Select Library of Nicene and Post-Nicene Fathers
of the Christian Church*, second series, vol. XII (New York: The Christian Literature Company, 1895). Public
domain. Scans: archive.org `selectlibraryofn12scha` (A) and `selectlibraryofn12schauoft` (B).

- Begun from CCEL's text of the volume (`npnf212.xml`), then compared word by word, stop by stop and capital by
  capital with the machine readings of both scans. Every place where the two scans agreed against CCEL (247) was
  looked at on the page: about 70 words, capitals and stops of CCEL's were wrong and are corrected ("hear" for its
  "bear", "Son" for "San", "groves" for "graves", "draught" for "drought").
- A second pass listed every place where neither scan has our words (242) and found four more slips of CCEL's
  ("published" for "punished", "comes on from" for "comes out from"); the proofread found two ("law Christ" for "law
  of Christ").
- Not compared: which words are italic.
- The print's own slips stand in this file (seige, calmess, witholding, strengthed, salvavation, "thou shall", "twice died
  scarlet", "he unwisely sever") and
  are corrected in `chapters/typ`.
- Small capitals (God, Lord, the opening words) and the rules under titles are not kept. The numbers in `<pb>` are
  the print's pages.

Reading text (`chapters/typ`): American spelling; Bible references in the edition's style. Barmby numbers the
Psalms as the Latin Bible does, usually with a note of the number in English Bibles; his number and note stay. Where
he gives the Latin number, or a wrong reference, without a note, the reference is corrected to the verse quoted in
English Bibles (`review-report.md` lists every change): so 1 and 2 Samuel for the Latin Bible's 1 and 2 Kings (I.3,
I.11), Jer 15:7 and Isa 9:13, which he and the Latin prints give the wrong way round (III.13), Jer 21:12, 14 for
Jer 4:4 and 23:2 (III.32), Ezek 34:4, 1 Cor 8:11, 12, and four of his psalm notes.

## Latin

Our English was checked against **S. Gregorii Magni Regulae Pastoralis Liber**, ed. H. R. Bramley (Oxford and
London: James Parker, 1874), the Benedictine text, read from page pictures; and Migne, *Patrologia Latina* 77.
Where they differ Bramley is followed. The Latin is not yet in this folder: only the letter and I.1-2 have been
typed.

## Our English (`chapters/modern`)

Barmby's translation put into modern English (the editor, 2026-12-27: his translation may be recast freely, since
it is itself a translation; Gregory's meaning, order, images and key words stay; the level of the Berean Standard
Bible, not of the NASB). Made by Claude, December 2026.

- Every chapter was read against the Latin by a fresh, independent reader (Claude Opus), eleven readings in all;
  every finding was settled against the page. What Barmby left out is restored: a sentence in I.11, "the young and
  the old" in III.1.
- Scripture is translated as Gregory quotes it, with the reference in a note, in the numbering of English Bibles.
- The preface is Barmby's own, copied from the Classic by `preface_to_modern.py`.
- The chapter headings are modern forms of the old ones. The notes marked ‡ are ours.
- Nothing in copyright was consulted for wording.

## Cover

Caspar Luyken, *David plays the harp before Saul*, etching, 1712 (from Jan Luyken's *Schriftuurlyke geschiedenissen*).
Rijksmuseum, Amsterdam, RP-P-OB-45.855, given by the museum as CC0 (`art/luyken-david-harp-1712.jpg`). `art/fade.py`
crops the border, sets it in one ink and fades its edges; nothing else is changed. The design and the green band are
the church fathers' own (`scripts/fathers_cover.typ`, D-135). The back's words are from the prologue of Part Three, each
edition's own.
