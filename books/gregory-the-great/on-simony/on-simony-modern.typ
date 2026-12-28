// The Modern (EDITION-RULES.md section 8, D-129): Barmby's letters put into modern English and checked against
// the Latin, the homilies and the decree new from the Latin; the paperback.
#import "@local/fgbooks:0.15.0": *
#import "style.typ": contents, part-heads, title-lines, note-pages, whole-titles

#show: book.with(
  title: [On Simony],
  subtitle: [Homilies and Letters, in Modern English],
  author: "Gregory the Great",
  publishing-info: publisher-page(note: [
    The letters are James Barmby’s translation, from _A Select Library of Nicene and Post-Nicene Fathers_, second series, volumes 12 and 13 (New York, 1895 and 1898), put into modern English and corrected from the Latin. The homilies and the decree are newly translated. The Latin of the letters and the decree is that of the _Monumenta Germaniae Historica_ (MGH), _Epistolae_ 1 and 2, edited by Paul Ewald and Ludo Hartmann (Berlin, 1887–1899), compared with that of Migne, _Patrologia Latina_, volume 77; of the homilies, Migne, volume 76. The letters stand under Barmby’s and Migne’s numbers, with the MGH’s numbers and dates.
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
