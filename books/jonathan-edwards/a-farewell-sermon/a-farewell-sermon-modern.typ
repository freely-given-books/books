// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as a-farewell-sermon.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [A Farewell Sermon],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  // the Common Weal Press publisher's page, from the template, sized to this
  // small trim's text area (6.875in less 1.5in of margins)
  publishing-info: publisher-page(height: 5.35in, note: [
    Set from the Boston printing of 1751 (Evans-TCP N05272), in modern English.
  ]),
  preface: [
    #align(center)[
      #text()[
        Preached at the First Precinct

        in Northampton,

        June 22, 1750

        #v(0.6em)
        After the people’s public rejection of their minister
      ]
    ]

    #align(center + horizon)[
      // from the 1751 title page
      #text(size: 11pt)[_Therefore I testify to you#super[+] this day that I am innocent of the blood of all men. For I did not shrink back from declaring to you#super[+] the whole counsel of God._

      — Acts 20:26, 27

      #v(0.8em)
      _Have I now become your#super[+] enemy by telling you#super[+] the truth?_

      — Galatians 4:16]

      #v(1em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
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
#include "chapters/modern/preface.typ"
#metadata[2 Corinthians 1:14] <short>
#include "chapters/modern/sermon.typ"
