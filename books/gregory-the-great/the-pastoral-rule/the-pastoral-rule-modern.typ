// The Modern (EDITION-RULES.md section 8, D-129): Barmby's translation put into modern English and
// checked against the Latin; the paperback.
#import "@local/fgbooks:0.15.0": *
#import "style.typ": contents, part-heads, title-lines, note-pages, whole-titles

#show: book.with(
  title: [The Pastoral Rule],
  subtitle: [In Modern English],
  author: "Gregory the Great",
  publishing-info: publisher-page(note: [
    The translation is James Barmby’s, from _A Select Library of Nicene and Post-Nicene Fathers_, second series, volume 12 (New York, 1895), put into modern English and corrected from the Latin of H. R. Bramley’s edition (Oxford, 1874). The preface is Barmby’s, as he wrote it.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9.5pt)[A small raised plus, “you#super[+],” \ marks “you” said to more than one person. \ Notes that begin with ‡ are ours.]
    ]
  ],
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
#include "chapters/modern/barmby-preface.typ"
]
#counter(footnote).update(0)
#include "chapters/modern/to-john.typ"
#counter(footnote).update(0)
#include "chapters/modern/part-1.typ"
#counter(footnote).update(0)
#include "chapters/modern/part-2.typ"
#counter(footnote).update(0)
#include "chapters/modern/part-3.typ"
#counter(footnote).update(0)
#include "chapters/modern/part-4.typ"
