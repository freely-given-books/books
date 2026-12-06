// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as the-resurrection-of-the-dead.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [The Resurrection of the Dead, and Eternal Judgment],
  subtitle: [
    Or, the Truth of the Resurrection of the Bodies, Both of Good and Bad at the Last Day, Asserted and Proved by God’s Word

    #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]
  ],
  author: "John Bunyan",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(),
  // the second of the title page's two texts (1665)
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Do not be amazed at this, for the hour is coming when all who are in their graves will hear His voice and come out—those who have done good to the resurrection of life, and those who have done evil to the resurrection of damnation._

        — John 5:28, 29
      ]
      #v(2em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
    ]
  ],
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
)

// Footnotes (the print's few margin notes) kept whole on their page.
#show footnote.entry: it => block(breakable: false, it)

// the outline: every level full width, each numbered point marked by its level (EDITION-RULES 4)
#show: outline-marks

#include "chapters/modern/to-the-reader.typ"

#include "chapters/modern/ch01-the-text-opened.typ"
#include "chapters/modern/ch02-the-truth-of-the-resurrection.typ"
#include "chapters/modern/ch03-the-manner-of-the-resurrection-of-the-just.typ"
#include "chapters/modern/ch04-the-saints-account.typ"
#include "chapters/modern/ch05-the-saints-reward.typ"
#include "chapters/modern/ch06-the-resurrection-of-the-wicked.typ"
// running heads: chapter 7's title is too long for the head, so it has a short one; each later chapter
// sets its own again, or it would carry chapter 7's
#metadata[The Manner of the Rising of the Wicked] <short>
#include "chapters/modern/ch07-the-manner-of-the-resurrection-of-the-wicked.typ"
#metadata[The Book of Created Things] <short>
#include "chapters/modern/ch08-the-book-of-the-creatures.typ"
#metadata[The Book of God’s Remembrance] <short>
#include "chapters/modern/ch09-the-book-of-gods-remembrance.typ"
#metadata[The Book of the Law] <short>
#include "chapters/modern/ch10-the-book-of-the-law.typ"
#metadata[The Witnesses] <short>
#include "chapters/modern/ch11-the-witnesses.typ"
// page fit: chapter 12 ended on five lines alone (p. 118); its letter spacing set so it falls well
#[
  #set text(tracking: -0.01em)
  #metadata[The Book of Life] <short>
  #include "chapters/modern/ch12-the-book-of-life.typ"
]
#metadata[The Sentence] <short>
#include "chapters/modern/ch13-the-sentence.typ"
#metadata[The Final Conclusion of the Whole World] <short>
#include "chapters/modern/ch14-the-final-conclusion.typ"
