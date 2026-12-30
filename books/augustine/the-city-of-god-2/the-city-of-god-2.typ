// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [De Civitate Dei: Libri VI–X],
  subtitle: [The City of God, Volume Two \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of the critical edition of Bernhard Dombart (Leipzig, third edition, 1905 and 1908). Words in _italics_ are Scripture.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)
#import "style.typ": note-pages
#show: note-pages
// verse set apart: a little smaller, so that its lines keep to one line each
#show quote.where(block: true): set text(size: 0.92em)
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
#include "chapters/typ/book-06.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-07.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-08.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-09.typ"
#counter(footnote).update(0)
#include "chapters/typ/book-10.typ"
