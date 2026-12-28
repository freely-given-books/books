// The Modern (EDITION-RULES.md section 8, D-129): Robertson's translation put into modern English and
// checked against the Greek; the paperback.
#import "@local/fgbooks:0.15.0": *
#import "style.typ": contents, part-heads, title-lines, note-pages, whole-titles

#show: book.with(
  title: [Against the Heathen and On the Incarnation],
  subtitle: [In Modern English],
  author: "Athanasius",
  publishing-info: publisher-page(note: [
    The translation is Archibald Robertson’s, from _A Select Library of Nicene and Post-Nicene Fathers_, second series, volume 4 (New York, 1892), put into modern English and corrected from the Greek: Migne’s _Patrologia Graeca_ 25 for _Against the Heathen_, and Robertson’s own edition (London, 1893) for _On the Incarnation_. The introductions are Robertson’s, as he wrote them.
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

#contents()

// the notes are numbered afresh in each work
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Robertson: a little smaller than the text he introduces
#include "chapters/modern/introduction-heathen.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/modern/against-the-heathen.typ"
]
#counter(footnote).update(0)
#[#set text(size: 10.5pt)  // Robertson: a little smaller than the text he introduces
#include "chapters/modern/introduction-incarnation.typ"
]
#counter(footnote).update(0)
// page fit: a chapter ended short, or a note or heading fell badly; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 103%, tracking: 0em)
  #include "chapters/modern/on-the-incarnation.typ"
]
