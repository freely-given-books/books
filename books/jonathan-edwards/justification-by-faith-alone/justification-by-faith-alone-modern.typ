// The Modern English edition (MODERN-ENGLISH-RULES.md): the same volume as justification-by-faith-alone.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/part_running_heads.typ": part-running-heads

// Edwards's five discourses of 1738, in the order of the print, each after a part page; his preface before them.
#show: book.with(
  title: [Justification by Faith Alone, and Other~Discourses],
  subtitle: [Discourses on Various Important Subjects, Closely Concerning the Great Matter of the Soul’s Eternal~Salvation \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the first printing (Boston: S. Kneeland and T. Green, 1738; Evans-TCP N03467), in modern English.
  ]),
  preface: [
    #align(center + horizon)[
      #block(width: 85%)[
        #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
      ]
    ]
  ],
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
#include "chapters/modern/preface.typ"

= Justification by Faith Alone

#metadata[The Text and the Doctrine] <short>
// page fit: its last line would stand alone on a page
#[
  #set text(tracking: -0.005em)
  #include "chapters/modern/justification-1.typ"
]
#metadata[I. The Meaning of the Doctrine] <short>
#include "chapters/modern/justification-2.typ"
#metadata[II. The Evidence of Its Truth] <short>
#include "chapters/modern/justification-3.typ"
#metadata[III. How Evangelical Obedience Is Involved in It] <short>
#include "chapters/modern/justification-4.typ"
#metadata[IV. Objections Answered] <short>
#include "chapters/modern/justification-5.typ"
#metadata[V. The Importance of the Doctrine] <short>
#include "chapters/modern/justification-6.typ"

= Pressing into the Kingdom of God

#metadata[The Text and the Doctrine] <short>
#include "chapters/modern/pressing-1.typ"
#metadata[The Application] <short>
#include "chapters/modern/pressing-2.typ"

= Ruth’s Resolution

#metadata[The Text and the Doctrine] <short>
#include "chapters/modern/ruth-1.typ"
#metadata[The Application] <short>
#include "chapters/modern/ruth-2.typ"

= The Justice of God in the Damnation of Sinners

#metadata[The Text and the Doctrine] <short>
#include "chapters/modern/justice-1.typ"
#metadata[The Application] <short>
#include "chapters/modern/justice-2.typ"

= The Excellency of Christ

#metadata[The Text and the Doctrine] <short>
#include "chapters/modern/excellency-1.typ"
#metadata[The Application] <short>
#include "chapters/modern/excellency-2.typ"
