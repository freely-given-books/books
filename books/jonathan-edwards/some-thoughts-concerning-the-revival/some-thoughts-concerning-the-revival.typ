#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

// Edwards's treatise of 1742 on the revival: his preface and the five parts.
#show: book.with(
  title: [Some Thoughts Concerning the Present Revival of Religion in New~England],
  subtitle: [And the Way in Which It Ought to Be Acknowledged and~Promoted],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the first printing (Boston: S. Kneeland and T. Green, 1742; Evans-TCP N04004), with the spelling modernized.
  ]),
  // 6x9 at 10.5pt, as Religious Affections
  page-width: 6in,
  page-height: 9in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks
// a note is kept whole on its marker's page
#set text(costs: (orphan: 0%))
#show footnote.entry: it => block(breakable: false, it)
// the part titles are the 1742 printing's own, whole sentences: set smaller than a short title
#show heading.where(level: 2): it => { show text: set text(size: 15pt, hyphenate: false); it }

// "1 Cor", "v. 12", "i. e." and the like are not parted at the end of a line
#show regex("\b[123] (Sam|Kgs|Chr|Cor|Thess|Tim|Pet|John|Peter|Samuel|Kings|Chronicles|Corinthians|Thessalonians|Timothy)\b"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(v|vv|ch|chap|p|Mr|Mrs|Dr)\. [\dA-Z]"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(i\. e|e\. g)\."): it => it.text.replace(" ", "\u{a0}")

#metadata[The Preface] <short>
#include "chapters/typ/preface.typ"
#metadata[I. A Glorious Work of God] <short>
#include "chapters/typ/part-1.typ"
#metadata[II. The Obligation to Promote This Work] <short>
// its last lines would stand alone on the last page: its spacing opened a little (page-fit skill)
#[
  #set text(spacing: 103%)
  #include "chapters/typ/part-2.typ"
]
#metadata[III. Its Promoters Injuriously Blamed] <short>
#include "chapters/typ/part-3.typ"
#metadata[IV. What Is to Be Corrected or Avoided] <short>
#include "chapters/typ/part-4.typ"
#metadata[V. What Ought to Be Done to Promote It] <short>
#include "chapters/typ/part-5.typ"
