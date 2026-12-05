// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as the-distinguishing-marks-of-a-work-of-the-spirit-of-god.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [The Distinguishing Marks of a Work of the Spirit of God],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(),
  preface: [
    #align(center)[
      #text()[
        Applied to that uncommon operation that has lately appeared on the minds of many of the
        people of this land, with a particular consideration of the extraordinary circumstances
        with which this work is attended

        #v(0.6em)
        A discourse delivered at New Haven, September 10, 1741, the day after the commencement

        #v(0.6em)
        With a preface by the Rev. Mr. Cooper of Boston
      ]
    ]

    #align(center + horizon)[
      // from the 1741 title page
      #text(size: 12pt)[_Beloved, do not believe every Spirit, but test the spirits to see whether they are from God._

      — 1 John 4:1]

      #v(2em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
  show-outline: false
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks

#include "chapters/modern/preface.typ"
#include "chapters/modern/sermon.typ"
