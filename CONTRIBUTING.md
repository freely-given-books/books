# Contributing

Thank you for helping. Corrections, new books and editions in other languages are
all welcome, from anyone. For a translation, read [TRANSLATING.md](TRANSLATING.md)
after "Set up" below.

Every book here is **Typst**. Books in other formats (an ebook, a PDF, a Word
document) belong to the [website project](https://books.freely.giving) instead.

Not at home with git? [Open an issue](https://github.com/freely-given-books/books/issues/new/choose)
and say what you found, or write to books@commonwealpress.org.

## The licence

Everything here is dedicated to the public domain under [CC0 1.0](LICENSE), and what
you contribute is too: by opening a pull request you say that the work is yours to
give and that you give it under CC0. Please do not bring in text that is under
copyright, or under a licence with conditions (CC BY, CC BY-SA): a modern editor's
notes, a published translation, most modern Bibles. There are no
exceptions. If you are not sure about a source, ask in an issue first.

## Set up

You need git, [uv](https://docs.astral.sh/uv/) and [Typst](https://typst.app)
(the version in `.github/workflows/translations.yml`).
[epubcheck](https://www.w3.org/publishing/epubcheck/) (with Java) and poppler's
`pdfinfo` and `pdftotext` are used by the builds.

1. Fork the repository on GitHub. For texts and translations that is the only fork
   you need: the tools come with it as submodules.
2. Clone your fork, with the submodules, and keep the original as `upstream`:

   ```sh
   git clone --recursive https://github.com/YOUR-NAME/books.git
   cd books
   git remote add upstream https://github.com/freely-given-books/books.git
   ./fgb list            # the first run sets up the tools
   ```

3. Work on a branch, not on `main`: `git switch -c my-change`.
4. To take in what has changed here since:

   ```sh
   git fetch upstream && git merge upstream/main
   git submodule update --init
   git -C typst/fgbooks-typst fetch --tags
   ```

## How a book is made

Most books are built from an early printed source (an EEBO-TCP
transcription or a CCEL text) by **colophon**, the pipeline in the
`colophon/` submodule. Each book folder, `books/<author>/<book>/`, holds:

| Path | What it is |
| --- | --- |
| `chapters/typ/*.typ` | the edition's text, one file per chapter: **edit here** |
| `<book>.typ`, `cover.typ` | the print edition and its cover (they import the `@local/fgbooks` template) |
| `source/<ID>.tcp.xml`, `source/<work>.thml.xml` | the source, untouched: never edit it |
| `source/<book>.tei.xml` | the master: the source plus every editorial decision, written by `./fgb sync` |
| `source/editorial.py` | the book's settings |
| `README.md` | where the text comes from and what this edition does with it |

`./fgb list` names the books on the pipeline. The 1689 Confession is
plain Typst outside it; edit its `.typ` files directly.

## Fixing the text

1. Find the place: `./fgb find BOOK WORD` shows where a word is, as printed
   and as the edition reads it; `./fgb page BOOK --open` sets the printed
   text and the edition side by side.
2. Edit `chapters/typ`. Text, italics (`_..._`, `#emph[...]`), footnotes,
   `#quote[...]` and headings are all kept. Layout commands
   (`#linebreak()`, `#pagebreak()`, `#v(...)`, `#par(...)`) are not: they do
   not belong in `chapters/typ`.
3. `./fgb sync BOOK` folds your edit into the TEI as an editor decision and
   shows what changed. Commit both `chapters/typ` and the TEI.
4. `./fgb check BOOK` must pass: `chapters/typ` has to be exactly what the
   TEI gives back, so the print book and the ebook cannot drift apart.
5. Open a pull request saying what you changed and why (the page, the
   witness you checked against); the pull request template gives the
   headings. How a book moves from intake to release is in `PROCESS.md`.

Keep the old words: *hath*, *-eth*, *'tis*, *shew* and the like are the
author's, not mistakes. A book that has been signed off (see
[Finished books](README.md#finished-books)) goes back to not finished when its folder
changes, until the editor signs it off again; that is expected.

## A new book

Open an issue first with the title and the source you have in mind
(an EEBO-TCP `A#####` number, a CCEL link). The steps are in
`CLAUDE.md` and `.claude/skills/eebo-tcp-book/SKILL.md`; colophon's own
notes are in `colophon/CLAUDE.md`.

## Your pull request

Push your branch to your fork and open a pull request against `main` here. Fill in
the short part at the top of the form and delete the rest. The checks run by
themselves (the first time, once we have let them). One pull request per
book, or per few chapters of a long translation, is easier to read than one large one.

Some steps are the press's alone, whatever `CLAUDE.md` and `PROCESS.md` say of them:
merging, signing a book off, releasing it, the Lulu listings and the task board. If
you work with an AI agent, tell it so, and tell us in the pull request what it did.

## Changes to the tools

[colophon](https://github.com/freely-given-books/colophon) (the pipeline) and
[fgbooks-typst](https://github.com/freely-given-books/fgbooks-typst) (the Typst
templates) are submodules with their own repositories and their own `CONTRIBUTING.md`.
This repository pins each to a release tag, so a change there comes first, is
released, and is then pinned here. Fork them only if you mean to change them.
