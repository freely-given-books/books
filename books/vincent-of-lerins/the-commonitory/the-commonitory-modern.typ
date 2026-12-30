// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Vincent of Lérins's
// Latin (the-commonitory.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *
#import "style.typ": note-pages

#show: book.with(
  title: [The Commonitory],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Vincent of Lérins",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of R. S. Moxon’s critical edition (_The Commonitorium of Vincentius of Lerins_, Cambridge, 1915).
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours. \ Vincent’s “catholic” means “universal.”]
    ]
  ],
  show-outline: false,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),
)
// short chapters: a small centred line, not a display heading
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", style: "italic", it.body)))

#show: note-pages

// the notes are numbered afresh in each part
#counter(footnote).update(0)
#include "chapters/modern/commonitory.typ"
