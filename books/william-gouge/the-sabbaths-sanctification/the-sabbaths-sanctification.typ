#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [The Sabbath’s Sanctification],
  author: "William Gouge",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  // sized to the small trim's text area (6.875in less 1.5in of margins)
  publishing-info: publisher-page(height: 5.35in, note: [
    Set from the London printing of 1641 (EEBO-TCP A41671), with the spelling modernized.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Remember the Sabbath day to sanctify it._

        — Exodus 20:8
      ]
    ]
  ],
  // the small trim of Sinners and God Glorified: a household catechism as a pocket book
  page-height: 6.875in,
  page-width: 4.25in,
  page-margin: (top: 0.9in, bottom: 0.6in, outside: 0.6in, inside: 0.625in),   // Lulu: 61-150 pages
)

// lists set as the print sets them: indented lines with their printed numbers, no bullet (the
// brace branches, the rules for mercy, the scheme of aberrations), as Domestical Duties
#set list(marker: [], indent: 2em)

#include "chapters/typ/to-the-reader.typ"
#include "chapters/typ/part-1-grounds.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/part-2-directions.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/part-3-proofs.typ"
]
#include "chapters/typ/part-4-aberrations.typ"
#include "chapters/typ/part-5-motives.typ"
