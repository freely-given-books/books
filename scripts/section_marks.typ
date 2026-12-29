// Section marks: the numbers a print sets in its margin ("§. 5"), drawn small in the outer margin
// beside the first line of their paragraph (the editor's choice, 2026-12-28, for Owen's Communion
// with God, D-140). The chapters keep each as `#metadata("5")<secmark>` at the head of its
// paragraph (colophon, sources.sections): no text of the author's, so nothing else sees it. The
// ebook sets the same before the paragraph's words (ebook-override.css .secmark).
//
// Use: `#import "../../../scripts/section_marks.typ": section-marks` and, after the book's
// `#show: book.with(...)`, `#show: section-marks.with(outside: 0.75in)` (the page's outside margin).

#let section-marks(outside: 0.75in, gap: 7pt, size: 7.5pt, doc) = {
  show <secmark>: it => context {
    let mark = text(size: size, style: "normal", weight: "regular", fill: luma(60), "§\u{202F}" + it.value)
    let w = measure(mark).width
    let edge = if calc.odd(here().page()) { page.width - outside + gap } else { outside - gap - w }
    box(width: 0pt, height: 0pt, place(bottom + left, dx: edge - here().position().x, box(width: w, mark)))
  }
  doc
}
