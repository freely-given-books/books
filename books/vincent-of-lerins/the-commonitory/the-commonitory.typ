// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Vincent of Lérins’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [Commonitorium, cum Phoebadio et Leporio],
  subtitle: [The Commonitory, with Phoebadius and Leporius \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Vincent of Lérins",
  publishing-info: publisher-page(note: [
    Latin text of these editions: _Commonitorium_, R. S. Moxon (Cambridge, 1915); Phoebadius, J.-P. Migne (_Patrologia Latina_ 20, Paris, 1845), corrected from the manuscript as printed by J. Durengues (Agen, 1927); Leporius, J.-P. Migne (_Patrologia Latina_ 31, Paris, 1846); the letter, A. Goldbacher (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 57, Vienna, 1911). Words in _italics_ are Scripture.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
#include "chapters/typ/commonitory.typ"
#counter(footnote).update(0)
#include "chapters/typ/against-the-arians.typ"
#counter(footnote).update(0)
#include "chapters/typ/recantation.typ"
#counter(footnote).update(0)
#include "chapters/typ/letter-about-leporius.typ"
