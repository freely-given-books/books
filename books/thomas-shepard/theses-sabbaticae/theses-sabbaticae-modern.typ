// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as theses-sabbaticae.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *

#show: book.with(
  // the 1650 title page's own English subtitle, "Or," dropped (card #263, recommendation 1)
  title: [Theses Sabbaticae],
  subtitle: [The Doctrine of the Sabbath \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Thomas Shepard",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    Set from the London printing of 1650 (EEBO-TCP A59693), in modern English.
  ]),
  // the title page's motto (Jer 17:24-25) in the Modern's wording (BSB, as Shepard abridges it), as on
  // the back cover (cover-modern.typ), and the note on Scripture and you⁺
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _If you#super[+] keep the Sabbath day holy and do no work on it, then kings and princes will enter through the gates of this city._

        — Jeremiah 17:24–25
      ]

      #v(2em)
      #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
    ]
  ],
  // 5.5x8.5 at 10.5pt, as the Classic; 151-400 pages, so Lulu's 1in inside margin
  page-width: 5.5in,
  page-height: 8.5in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)

// Orphans not allowed, a note kept whole on its page (as the Classic).
#set text(costs: (orphan: 100%))
#show footnote.entry: it => block(breakable: false, it)
// lists set as the print sets them: indented lines with their printed numbers, no bullet (as the Classic)
#set list(marker: [], indent: 1.5em)

// contents and running-head labels, one per chapter in order (the template pairs them with the
// chapters by index)
#metadata[The Preface] <short>
#include "chapters/modern/preface.typ"
#metadata[The Morality of the Sabbath] <short>
// page fit: a heading fell at a page's foot; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.005em)
  #include "chapters/modern/part-1-morality.typ"
]
#metadata[The Change of the Sabbath] <short>
#include "chapters/modern/part-2-change.typ"
#metadata[The Beginning of the Sabbath] <short>
#include "chapters/modern/part-3-beginning.typ"
#metadata[The Sanctification of the Sabbath] <short>
#include "chapters/modern/part-4-sanctification.typ"
