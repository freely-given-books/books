// Placeholder: the print edition. The words in [brackets] are to be translated;
// what stays commented out is set in English until it is.
#import "@local/fgbooks:0.16.0": *

#show: book.with(
  title: [Placeholder],   // The Crook in the Lot
  // subtitle: [],
  author: "Thomas Boston",
  lang: "xx",
  labels: (
    // contents: [Chapters],
    // foreword: [Foreword],
    // part: number => [PART #number],
  ),
  publishing-info: publisher-page(words: (
    // motto: [Christian classics, freely given.],
    // licence: [This edition is published by Common Weal Press and dedicated to the
    //   public domain under the Creative Commons CC0 1.0 Universal Public Domain
    //   Dedication. You are free to copy, distribute, modify and use it for any
    //   purpose, without asking.],
    // verse: [_Freely you have received; freely give._ — Matthew 10:8],
    // printing: [Printed copies are sold at the cost of printing: no revenue or royalty
    //   is made from them.],
    // downloads: [Free ebooks, PDFs and at-cost printed copies:],
    // contact: [Corrections and questions:],
  )),
)

#include "chapters/to-the-reader.typ"

#include "chapters/part-1.typ"

#include "chapters/part-2.typ"

#include "chapters/part-3.typ"
