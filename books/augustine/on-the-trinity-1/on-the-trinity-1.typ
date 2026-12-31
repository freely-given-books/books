// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [De Trinitate: Libri I–VIII],
  subtitle: [On the Trinity, Volume One \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of the Benedictines of Saint-Maur (Paris, 1688), as reprinted in Migne’s _Patrologia Latina_, volume 42 (Paris, 1845; printing of 1886, corrected from the first). Words in _italics_ are Scripture. Augustine’s own note on the work is from his _Retractations_ (P. Knöll, Vienna, 1902).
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
#include "chapters/typ/letter-to-aurelius.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-01.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-02.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-03.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-04.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-05.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-06.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-07.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-08.typ"
