// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Cyprian’s Latin.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [De Catholicae Ecclesiae Unitate et Alii Tractatus],
  subtitle: [The Unity of the Catholic Church and Other Treatises \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Cyprian",
  publishing-info: publisher-page(note: [
    Latin text of Wilhelm Hartel’s critical edition (_Corpus Scriptorum Ecclesiasticorum Latinorum_ 3, part 1, Vienna, 1868). Words in _italics_ are Scripture.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)
#import "style.typ": note-pages
#show: note-pages
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.8em, width: 100%, sticky: true,
  align(center, text(size: 1em, weight: "regular", it.body)))

#counter(footnote).update(0)
#include "chapters/typ/donatus.typ"
#counter(footnote).update(0)
#include "chapters/typ/dress.typ"
#counter(footnote).update(0)
#include "chapters/typ/unity.typ"
#counter(footnote).update(0)
#include "chapters/typ/lapsed.typ"
#counter(footnote).update(0)
#include "chapters/typ/lords-prayer.typ"
#counter(footnote).update(0)
#include "chapters/typ/mortality.typ"
#counter(footnote).update(0)
#include "chapters/typ/fortunatus.typ"
#counter(footnote).update(0)
#include "chapters/typ/demetrianus.typ"
#counter(footnote).update(0)
#include "chapters/typ/works-and-alms.typ"
#counter(footnote).update(0)
#include "chapters/typ/patience.typ"
#counter(footnote).update(0)
// page fit: the last chapter would end on two lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.012em)
  #include "chapters/typ/jealousy.typ"
]
