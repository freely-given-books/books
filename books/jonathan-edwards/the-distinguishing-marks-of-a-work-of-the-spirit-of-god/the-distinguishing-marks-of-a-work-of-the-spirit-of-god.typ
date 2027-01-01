#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [The Distinguishing Marks of a Work of the Spirit of God],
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
      #text(size: 12pt)[_Beloved, believe not every spirit, but try the spirits whether they are of God._

      — 1 John 4:1]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
  show-outline: false
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks

#include "chapters/typ/preface.typ"
#include "chapters/typ/sermon.typ"
