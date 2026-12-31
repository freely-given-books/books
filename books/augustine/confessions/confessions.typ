// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine's Latin in Knoell's text.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [Confessionum Libri Tredecim],
  subtitle: [Confessions \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of P. Knöll’s critical edition (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 33, Vienna, 1896), corrected in some places by the other manuscripts he reports. Words in _italics_ are Scripture.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#include "chapters/typ/book-1.typ"
#include "chapters/typ/book-2.typ"
#include "chapters/typ/book-3.typ"
#include "chapters/typ/book-4.typ"
#include "chapters/typ/book-5.typ"
#include "chapters/typ/book-6.typ"
#include "chapters/typ/book-7.typ"
#include "chapters/typ/book-8.typ"
#include "chapters/typ/book-9.typ"
#include "chapters/typ/book-10.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/book-11.typ"
]
#include "chapters/typ/book-12.typ"
#include "chapters/typ/book-13.typ"
