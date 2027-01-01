#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [A Farewell Sermon],
  author: "Jonathan Edwards",
  // the Common Weal Press publisher's page, from the template, sized to this
  // small trim's text area (6.875in less 1.5in of margins)
  publishing-info: publisher-page(height: 5.35in, note: [
    Set from the Boston printing of 1751 (Evans-TCP N05272), with the spelling modernized.
  ]),
  preface: [
    #align(center)[
      #text()[
        Preached at the First Precinct

        in Northampton,

        June 22, 1750

        #v(0.6em)
        After the people's public rejection of their minister
      ]
    ]

    #align(center + horizon)[
      // from the 1751 title page
      #text(size: 11pt)[_Wherefore I take you to record this day, that I am pure from the blood of all men: for I have not shunned to declare unto you all the counsel of God._

      — Acts 20:26, 27

      #v(0.8em)
      _Am I therefore become your enemy, because I tell you the truth?_

      — Galatians 4:16]
    ]
  ],
  // the trim of Sinners: Edwards's sermons as small books
  page-height: 6.875in,
  page-width: 4.25in,
  page-margin: (top: 0.9in, bottom: 0.6in, outside: 0.6in, inside: 0.625in),   // Lulu: 61-150 pages
  show-outline: false
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks

// the right-hand running heads: the sermon's own title would repeat the book's, so its text stands there
#metadata[The Preface] <short>
#include "chapters/typ/preface.typ"
#metadata[2 Corinthians 1:14] <short>
#include "chapters/typ/sermon.typ"
