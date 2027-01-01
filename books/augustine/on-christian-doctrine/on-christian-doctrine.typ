// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [De Doctrina Christiana],
  subtitle: [On Christian Doctrine \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of the Benedictines of Saint-Maur (Paris, 1680), as reprinted in Migne’s _Patrologia Latina_, volume 34 (Paris, 1845). Augustine’s own note on the work is from his _Retractations_ (P. Knöll, Vienna, 1902). Words in _italics_ are Scripture.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
#include "chapters/typ/retractations.typ"
#counter(footnote).update(0)
#include "chapters/typ/prologue.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-1.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-2.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-3.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-4.typ"
