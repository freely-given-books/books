// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine's Latin in the Benedictine text.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [In Epistolam Joannis ad Parthos],
  subtitle: [Tractatus Decem \ #v(0.6em) Homilies on First John \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of the Benedictines of Saint-Maur (Paris, 1680), as reprinted in Migne’s _Patrologia Latina_, vol. 35 (Paris, 1845), corrected from the edition of 1680. The notes are those editors’.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)

#set text(lang: "la")

#include "chapters/typ/homily-0.typ"
#include "chapters/typ/homily-1.typ"
#include "chapters/typ/homily-2.typ"
#include "chapters/typ/homily-3.typ"
#include "chapters/typ/homily-4.typ"
#include "chapters/typ/homily-5.typ"
#include "chapters/typ/homily-6.typ"
#include "chapters/typ/homily-7.typ"
#include "chapters/typ/homily-8.typ"
#include "chapters/typ/homily-9.typ"
#include "chapters/typ/homily-10.typ"
