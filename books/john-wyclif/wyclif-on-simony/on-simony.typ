// The Classic of a translated book (EDITION-RULES.md section 8): Wyclif's Latin, from the Wyclif
// Society's edition (1898). Not printed for sale: the site and a PDF download only. Each chapter's
// headings are the 1898 editors' English side-notes, set small, as the margin notes they were.
#import "@local/fgbooks:0.14.0": *

#show: book.with(
  title: [Tractatus de Simonia],
  subtitle: [On Simony \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "John Wyclif",
  publishing-info: publisher-page(note: [
    The Latin text is that of the Wyclif Society’s edition, _Iohannis Wyclif Tractatus de simonia_, ed. Herzberg-Fränkel and Dziewicki (London, 1898), pp. 1–113, transcribed from the printed page; the headings in each chapter are that edition’s English side-notes. The English translation is published as a companion volume.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),
)

#set text(lang: "la")
#show heading.where(level: 3): it => block(above: 1.1em, below: 0.5em, sticky: true,
  text(size: 8.5pt, style: "italic", weight: "regular", lang: "en", it.body))

#include "chapters/typ/chapter-1.typ"
#include "chapters/typ/chapter-2.typ"
#include "chapters/typ/chapter-3.typ"
#include "chapters/typ/chapter-4.typ"
#include "chapters/typ/chapter-5.typ"
#include "chapters/typ/chapter-6.typ"
#include "chapters/typ/chapter-7.typ"
#include "chapters/typ/chapter-8.typ"
