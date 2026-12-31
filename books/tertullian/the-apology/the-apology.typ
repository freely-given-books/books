// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Tertullian’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [Apologeticum et Alia Opuscula],
  subtitle: [The Apology and Other Writings \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Tertullian",
  publishing-info: publisher-page(note: [
    Latin text of the critical editions: _Apologeticum_, J.-P. Waltzing (Liège and Paris, 1919); _De testimonio animae_, A. Reifferscheid and G. Wissowa (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 20, Vienna, 1890); _Ad Scapulam_, F. Oehler (Leipzig, 1853).
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
#include "chapters/typ/apology.typ"
#counter(footnote).update(0)
// page fit: the chapter would end on two lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.012em)
  #include "chapters/typ/testimony.typ"
]
#counter(footnote).update(0)
#include "chapters/typ/scapula.typ"
