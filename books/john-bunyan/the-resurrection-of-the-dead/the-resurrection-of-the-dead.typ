#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [The Resurrection of the Dead, and Eternal Judgment],
  subtitle: [Or, the Truth of the Resurrection of the Bodies, Both of Good and Bad at the Last Day, Asserted and Proved by God’s Word],
  author: "John Bunyan",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(),
  // the second of the title page's two texts (1665)
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Marvel not at this, for the hour is coming, in which all that are in their graves shall hear his voice, and shall come forth; they that have done good, to the resurrection of life, and they that have done evil, to the resurrection of damnation._

        — John 5:28, 29
      ]
    ]
  ],
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
)

// Footnotes (the print's few margin notes) kept whole on their page.
#show footnote.entry: it => block(breakable: false, it)

// the outline: every level full width, each numbered point marked by its level (EDITION-RULES 4)
#show: outline-marks

#include "chapters/typ/to-the-reader.typ"

#include "chapters/typ/ch01-the-text-opened.typ"
#include "chapters/typ/ch02-the-truth-of-the-resurrection.typ"
#include "chapters/typ/ch03-the-manner-of-the-resurrection-of-the-just.typ"
#include "chapters/typ/ch04-the-saints-account.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/ch05-the-saints-reward.typ"
]
// page fit: a footnote was set a page before its marker; its letter spacing set so it falls well
#[
  #set text(tracking: 0.005em)
  #include "chapters/typ/ch06-the-resurrection-of-the-wicked.typ"
]
#metadata[The Manner of the Rising of the Wicked] <short>
#include "chapters/typ/ch07-the-manner-of-the-resurrection-of-the-wicked.typ"
#include "chapters/typ/ch08-the-book-of-the-creatures.typ"
#include "chapters/typ/ch09-the-book-of-gods-remembrance.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/ch10-the-book-of-the-law.typ"
]
#include "chapters/typ/ch11-the-witnesses.typ"
#include "chapters/typ/ch12-the-book-of-life.typ"
#include "chapters/typ/ch13-the-sentence.typ"
#include "chapters/typ/ch14-the-final-conclusion.typ"
