// The Classic of a church father (EDITION-RULES.md section 8, D-129): the old English in its own words, Barmby's
// (1895, 1898) and Boyle's (1908). Not printed for sale: the site, the ebook and a PDF download.
#import "@local/fgbooks:0.15.0": *
#import "style.typ": contents, part-heads, title-lines, note-pages, whole-titles

#show: book.with(
  title: [On Simony],
  subtitle: [In the English of James Barmby and Patrick Boyle],
  author: "Gregory the Great",
  publishing-info: publisher-page(note: [
    The letters are in James Barmby’s English, from _A Select Library of Nicene and Post-Nicene Fathers_, second series, volumes 12 and 13 (New York: The Christian Literature Company, 1895 and 1898), and are numbered as he numbers them. The homily is in Patrick Boyle’s, from _A Homily of Saint Gregory the Great on the Pastoral Office_ (Dublin: M. H. Gill and Son, 1908).
  ]),
  show-outline: false,   // style.typ sets it, with the letters
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.875in, inside: 0.875in),
)
#show: part-heads
#show: title-lines
#show: note-pages
#show: whole-titles

#contents

// the notes are numbered afresh in each part
#counter(footnote).update(0)
#include "chapters/typ/homilies.typ"
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/typ/letters-1.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.015em)
  #include "chapters/typ/letters-2.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/typ/letters-3.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/letters-4.typ"
