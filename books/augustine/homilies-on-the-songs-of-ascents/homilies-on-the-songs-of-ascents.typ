// The Classic of a translated book (EDITION-RULES.md section 8, D-141): Augustine's Latin in the Benedictine text.
// Not printed for sale: the site and a PDF download only.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [Enarrationes in Cantica Graduum],
  subtitle: [In Psalmos CXIX–CXXXIII \ #v(0.6em) Homilies on the Songs of Ascents \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[LATIN ORIGINAL]],
  author: "Augustine",
  publishing-info: publisher-page(note: [
    Latin text of the Benedictines of Saint-Maur (Paris, 1681), as reprinted in Migne’s _Patrologia Latina_, vol. 37 (Paris, 1845), corrected from the edition of 1681. The notes are those editors’.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),
)

#set text(lang: "la")

#include "chapters/typ/psalm-120.typ"
#include "chapters/typ/psalm-121.typ"
#include "chapters/typ/psalm-122.typ"
#include "chapters/typ/psalm-123.typ"
#include "chapters/typ/psalm-124.typ"
#include "chapters/typ/psalm-125.typ"
#include "chapters/typ/psalm-126.typ"
#include "chapters/typ/psalm-127.typ"
#include "chapters/typ/psalm-128.typ"
#include "chapters/typ/psalm-129.typ"
#include "chapters/typ/psalm-130.typ"
#include "chapters/typ/psalm-131.typ"
#include "chapters/typ/psalm-132.typ"
#include "chapters/typ/psalm-133.typ"
#include "chapters/typ/psalm-134.typ"
