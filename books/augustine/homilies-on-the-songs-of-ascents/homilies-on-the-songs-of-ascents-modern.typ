// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Augustine's
// Latin (homilies-on-the-songs-of-ascents.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *

#let contents = {
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [Homilies on the Songs of Ascents],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of the Benedictines of Saint-Maur (Paris, 1681), as reprinted in Migne’s _Patrologia Latina_, volume 37 (Paris, 1845). Franco Gori’s critical edition (Vienna, 2001) was not used.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours. \ The psalms are numbered as in English Bibles.]
    ]
  ],
  show-outline: false,   // contents, above
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)
// the line under a psalm's title
#show align: it => if it.alignment == center { v(-1.6em); it; v(1.4em) } else { it }

#contents

#include "chapters/modern/psalm-120.typ"
#include "chapters/modern/psalm-121.typ"
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 103%, tracking: 0em)
  #include "chapters/modern/psalm-122.typ"
]
#include "chapters/modern/psalm-123.typ"
#include "chapters/modern/psalm-124.typ"
#include "chapters/modern/psalm-125.typ"
#include "chapters/modern/psalm-126.typ"
#include "chapters/modern/psalm-127.typ"
#include "chapters/modern/psalm-128.typ"
#include "chapters/modern/psalm-129.typ"
#include "chapters/modern/psalm-130.typ"
#include "chapters/modern/psalm-131.typ"
#include "chapters/modern/psalm-132.typ"
#include "chapters/modern/psalm-133.typ"
#include "chapters/modern/psalm-134.typ"
