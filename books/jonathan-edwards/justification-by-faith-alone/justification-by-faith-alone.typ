#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/part_running_heads.typ": part-running-heads

// Edwards's five discourses of 1738, in the order of the print, each after a part page; his preface before them.
#show: book.with(
  title: [Justification by Faith Alone, and Other~Discourses],
  subtitle: [Discourses on Various Important Subjects, Nearly Concerning the Great Affair of the Soul’s Eternal~Salvation],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the first printing (Boston: S. Kneeland and T. Green, 1738; Evans-TCP N03467), with the spelling modernized.
  ]),
  // 6x9 at 10.5pt, as Religious Affections
  page-width: 6in,
  page-height: 9in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks
// left-hand running head: the discourse (the volume, in the preface, which follows the contents); right-hand: its division
#show: part-running-heads.with(names: ("Chapters": [Justification by Faith Alone, and Other Discourses]))
// the announced heads carry their own numerals: no bullets
#set list(marker: [], indent: 1em)
// a note is kept whole on its marker's page; only the long one from Locke (II. The Evidence of Its Truth) may run on,
// or its marker's line goes over with it and leaves half a page empty
#set text(costs: (orphan: 0%))
#show footnote.entry: it => block(breakable: repr(it.note.body).len() > 4000, it)
#show heading.where(level: 2): it => { show text: set text(hyphenate: false); it }

// "1 Cor", "v. 12", "i. e." and the like are not parted at the end of a line
#show regex("\b[123] (Sam|Kgs|Chr|Cor|Thess|Tim|Pet|John|Peter|Samuel|Kings|Chronicles|Corinthians|Thessalonians|Timothy)\b"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(v|vv|ch|chap|p|Mr|Mrs|Dr)\. [\dA-Z]"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(i\. e|e\. g)\."): it => it.text.replace(" ", "\u{a0}")

#metadata[The Preface] <short>
#include "chapters/typ/preface.typ"

= Justification by Faith Alone

#metadata[The Text and the Doctrine] <short>
#include "chapters/typ/justification-1.typ"
#metadata[I. The Meaning of the Doctrine] <short>
#include "chapters/typ/justification-2.typ"
#metadata[II. The Evidence of Its Truth] <short>
// as in Ruth's Resolution below: it would end on two lines
#[
  #set text(spacing: 102%)
  #include "chapters/typ/justification-3.typ"
]
#metadata[III. How Evangelical Obedience Is Concerned in It] <short>
#include "chapters/typ/justification-4.typ"
#metadata[IV. Objections Answered] <short>
#include "chapters/typ/justification-5.typ"
#metadata[V. The Importance of the Doctrine] <short>
#include "chapters/typ/justification-6.typ"

= Pressing into the Kingdom of God

#metadata[The Text and the Doctrine] <short>
#include "chapters/typ/pressing-1.typ"
#metadata[The Application] <short>
#include "chapters/typ/pressing-2.typ"

= Ruth’s Resolution

#metadata[The Text and the Doctrine] <short>
#include "chapters/typ/ruth-1.typ"
#metadata[The Application] <short>
// its last lines would stand alone on the last page: its spacing opened a little (page-fit skill)
#[
  #set text(spacing: 104%)
  #include "chapters/typ/ruth-2.typ"
]

= The Justice of God in the Damnation of Sinners

#metadata[The Text and the Doctrine] <short>
#include "chapters/typ/justice-1.typ"
#metadata[The Application] <short>
#include "chapters/typ/justice-2.typ"

= The Excellency of Christ

#metadata[The Text and the Doctrine] <short>
#include "chapters/typ/excellency-1.typ"
#metadata[The Application] <short>
#include "chapters/typ/excellency-2.typ"
