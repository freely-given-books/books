# Pending edits of locked editions

A **locked** edition (`./fgb release lock BOOK [--modern] --reason TEXT`; `locked` in
`books/publishing.toml`; the editor, 2026-12-10) is printed and takes no edits, ebook included,
until enough fixes have gathered to deserve a reprint. While it is locked, a fix found in it (a
reader's note, a proofread, a rule change) is written here, **not** into its chapters. This folder
is outside the book folders, so adding to it holds no sign-off back.

One file per book, `<author>--<book>.toml` (the book's folder with `/` as `--`), holding both
editions' entries: one found slip is often in the Classic and the Modern alike, and the Modern is
made from the Classic, so they are read and applied together. Each entry says its edition:

```toml
[[edit]]
edition = "classic"            # or "modern"
where = "chapters/typ/chapter-03.typ, paragraph 12"   # or "p. 84" of the printed book
current = "the church lied into the wilderness"
change = "the church fled into the wilderness"
why = "OCR slip, f read as l; 1665 print p. 84"
found = 2026-12-10
source = "a reader's email"    # who or what found it: the editor, a proofread, a reader
```

`./fgb release` counts each locked edition's entries ("locked since 2026-12-10 (3 pending edits)"),
and `./fgb release sign` names the count when it refuses a locked edition.

**At unlock** (the editor judges the list worth a reprint): `./fgb release unlock BOOK [--modern]`,
then every entry for that edition is applied in one PR and deleted from the file (the file goes
when it is empty), the edits checked as their size needs (PROCESS.md stage 11), and the editor
signs a whole version (vN+1) and orders the reprint (a new Lulu revision). The edition may then be
locked again.
