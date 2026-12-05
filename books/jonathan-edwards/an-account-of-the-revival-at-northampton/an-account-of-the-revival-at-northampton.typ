#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [An Account of the Revival at Northampton, 1740–1742],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [This letter first appeared in Thomas Prince’s _The Christian History_, Nos. 46–48, Boston, January 1744.]),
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

#include "chapters/typ/letter.typ"
