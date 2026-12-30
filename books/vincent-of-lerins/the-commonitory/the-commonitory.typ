// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Vincent of Lérins’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [Commonitorium],
  subtitle: [The Commonitory \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Vincent of Lérins",
  publishing-info: publisher-page(note: [
    Latin text of R. S. Moxon’s critical edition (_The Commonitorium of Vincentius of Lerins_, Cambridge, 1915). Words in _italics_ are Scripture.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.5in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
#include "chapters/typ/commonitory.typ"
