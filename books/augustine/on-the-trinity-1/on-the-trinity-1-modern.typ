// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Augustine's
// Latin (on-the-trinity-1.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *
#import "style.typ": note-pages

#let contents = {
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [On the~Trinity, #box[Volume One]],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of the Benedictines of Saint-Maur (Paris, 1688), as reprinted in Migne’s _Patrologia Latina_, volume 42 (Paris, 1845; printing of 1886, corrected from the first). Augustine’s own note on the work is from his _Retractations_ (P. Knöll, Vienna, 1902).
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours. \ The psalms are numbered as in English Bibles.]
    ]
  ],
  show-outline: false,   // contents, above
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)
// short chapters: a small centred line, not a display heading
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", style: "italic", it.body)))

#show: note-pages

#contents

// the notes are numbered afresh in each part
#counter(footnote).update(0)
#include "chapters/modern/retractations.typ"
#counter(footnote).update(0)
#include "chapters/modern/letter-to-aurelius.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-01.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-02.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-03.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-04.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-05.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-06.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-07.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-08.typ"
