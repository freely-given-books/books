// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [De Gratia Dei: Volumen 1],
  subtitle: [Writings on Grace, Volume One \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of the critical editions of C. F. Urba and J. Zycha (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 60, Vienna, 1913, and 42, Vienna, 1902). Augustine’s own notes on the books are from his _Retractations_ (P. Knöll, Vienna, 1902). Words in _italics_ are Scripture.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/retractations-1.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/spirit-and-letter.typ"
#counter(footnote).update(0)
#include "chapters/typ/retractations-2.typ"
#counter(footnote).update(0)
#include "chapters/typ/nature-and-grace.typ"
#counter(footnote).update(0)
#include "chapters/typ/perfection.typ"
