// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Augustine's
// Latin (confessions.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *
#import "style.typ": note-pages

#let contents = {
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [Confessions],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of P. Knöll’s critical edition (Vienna, 1896), corrected in some places by the other manuscripts he reports. The later critical editions, by M. Skutella (1934) and L. Verheijen (1981), were not used.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[Words in _italics_ are Scripture, as Augustine’s Latin Bible had it. \ A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours. \ The psalms are numbered as in English Bibles.]
    ]
  ],
  show-outline: false,   // contents, above: the thirteen books, without the 278 chapters
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1.0in),   // Lulu: 151-400 pages
)
// 278 short chapters: a small centred line, not a display heading
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", style: "italic", it.body)))

#show: note-pages

#contents

// the notes are numbered afresh in each book
#counter(footnote).update(0)
#include "chapters/modern/book-1.typ"
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 115%, tracking: 0.012em)
  #include "chapters/modern/book-2.typ"
]
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 103%, tracking: 0em)
  #include "chapters/modern/book-3.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/book-4.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-5.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-6.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-7.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-8.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-9.typ"
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/book-10.typ"
]
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 115%, tracking: 0em)
  #include "chapters/modern/book-11.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/book-12.typ"
#counter(footnote).update(0)
#include "chapters/modern/book-13.typ"
