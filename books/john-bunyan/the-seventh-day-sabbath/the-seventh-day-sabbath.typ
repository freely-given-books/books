#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [Questions about the Nature and Perpetuity of the Seventh-Day Sabbath],
  subtitle: [And Proof That the First Day of the Week Is the True Christian Sabbath],
  author: "John Bunyan",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(note: [
    Set from the London printing of 1685 (EEBO-TCP A30197), with the spelling modernized.
  ]),
  // the title page's text (1685)
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _The Son of man is Lord also of the Sabbath day._

        — Mark 2:28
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
#include "chapters/typ/to-the-reader.typ"
#metadata[Question I] <short>
#include "chapters/typ/question-1.typ"
#metadata[Question II] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.005em)
  #include "chapters/typ/question-2.typ"
]
#metadata[Question III] <short>
#include "chapters/typ/question-3.typ"
#metadata[Question IV] <short>
#include "chapters/typ/question-4.typ"
#metadata[Question V] <short>
#include "chapters/typ/question-5.typ"
