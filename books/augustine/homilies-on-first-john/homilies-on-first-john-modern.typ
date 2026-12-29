// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Augustine's
// Latin (homilies-on-first-john.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *

// the passage of each homily, beside its title in the contents
#let PASSAGES = ("1 John 1:1–2:11", "1 John 2:12–17", "1 John 2:18–27", "1 John 2:27–3:8", "1 John 3:9–18",
  "1 John 3:19–4:3", "1 John 4:4–12", "1 John 4:12–16", "1 John 4:17–21", "1 John 5:1–3")
#let contents = {
  show outline.entry: it => {
    let body = it.element.body
    let m = if body.has("text") { body.text.match(regex("^Homily (\\d+)$")) }
    let page = str(it.element.location().page())
    link(it.element.location(), block(above: 0.8em, below: 0pt, width: 100%, {
      body
      if m != none { [, #emph(PASSAGES.at(int(m.captures.at(0)) - 1))] }
      box(width: 1fr, inset: (x: 0.4em), repeat[.#h(0.25em)])
      page
    }))
  }
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [Homilies on First John],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of the Benedictines of Saint-Maur (Paris, 1680), as reprinted in Migne’s _Patrologia Latina_, volume 35 (Paris, 1845). J. W. Mountain’s critical edition (Paris, 2008) was not used. The translation was made with Claude, an AI model, and checked against the Latin.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours. \ The psalms are numbered as in English Bibles.]
    ]
  ],
  show-outline: false,   // contents, above, with the passages
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)
// the passage under a homily's title
#show align: it => if it.alignment == center { v(-1.6em); it; v(1.4em) } else { it }

#contents

#include "chapters/modern/homily-0.typ"
#include "chapters/modern/homily-1.typ"
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/homily-2.typ"
]
#include "chapters/modern/homily-3.typ"
#include "chapters/modern/homily-4.typ"
#include "chapters/modern/homily-5.typ"
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/homily-6.typ"
]
#include "chapters/modern/homily-7.typ"
#include "chapters/modern/homily-8.typ"
#include "chapters/modern/homily-9.typ"
#include "chapters/modern/homily-10.typ"
