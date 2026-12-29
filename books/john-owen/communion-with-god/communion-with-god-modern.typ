// The Modern English edition, the whole book (MODERN-ENGLISH-RULES.md): the same book as communion-with-god.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/section_marks.typ": section-marks

#show: book.with(
  title: [Communion with God],
  subtitle: [
    Of Communion with God the Father, Son, and Holy Ghost, Each Person Distinctly, in Love, Grace, and Consolation

    #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]
  ],
  author: "John Owen",
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _This is the Modern English edition of the whole book: To the Reader and the three Parts._
      ]
      #v(2em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general. The footnotes are Owen’s own; translations of his Latin and Greek are added in brackets.]
    ]
  ],
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    Set from the Oxford printing of 1657 (EEBO-TCP A53713), with the spelling modernized.
  ]),
  // 5.5x8.5 at 10.5pt, as Owen's other paperbacks; Lulu's inside margin for 401-600 pages
  page-width: 5.5in,
  page-height: 8.5in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1.125in),
)

// Orphans not allowed, a note kept whole on its page (as A Day of Sacred Rest).
#set text(costs: (orphan: 100%))
#show footnote.entry: it => block(breakable: false, it)
// the outline: every level full width, each numbered point marked by its level (D-018)
#show: outline-marks
// the 1657 print's section numbers, small in the outer margin (D-140)
#show: section-marks.with(outside: 0.75in)

// lists set as the print sets them: indented lines with their printed numbers, no bullet
#set list(marker: [], indent: 1em)

// contents and running-head labels, one per chapter in order (the edition's, not Owen's)
#metadata[To the Reader] <short>
// page fit: a hair smaller, so the preface stands whole on one page (page-fit skill)
#[
  #set text(size: 10pt)
  #include "chapters/modern/to-the-reader.typ"
]

= Part I: Communion with the Father

#metadata[The Saints Have Communion with God] <short>
#include "chapters/modern/part-1/chapter-01.typ"
#metadata[Communion with Each Person Distinctly] <short>
#include "chapters/modern/part-1/chapter-02.typ"
#metadata[Communion with the Father in Love] <short>
#include "chapters/modern/part-1/chapter-03.typ"
#metadata[Holding Communion with the Father] <short>
// page fit: a note parted from its marker or a chapter ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 115%, tracking: 0.005em)
  #include "chapters/modern/part-1/chapter-04.typ"
]

= Part II: Communion with the Son

#metadata[Fellowship with Christ] <short>
#include "chapters/modern/part-2/chapter-01.typ"
#metadata[Communion with Christ in Grace] <short>
#include "chapters/modern/part-2/chapter-02.typ"
#metadata[The Marriage Relation] <short>
#include "chapters/modern/part-2/chapter-03.typ"
#metadata[The Excellencies of Christ] <short>
#include "chapters/modern/part-2/chapter-03-digression-1.typ"
#metadata[All Wisdom Laid Up in Christ] <short>
// page fit: a note parted from its marker or a chapter ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 115%, tracking: 0em)
  #include "chapters/modern/part-2/chapter-03-digression-2.typ"
]
#metadata[Christ’s Delight in His Saints] <short>
#include "chapters/modern/part-2/chapter-04.typ"
#metadata[Christ Values His Saints] <short>
#include "chapters/modern/part-2/chapter-05.typ"
#metadata[Purchased Grace] <short>
#include "chapters/modern/part-2/chapter-06.typ"
#metadata[The Nature of Purchased Grace] <short>
#include "chapters/modern/part-2/chapter-07.typ"
#metadata[Acceptance with God] <short>
#include "chapters/modern/part-2/chapter-08.typ"
#metadata[Communion with Christ in Holiness] <short>
#include "chapters/modern/part-2/chapter-09.typ"
#metadata[Adoption] <short>
#include "chapters/modern/part-2/chapter-10.typ"

= Part III: Communion with the Holy Spirit

#metadata[The Comforter Sent] <short>
#include "chapters/modern/part-3/chapter-01.typ"
#metadata[The Workings of the Holy Spirit] <short>
#include "chapters/modern/part-3/chapter-02.typ"
#metadata[The Effects of the Comforter] <short>
#include "chapters/modern/part-3/chapter-03.typ"
#metadata[Consolation, Peace, and Joy] <short>
// page fit: a note parted from its marker or a chapter ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 115%, tracking: 0em)
  #include "chapters/modern/part-3/chapter-04.typ"
]
#metadata[The False Spirit Exposed] <short>
#include "chapters/modern/part-3/chapter-05.typ"
#metadata[Preparation for Communion] <short>
#include "chapters/modern/part-3/chapter-06.typ"
#metadata[Not to Grieve, Quench, or Resist] <short>
#include "chapters/modern/part-3/chapter-07.typ"
#metadata[Worshiping the Holy Spirit] <short>
#include "chapters/modern/part-3/chapter-08.typ"
