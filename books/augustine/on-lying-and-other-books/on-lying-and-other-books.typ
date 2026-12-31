// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [De Mendacio et Alia Opuscula],
  subtitle: [On Lying and Other Books on the Christian Life \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of the critical edition of J. Zycha (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 41, Vienna, 1900). Augustine’s own notes on four of them are from his _Retractations_ (P. Knöll, Vienna, 1902). Words in _italics_ are Scripture.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
#include "chapters/typ/retractations-1.typ"
#counter(footnote).update(0)
#include "chapters/typ/on-lying.typ"
#counter(footnote).update(0)
#include "chapters/typ/retractations-2.typ"
#counter(footnote).update(0)
#include "chapters/typ/against-lying.typ"
#counter(footnote).update(0)
#include "chapters/typ/retractations-3.typ"
#counter(footnote).update(0)
#include "chapters/typ/work-of-monks.typ"
#counter(footnote).update(0)
#include "chapters/typ/on-patience.typ"
#counter(footnote).update(0)
#include "chapters/typ/retractations-5.typ"
#counter(footnote).update(0)
#include "chapters/typ/care-of-the-dead.typ"
