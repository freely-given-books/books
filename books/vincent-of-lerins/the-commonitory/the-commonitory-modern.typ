// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Vincent of Lérins's
// Latin (the-commonitory.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *
#import "style.typ": note-pages

#let contents = {
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [The Commonitory, with Phoebadius and Leporius],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Vincent of Lérins",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of these editions: _The Commonitory_, R. S. Moxon (Cambridge, 1915); Phoebadius, J.-P. Migne (_Patrologia Latina_ 20, Paris, 1845), corrected from the manuscript as printed by J. Durengues (Agen, 1927); Leporius, J.-P. Migne (_Patrologia Latina_ 31, Paris, 1846); the letter, A. Goldbacher (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 57, Vienna, 1911).
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours. \ In these works “catholic” means “universal.”]
    ]
  ],
  show-outline: false,   // contents, above
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),
)
// short chapters: a small centred line, not a display heading
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", style: "italic", it.body)))

#show: note-pages

#contents

// the notes are numbered afresh in each part
#counter(footnote).update(0)
#include "chapters/modern/commonitory.typ"
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 111%, tracking: 0em)
  #include "chapters/modern/against-the-arians.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/recantation.typ"
#counter(footnote).update(0)
#include "chapters/modern/letter-about-leporius.typ"
