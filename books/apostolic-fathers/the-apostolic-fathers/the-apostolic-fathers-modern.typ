// The new translation of a church father (EDITION-RULES.md section 8, D-129): ours, from the Greek,
// writing by writing and chapter by chapter beside Lightfoot's (the-apostolic-fathers.typ).
#import "@local/fgbooks:0.15.0": *
#import "style.typ": writing-heads, section-numbers, title-lines, note-pages

#show: book.with(
  title: [The Apostolic Fathers],
  subtitle: [A New Translation from the Greek \ #v(0.4em) With Introductions by J. B. Lightfoot],
  author: "Clement, Ignatius, Polycarp, and Others",
  publishing-info: publisher-page(note: [
    The new translation follows the Greek of Karl Bihlmeyer’s edition, _Die apostolischen Väter_ (Tübingen, 1924), and its Latin where the Greek of Polycarp is lost. The introductions are J. B. Lightfoot’s, from _The Apostolic Fathers_ (London, 1891).
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours.]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)
#show: writing-heads
#show: section-numbers
#show: title-lines
#show: note-pages

// the notes are numbered afresh in each writing
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/modern/intro-clement-1.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 106%, tracking: 0.005em)
  #include "chapters/modern/clement-1.typ"
]
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/modern/intro-clement-2.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/clement-2.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/modern/intro-ignatius.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.01em)
  #include "chapters/modern/ignatius-ephesians.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.01em)
  #include "chapters/modern/ignatius-magnesians.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.01em)
  #include "chapters/modern/ignatius-trallians.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/ignatius-romans.typ"
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 115%, tracking: 0.015em)
  #include "chapters/modern/ignatius-philadelphians.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.01em)
  #include "chapters/modern/ignatius-smyrnaeans.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 103%, tracking: 0.01em)
  #set par(leading: 0.82em, spacing: 0.82em)
  #include "chapters/modern/ignatius-polycarp.typ"
]
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.015em)
  #include "chapters/modern/intro-polycarp.typ"
]
]
#counter(footnote).update(0)
#include "chapters/modern/polycarp.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: -0.005em)
  #include "chapters/modern/intro-martyrdom.typ"
]
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/modern/martyrdom.typ"
]
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/modern/intro-didache.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: -0.005em)
  #include "chapters/modern/didache.typ"
]
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/modern/intro-barnabas.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/modern/barnabas.typ"
]
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/modern/intro-diognetus.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/diognetus.typ"
