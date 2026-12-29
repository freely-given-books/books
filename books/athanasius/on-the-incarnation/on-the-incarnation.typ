// The Classic of a church father (EDITION-RULES.md section 8, D-129): Archibald Robertson's English in his
// own words, 1892. Not printed for sale: the site, the ebook and a PDF download.
#import "@local/fgbooks:0.15.0": *
#import "style.typ": contents, part-heads, title-lines, note-pages, whole-titles

#show: book.with(
  title: [Against the Heathen and On the Incarnation],
  subtitle: [In the English of Archibald Robertson],
  author: "Athanasius",
  publishing-info: publisher-page(note: [
    The text is Archibald Robertson’s English in _A Select Library of Nicene and Post-Nicene Fathers_, second series, volume 4 (New York: The Christian Literature Company, 1892), with his introductions and notes.
  ]),
  show-outline: false,   // style.typ sets it, with the chapters
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)
#show: part-heads
#show: title-lines
#show: note-pages
#show: whole-titles

#contents(depth: 2)

// the notes are numbered afresh in each work
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Robertson: a little smaller than the text he introduces
#include "chapters/typ/introduction-heathen.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/against-the-heathen.typ"
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Robertson: a little smaller than the text he introduces
#include "chapters/typ/introduction-incarnation.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/typ/on-the-incarnation.typ"
]
