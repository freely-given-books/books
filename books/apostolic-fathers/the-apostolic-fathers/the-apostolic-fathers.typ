// The Classic of a church father (EDITION-RULES.md section 8, D-129): Lightfoot's English in his own
// words, 1891. Not printed for sale: the site, the ebook and a PDF download.
#import "@local/fgbooks:0.15.0": *
#import "style.typ": writing-heads, section-numbers, title-lines, note-pages

#show: book.with(
  title: [The Apostolic Fathers],
  subtitle: [In the English of J. B. Lightfoot \ With His Introductions],
  author: "Clement, Ignatius, Polycarp, and Others",
  publishing-info: publisher-page(note: [
    The text is J. B. Lightfoot’s English in _The Apostolic Fathers_, edited and completed by J. R. Harmer (London: Macmillan, 1891).
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)
#show: writing-heads
#show: section-numbers
#show: title-lines
#show: note-pages

// the notes are numbered afresh in each writing
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/typ/intro-clement-1.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/typ/clement-1.typ"
]
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/typ/intro-clement-2.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/clement-2.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/typ/intro-ignatius.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/ignatius-ephesians.typ"
#counter(footnote).update(0)
#include "chapters/typ/ignatius-magnesians.typ"
#counter(footnote).update(0)
#include "chapters/typ/ignatius-trallians.typ"
#counter(footnote).update(0)
#include "chapters/typ/ignatius-romans.typ"
#counter(footnote).update(0)
#include "chapters/typ/ignatius-philadelphians.typ"
#counter(footnote).update(0)
#include "chapters/typ/ignatius-smyrnaeans.typ"
#counter(footnote).update(0)
#include "chapters/typ/ignatius-polycarp.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/typ/intro-polycarp.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/polycarp.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: -0.005em)
  #include "chapters/typ/intro-martyrdom.typ"
]
]
#counter(footnote).update(0)
#include "chapters/typ/martyrdom.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/typ/intro-didache.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/didache.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/typ/intro-barnabas.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/barnabas.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Lightfoot: a little smaller than the text it introduces
#include "chapters/typ/intro-diognetus.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/diognetus.typ"
