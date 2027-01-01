// The Modern (EDITION-RULES.md section 8, D-129): Barmby's letters put into modern English and checked against
// the Latin, the homilies and the decree new from the Latin; the paperback.
#import "@local/fgbooks:0.15.0": *
#import "style.typ": contents, part-heads, title-lines, note-pages, whole-titles

#show: book.with(
  title: [On Simony],
  subtitle: [Homilies and Letters, in Modern English],
  author: "Gregory the Great",
  publishing-info: publisher-page(note: [
    The letters are James Barmby’s translation (1895, 1898) in modern English, corrected from the Latin of the _Monumenta Germaniae Historica_ (MGH). The decree, from the MGH, and the homilies, from Migne’s _Patrologia Latina_, are newly translated. The letters keep Barmby’s numbers; the MGH’s numbers and dates stand beside them.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours.]
    ]
  ],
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
#include "chapters/modern/homilies.typ"
#counter(footnote).update(0)
#include "chapters/modern/letters-1.typ"
#counter(footnote).update(0)
#include "chapters/modern/letters-2.typ"
#counter(footnote).update(0)
#include "chapters/modern/letters-3.typ"
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.01em)
  #include "chapters/modern/letters-4.typ"
]
