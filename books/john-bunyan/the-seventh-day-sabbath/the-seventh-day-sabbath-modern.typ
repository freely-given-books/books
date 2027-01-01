// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as the-seventh-day-sabbath.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [Questions about the Nature and Perpetuity of the Seventh-Day Sabbath],
  subtitle: [And Proof That the First Day of the Week Is the True Christian Sabbath \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "John Bunyan",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(note: [
    Set from the London printing of 1685 (EEBO-TCP A30197), with the spelling modernized.
  ]),
  // the title page's text (1685)
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _The Son of Man is Lord even of the Sabbath._

        — Mark 2:28

      #v(2em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own \ Bible where his argument rests on its wording; capitals for God in quotations \ (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
      ]
    ]
  ],
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
)

// lists set as the print sets them: indented lines with their printed numbers, no bullet
// (Question IV's reasons and types), as The Sabbath's Sanctification
#set list(marker: [], indent: 1em)

// contents and running-head labels, one per chapter in order (the template pairs them with the
// chapters by index)
#metadata[To the Reader] <short>
#include "chapters/modern/to-the-reader.typ"
#metadata[Question I] <short>
#include "chapters/modern/question-1.typ"
#metadata[Question II] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.005em)
  #include "chapters/modern/question-2.typ"
]
#metadata[Question III] <short>
#include "chapters/modern/question-3.typ"
#metadata[Question IV] <short>
#include "chapters/modern/question-4.typ"
#metadata[Question V] <short>
#include "chapters/modern/question-5.typ"
