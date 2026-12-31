// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Tertullian's
// Latin (the-apology.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *
#import "style.typ": note-pages

#let contents = {
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [The Apology and Other Writings],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Tertullian",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of the critical editions: _The Apology_, J.-P. Waltzing (Liège and Paris, 1919); _The Testimony of the Soul_, A. Reifferscheid and G. Wissowa (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 20, Vienna, 1890); _To Scapula_, F. Oehler (Leipzig, 1853).
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours. \ An “apology” here is a speech for the defense.]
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
#include "chapters/modern/apology.typ"
#counter(footnote).update(0)
#include "chapters/modern/testimony.typ"
#counter(footnote).update(0)
#include "chapters/modern/scapula.typ"
