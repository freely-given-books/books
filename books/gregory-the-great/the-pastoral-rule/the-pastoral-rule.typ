// The Classic of a church father (EDITION-RULES.md section 8, D-129): James Barmby's English in his own
// words, 1895. Not printed for sale: the site, the ebook and a PDF download.
#import "@local/fgbooks:0.15.0": *
#import "style.typ": contents, part-heads, title-lines, note-pages, whole-titles

#show: book.with(
  title: [The Pastoral Rule],
  subtitle: [In the English of James Barmby],
  author: "Gregory the Great",
  publishing-info: publisher-page(note: [
    The text is James Barmby’s English in _A Select Library of Nicene and Post-Nicene Fathers_, second series, volume 12 (New York: The Christian Literature Company, 1895). Psalms are numbered as he gives them; notes give the number in English Bibles.
  ]),
  show-outline: false,   // style.typ sets it, with the chapters
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)
#show: part-heads
#show: title-lines
#show: note-pages
#show: whole-titles

#contents

// the notes are numbered afresh in each Part
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Barmby: a little smaller than the text it introduces
#include "chapters/typ/barmby-preface.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/to-john.typ"
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 103%, tracking: 0em)
  #include "chapters/typ/part-1.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/typ/part-2.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.01em)
  #include "chapters/typ/part-3.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/part-4.typ"
