#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [Theses Sabbaticae],
  subtitle: [Or, The Doctrine of the Sabbath],
  author: "Thomas Shepard",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    Set from the London printing of 1650 (EEBO-TCP A59693), with the spelling modernized.
  ]),
  // the second of the title page's two mottoes, in Shepard's words
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _If ye hallow the Sabbath to do no work therein, then shall there enter into the gates of this city kings and princes._

        — Jeremiah 17:24–25
      ]
    ]
  ],
  // 5.5x8.5 at 10.5pt (the template's trim; the editor 2026-12-08: "Let's have today's books be
  // 5.5x8.5"), as Bunyan's Resurrection: 379 pages, under 400, so the 1in inside margin
  page-width: 5.5in,
  page-height: 8.5in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

// Orphans not allowed (page fit: a thesis heading with one line under it fell at a page foot), a note kept whole on
// its page (as Gouge and Religious Affections).
#set text(costs: (orphan: 100%))
#show footnote.entry: it => block(breakable: false, it)
// lists set as the print sets them: indented lines with their printed numbers, no bullet (every
// list in the book carries the print's own 1. 2. 3.), as Gouge
#set list(marker: [], indent: 1.5em)

// contents and running-head labels, one per chapter in order (the template pairs them with the
// chapters by index)
#metadata[The Preface] <short>
#include "chapters/typ/preface.typ"
#metadata[The Morality of the Sabbath] <short>
// page fit: a heading fell at a page's foot; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.015em)
  #include "chapters/typ/part-1-morality.typ"
]
#metadata[The Change of the Sabbath] <short>
#include "chapters/typ/part-2-change.typ"
#metadata[The Beginning of the Sabbath] <short>
#include "chapters/typ/part-3-beginning.typ"
#metadata[The Sanctification of the Sabbath] <short>
#include "chapters/typ/part-4-sanctification.typ"
