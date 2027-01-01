// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Augustine's
// Latin (enchiridion-and-other-books-on-the-faith.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *
#import "style.typ": note-pages

#let contents = {
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [The Enchiridion #box[and Other Books] #box[on the Faith]],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin: the _Enchiridion_ from J. G. Krabinger’s critical edition (Tübingen, 1861); _The Profit of Believing_ and _On Faith and the Creed_ from J. Zycha’s (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 25, 1 and 41, Vienna, 1891 and 1900); the other three from the Benedictines of Saint-Maur, as reprinted in Migne’s _Patrologia Latina_, volume 40 (Paris, 1845). Augustine’s own notes on the books translated from his _Retractations_ (P. Knöll, Vienna, 1902).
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
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/enchiridion.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/retractations-2.typ"
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/catechizing-beginners.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/retractations-3.typ"
#counter(footnote).update(0)
#include "chapters/modern/faith-and-the-creed.typ"
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 103%, tracking: 0em)
  #include "chapters/modern/things-unseen.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/retractations-5.typ"
#counter(footnote).update(0)
#include "chapters/modern/profit-of-believing.typ"
#counter(footnote).update(0)
#include "chapters/modern/sermon-on-the-creed.typ"
