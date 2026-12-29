# Sources: Against the Heathen and On the Incarnation

## Robertson's English (`robertson-1892.thml.xml`)

**Against the Heathen** and **On the Incarnation of the Word**, translated by Archibald Robertson, with his
introductions and notes, in *A Select Library of Nicene and Post-Nicene Fathers of the Christian Church*, second
series, vol. IV (New York: The Christian Literature Company, 1892). Public domain. Scans: archive.org
`selectlibraryofn0004henr`, `selectlibraryofn04schauoft`, `niceneandpostnic04unknuoft`.

- Begun from CCEL's text of the volume (`npnf204.xml`), then compared by machine, words and stops, with the machine
  readings of the three scans; the places where they spoke against CCEL were looked at on the page. About 50 words
  and stops of CCEL's were wrong and are corrected ("impassible" for "impossible", "effected" for "erected", "Gad"
  for "God", "images" for "inmates", "Nutt" for "Null").
- A note of another work in the volume (on the Historia Acephala), which CCEL hangs on the introduction to On the
  Incarnation, is left out.
- Not fully compared: the footnotes (the machine readings of the small Greek and Latin are poor), and which words
  are italic.
- "boldy" (Against the Heathen, §45), a slip of the print, is "boldly", as in CCEL.
- "their light and movement and light" (On the Incarnation, §42, 4), a slip of the print (and of Robertson's separate
  printing of 1891), is "light and movement and life": the Greek has φωτίζεσθαι, καὶ κινεῖσθαι, καὶ ζῆν.
- The page numbers in the two tables of contents at the end of the introductions are left out, and small capitals
  are not kept.

Reading text (`chapters/typ`): American spelling; Bible references in the edition's style. Robertson's section
numbers stay in the line, as printed. Five notes that cite another of his notes by its number on the page now cite it
by its place ("41. 5, and note there"); numbers of notes in other works stay.

## Greek

- *Against the Heathen*: Migne, *Patrologia Graeca* 25 (the Benedictine text of Montfaucon).
- *On the Incarnation*: Archibald Robertson, *St. Athanasius on the Incarnation: The Greek Text*, edited for the use of students (London: D. Nutt, 2nd ed., 1893).

Our English was checked against page pictures of both. Robertson's own English was made from the older text, so in a
few places it differs from his Greek; the Greek decides. Doubtful places were looked up in accounts of the newer
critical work, for facts only: no wording was taken from anything in copyright or under a share-alike licence. A
difference that matters has a note. The Greek is not yet in this folder.

## Our English (`chapters/modern`)

Robertson's translation put into modern English (the editor, 2026-12-28: it may be recast freely, since it is itself a
translation; Athanasius's meaning, order, images and key words stay; the level of the Berean Standard Bible). Made by
Claude, December 2026.

- Every chapter was read against the Greek by a fresh, independent reader (Claude Opus); every finding was settled
  against the page. A sentence Robertson leaves out in Against the Heathen 33 is restored.
- Scripture is translated as Athanasius quotes it, with the reference in a note.
- The introductions are Robertson's own, copied from the Classic by `introductions_to_modern.py`, without the tables
  of contents, which follow the Classic's sections.
- The chapter headings and the notes marked ‡ are ours. The facts in those notes were checked against sources.

## Cover

Caspar Luyken, *Paul before the members of the Areopagus in Athens*, etching, 1712. Rijksmuseum, Amsterdam,
RP-P-OB-46.088, public domain (CC0) (`art/luyken-areopagus-1712.jpg`). `art/fade.py` crops the border, sets it in one
ink and fades its edges; nothing else is changed. The design and the blue band are the church fathers' own
(`scripts/fathers_cover.typ`, D-135). The back's words are from On the Incarnation 46, each edition's own.
