#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [A Day of Sacred Rest],
  subtitle: [Exercitations Concerning the Name, Original, Nature, Use and Continuance of a Day of Sacred Rest],
  author: "John Owen",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    Set from the London printing of 1671 (EEBO-TCP A53694), with the spelling modernized.
  ]),
  // 5.5x8.5 at 10.5pt (the editor 2026-12-08: "Let's have today's books be 5.5x8.5"); the inside
  // margin by page count (Lulu: 1in for 151-400 pages, 1.125in for 401-600): set from the built
  // page count
  page-width: 5.5in,
  page-height: 8.5in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1.125in),
)

// Orphans not allowed, a note kept whole on its page (as Shepard and Gouge).
#set text(costs: (orphan: 100%))
#show footnote.entry: it => block(breakable: false, it)
// the outline: every level full width, each numbered point marked by its level (D-018;
// scripts/outline_marks.typ: 1. (1.) [1.] before Owen's First, Secondly)
#show: outline-marks

// contents and running-head labels, one per chapter in order (the template pairs them with the
// chapters by index)
#metadata[To the Reader] <short>
#include "chapters/typ/to-the-reader.typ"
#metadata[The First Exercitation] <short>
#include "chapters/typ/exercitation-1.typ"
#metadata[The Original of the Sabbath] <short>
#include "chapters/typ/exercitation-2.typ"
#metadata[Causes of the Sabbath] <short>
#include "chapters/typ/exercitation-3.typ"
#metadata[The Judaical Sabbath] <short>
#include "chapters/typ/exercitation-4.typ"
#metadata[The Lord's Day] <short>
#include "chapters/typ/exercitation-5.typ"
#metadata[The Lord's Day: Practical Directions] <short>
#include "chapters/typ/exercitation-6.typ"
