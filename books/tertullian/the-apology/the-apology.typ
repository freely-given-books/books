// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Tertullian’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [Apologeticum],
  subtitle: [The Apology \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Tertullian",
  publishing-info: publisher-page(note: [
    Latin text of J.-P. Waltzing’s critical edition (_Tertullien, Apologétique_, Liège and Paris, 1919).
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
#include "chapters/typ/apology.typ"
