// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as an-account-of-the-revival-at-northampton.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [An Account of the Revival at Northampton, 1740–1742],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [This letter first appeared in Thomas Prince’s _The Christian History_ (Boston, 1744).]),
  preface: [
    #align(center)[
      #text()[
        Written at Northampton, December 12, 1743, to the Rev. Thomas Prince
      ]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.5in),   // Lulu: under 60 pages
  show-outline: false
)

// the closing dateline gets room above it (layout only: the chapter file stays as the TEI gives it)
#[#show "Northampton, December 12, 1743.": it => { v(0.6em); it }
#include "chapters/modern/letter.typ"]
