// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [De Gratia Dei: Volumen 2],
  subtitle: [Writings on Grace, Volume Two \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of the critical edition of C. F. Urba and J. Zycha (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 60, Vienna, 1913). Augustine’s own notes on them are from his _Retractations_ (P. Knöll, Vienna, 1902). Words in _italics_ are Scripture.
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
#include "chapters/typ/soul-and-its-origin-1.typ"
#counter(footnote).update(0)
#include "chapters/typ/soul-and-its-origin-2.typ"
#counter(footnote).update(0)
#include "chapters/typ/soul-and-its-origin-3.typ"
#counter(footnote).update(0)
#include "chapters/typ/soul-and-its-origin-4.typ"
#counter(footnote).update(0)
#include "chapters/typ/retractations-2.typ"
#counter(footnote).update(0)
#include "chapters/typ/two-letters-1.typ"
#counter(footnote).update(0)
#include "chapters/typ/two-letters-2.typ"
#counter(footnote).update(0)
#include "chapters/typ/two-letters-3.typ"
#counter(footnote).update(0)
#include "chapters/typ/two-letters-4.typ"
