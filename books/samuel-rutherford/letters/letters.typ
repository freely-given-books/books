#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [Letters],
  author: "Samuel Rutherford",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    Set from the 1664 printing of Joshua Redivivus (EEBO-TCP A57970), the Third Part of the 1675
    edition (our own transcription), and Andrew A. Bonar's Edinburgh edition of 1863, with the
    spelling modernized.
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
// the chapters by index)
#metadata[To the Christian Reader] <short>
#include "chapters/typ/preface.typ"
#metadata[Ad Lectorem in Epistolas] <short>
#include "chapters/typ/ad-lectorem.typ"
#metadata[Letters I–XV] <short>
#include "chapters/typ/letters-01.typ"
#metadata[Letters XVI–XXVIII] <short>
#include "chapters/typ/letters-02.typ"
#metadata[Letters XXIX–XLVII] <short>
#include "chapters/typ/letters-03.typ"
#metadata[Letters XLVIII–LXVIII] <short>
#include "chapters/typ/letters-04.typ"
#metadata[Letters LXIX–LXXXIV] <short>
#include "chapters/typ/letters-05.typ"
#metadata[Letters LXXXV–C] <short>
#include "chapters/typ/letters-06.typ"
#metadata[Letters CI–CXX] <short>
#include "chapters/typ/letters-07.typ"
#metadata[Letters CXXI–CXLVI] <short>
#include "chapters/typ/letters-08.typ"
#metadata[Letters CXLVII–CLXIV] <short>
#include "chapters/typ/letters-09.typ"
#metadata[Letters CLXV–CLXXVI] <short>
#include "chapters/typ/letters-10.typ"
#metadata[Letters CLXXVII–CLXXXIV] <short>
#include "chapters/typ/letters-11.typ"
#metadata[Letters CLXXXV–CXCVIII] <short>
#include "chapters/typ/letters-12.typ"
#metadata[Letters CXCIX–CCXIII] <short>
#include "chapters/typ/letters-13.typ"
#metadata[Letters CCXIV–CCXXVI] <short>
#include "chapters/typ/letters-14.typ"
#metadata[Letters CCXXVII–CCXXXIX] <short>
#include "chapters/typ/letters-15.typ"
#metadata[Letters CCXL–CCLVII] <short>
#include "chapters/typ/letters-16.typ"
#metadata[Letters CCLVIII–CCLXXV] <short>
#include "chapters/typ/letters-17.typ"
#metadata[Letters CCLXXVI–CCLXXXV] <short>
#include "chapters/typ/letters-18.typ"
#metadata[Letters CCLXXXVI–CCXCII] <short>
#include "chapters/typ/letters-19.typ"
#metadata[Letters CCXCIII–CCCVII] <short>
#include "chapters/typ/letters-20.typ"
#metadata[Letters CCCVIII–CCCXXV] <short>
#include "chapters/typ/letters-21.typ"
#metadata[Letters CCCXXVI–CCCXLII] <short>
#include "chapters/typ/letters-22.typ"
#metadata[Letters CCCXLIII–CCCLXV] <short>
#include "chapters/typ/letters-23.typ"
