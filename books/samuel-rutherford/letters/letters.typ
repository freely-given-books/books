#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [Letters],
  author: "Samuel Rutherford",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    Set from the 1664 printing of Joshua Redivivus (EEBO-TCP A57970), with the spelling modernized.
  ]),
  // 6x9 for now (the format card, one 6x9 volume or two, is open): change the trim here
  page-width: 6in,
  page-height: 9in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1.125in),
)

// a note kept whole on its page (as Lex, Rex)
#show footnote.entry: it => block(breakable: false, it)

// contents and running-head labels, one per chapter file in order (the template pairs them with
// the chapters by index); each Part has its own heading page
#metadata[To the Christian Reader] <short>
#include "chapters/typ/preface.typ"
#metadata[Ad Lectorem in Epistolas] <short>
#include "chapters/typ/ad-lectorem.typ"

= Part One
#metadata[Part I: Letters 1–9] <short>
#include "chapters/typ/part-1/letters-01.typ"
#metadata[Part I: Letters 10–26] <short>
#include "chapters/typ/part-1/letters-02.typ"
#metadata[Part I: Letters 27–38] <short>
#include "chapters/typ/part-1/letters-03.typ"
#metadata[Part I: Letters 39–51] <short>
#include "chapters/typ/part-1/letters-04.typ"
#metadata[Part I: Letters 52–67] <short>
#include "chapters/typ/part-1/letters-05.typ"
#metadata[Part I: Letters 68–87] <short>
#include "chapters/typ/part-1/letters-06.typ"
#metadata[Part I: Letters 88–105] <short>
#include "chapters/typ/part-1/letters-07.typ"
#metadata[Part I: Letters 106–122] <short>
#include "chapters/typ/part-1/letters-08.typ"
#metadata[Part I: Letters 123–135] <short>
#include "chapters/typ/part-1/letters-09.typ"
#metadata[Part I: Letters 136–147] <short>
#include "chapters/typ/part-1/letters-10.typ"
#metadata[Part I: Letters 148–165] <short>
#include "chapters/typ/part-1/letters-11.typ"
#metadata[Part I: Letters 166–182] <short>
#include "chapters/typ/part-1/letters-12.typ"
#metadata[Part I: Letters 183–198] <short>
#include "chapters/typ/part-1/letters-13.typ"
#metadata[Part I: Letters 199–215] <short>
#include "chapters/typ/part-1/letters-14.typ"

= Part Two
#metadata[Part II: Letters 1–10] <short>
#include "chapters/typ/part-2/letters-01.typ"
#metadata[Part II: Letters 11–26] <short>
#include "chapters/typ/part-2/letters-02.typ"
#metadata[Part II: Letters 27–33] <short>
#include "chapters/typ/part-2/letters-03.typ"
#metadata[Part II: Letters 34–50] <short>
#include "chapters/typ/part-2/letters-04.typ"
#metadata[Part II: Letters 51–71] <short>
#include "chapters/typ/part-2/letters-05.typ"
