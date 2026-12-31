// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Augustine's
// Latin (writings-on-grace-2.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *
#import "style.typ": note-pages

#let contents = {
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [Writings on~Grace, #box[Volume Two]],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of the critical edition of C. F. Urba and J. Zycha (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 60, Vienna, 1913). Augustine’s own notes on them are translated from his _Retractations_ (P. Knöll, Vienna, 1902).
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
#include "chapters/modern/retractations-1.typ"
#counter(footnote).update(0)
#include "chapters/modern/soul-and-its-origin-1.typ"
#counter(footnote).update(0)
#include "chapters/modern/soul-and-its-origin-2.typ"
#counter(footnote).update(0)
#include "chapters/modern/soul-and-its-origin-3.typ"
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 103%, tracking: 0em)
  #include "chapters/modern/soul-and-its-origin-4.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/retractations-2.typ"
#counter(footnote).update(0)
#include "chapters/modern/two-letters-1.typ"
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 108%, tracking: 0em)
  #include "chapters/modern/two-letters-2.typ"
]
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 103%, tracking: 0em)
  #include "chapters/modern/two-letters-3.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/two-letters-4.typ"
