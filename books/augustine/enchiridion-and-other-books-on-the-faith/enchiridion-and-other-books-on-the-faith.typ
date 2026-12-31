// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [Enchiridion et Alii Libri de Fide],
  subtitle: [The Enchiridion and Other Books on the Faith \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin texts: the _Enchiridion_ from J. G. Krabinger’s critical edition (Tübingen, 1861); _The Profit of Believing_ and _On Faith and the Creed_ from J. Zycha’s (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 25, 1 and 41, Vienna, 1891 and 1900); the other three from the Benedictines of Saint-Maur, as reprinted in Migne’s _Patrologia Latina_, volume 40 (Paris, 1845). Augustine’s own notes on the books are from his _Retractations_ (P. Knöll, Vienna, 1902). Words in _italics_ are Scripture.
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
#include "chapters/typ/enchiridion.typ"
#counter(footnote).update(0)
#include "chapters/typ/retractations-2.typ"
#counter(footnote).update(0)
#include "chapters/typ/catechizing-beginners.typ"
#counter(footnote).update(0)
#include "chapters/typ/retractations-3.typ"
#counter(footnote).update(0)
#include "chapters/typ/faith-and-the-creed.typ"
#counter(footnote).update(0)
#include "chapters/typ/things-unseen.typ"
#counter(footnote).update(0)
#include "chapters/typ/retractations-5.typ"
#counter(footnote).update(0)
#include "chapters/typ/profit-of-believing.typ"
#counter(footnote).update(0)
#include "chapters/typ/sermon-on-the-creed.typ"
