// What the print file sets up for its notes.

// Where each note is set, for the release's check (colophon's note_faults, NOTE_PAGES in
// source/editorial.py): the notes are numbered afresh in each book, so the check cannot follow
// their numbers. The page of each note's marker, and the pages it begins and ends on
#let note-pages(doc) = {
  show footnote: it => it + [#metadata(none)<note-mark>]
  // an entry as Typst sets it, with the two marks
  show footnote.entry: it => {
    let loc = it.note.location()
    h(it.indent) + link(loc, super(numbering(it.note.numbering, ..counter(footnote).at(loc))))
    h(0.05em, weak: true) + [#metadata(none)<note-start>] + it.note.body + [#metadata(none)<note-end>]
  }
  doc
  context {
    let at(l) = query(l).map(m => m.location().page())
    [#metadata(at(<note-mark>).zip(at(<note-start>), at(<note-end>)))<note-pages>]
  }
}
