// The English translation of a translated book (EDITION-RULES.md section 8, D-141): our translation of Cyprian's
// Latin (on-the-unity-of-the-church.typ), section for section; the paperback.
#import "@local/fgbooks:0.16.0": *
#import "style.typ": note-pages

#let contents = {
  text(1.2em, weight: "bold")[Contents]
  v(0.4em)
  outline(title: none, depth: 2)
  pagebreak(to: "odd", weak: true)
}

#show: book.with(
  title: [The Unity of the Catholic Church #box[and Other Treatises]],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE LATIN]],
  author: "Cyprian",
  publishing-info: publisher-page(note: [
    Newly translated from the Latin of Wilhelm Hartel’s critical edition (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 3, part 1, Vienna, 1868).
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours. \ Cyprian’s “catholic” means “universal.”]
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
#include "chapters/modern/donatus.typ"
#counter(footnote).update(0)
#include "chapters/modern/dress.typ"
#counter(footnote).update(0)
// page fit: a note broken over a page or a homily ended short; its word spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 111%, tracking: 0.012em)
  #include "chapters/modern/unity.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/lapsed.typ"
#counter(footnote).update(0)
#include "chapters/modern/lords-prayer.typ"
#counter(footnote).update(0)
#include "chapters/modern/mortality.typ"
#counter(footnote).update(0)
#include "chapters/modern/fortunatus.typ"
#counter(footnote).update(0)
#include "chapters/modern/demetrianus.typ"
#counter(footnote).update(0)
#include "chapters/modern/works-and-alms.typ"
#counter(footnote).update(0)
#include "chapters/modern/patience.typ"
#counter(footnote).update(0)
#include "chapters/modern/jealousy.typ"
