// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as a-faithful-narrative-of-the-surprising-work-of-god.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [A Faithful Narrative of the Surprising Work of God],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [The text is the third edition (Boston: S. Kneeland and T. Green, 1738).]),
  preface: [
    #align(center)[
      #text()[
        In the conversion of many hundred souls in Northampton, and the neighbouring towns and villages of the county of Hampshire, in the province of the Massachusetts-Bay in New England

        #v(0.6em)
        In a letter to the Rev. Dr. Benjamin Colman of Boston, written by the Rev. Mr. Edwards, minister of Northampton, November 6, 1736

        #v(0.6em)
        Published with a large preface by the Rev. Dr. Watts and Dr. Guyse of London, a shorter by some of the ministers of Boston, and an attestation from some of the ministers of Hampshire
      ]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
  show-outline: false
)

// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  // the preface's centred one-line datelines get room above and below (layout only: the chapter file stays as the TEI gives it)
  #[#show align: it => if it.alignment == center { v(0.6em); it; v(0.6em) } else { it }
  #include "chapters/modern/preface-watts-guyse.typ"]
]
#include "chapters/modern/preface-boston-ministers.typ"
#include "chapters/modern/attestation.typ"
#include "chapters/modern/narrative.typ"
