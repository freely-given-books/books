# An edition in another language

How to put one of these books into another language, so that it comes out as a
paperback PDF and an ebook like the English one. Read "The licence" and "Set up" in
[CONTRIBUTING.md](CONTRIBUTING.md) first. You translate text files; the layout,
contents, footnotes and page numbers are made for you.

**You need to know the language well**, well enough to judge every sentence yourself,
and to read the English with ease. The press cannot check a language it does not read:
it relies on you for that. A machine may help you, but it cannot stand in for you.

**Before you start, [open a translation issue](https://github.com/freely-given-books/books/issues/new/choose)**
with the language and the book, so that two people do not do the same one, and so
that we can agree on the Bible you will quote from.

## Start

```sh
./fgb translation new BOOK LANG --title "The title in your language" --translator "Your name"
```

`BOOK` is any part of the book's folder name (`./fgb list`). `LANG` is the language's
[ISO 639 code](https://www.loc.gov/standards/iso639-2/php/code_list.php), in small
letters, the two-letter one if there is one; add a region or script only if it matters
(`xx-YY`). A short book is a good first one.

It follows the **Modern English** edition if the book has one, because that is the
easier English to translate from. `--from classic` takes the author's own wording
instead. Keep the other one beside you: where the Modern is unclear, the Classic is
what the author wrote.

You get a folder, `translations/<lang>/<author>/<book>/`:

| File | What to do with it |
| --- | --- |
| `chapters/*.typ` | the text, still in English: **translate it in place**, paragraph by paragraph |
| `<book>.typ` | the print edition: its title, part titles, running-head titles, and the template's own words |
| `ebook-front.html` | the ebook's front page: translate the words, leave the tags |
| `translation.toml` | settings: your name, the Bible used, the ebook's own words |
| `glossary.md` | yours to add: how you render the author's key words, and why |

It is kept apart from the English book on purpose: nothing you do there can disturb
an English edition that is already signed and printed.

## Translate

- **Nothing left out, nothing added.** Every paragraph, heading and footnote of the
  English has its own in yours, in the same order. No summaries, and no notes or
  introductions of your own; where a note is truly needed, ask in the issue.
- **The author's voice.** Clear, natural language that people read today, not word for
  word and not a retelling.
- **Leave the markup**, translate what is inside it: `#emph[...]` is italics,
  `#footnote[...]` a note, `#smallcaps[...]` small capitals, `== ` a chapter title,
  `#pad(...)` a paragraph set in. A backslash before a sign (`1\.`) keeps it from being
  read as markup.
- **`you#super[+]`** marks a plural "you" in the Modern English, because English no
  longer shows it. If your language has a plural "you", use it and drop the mark, and
  drop the sentence about it on the front page.
- **Scripture.** Take quotations from one Bible in your language whose text is in the
  public domain or CC0, and name it in `translation.toml` (`scripture`). There are no
  exceptions: not a Bible free only for some uses, nor one under CC BY or CC BY-SA. If there is
  none you can use, translate the verses yourself from the English of the book, and say
  so there. Where the author's argument rests on a wording that
  Bible does not have, translate his wording. Write the names of the books and the
  references as Bibles in your language do.
- **Greek, Hebrew and Latin** stay as they are, with the English rendering beside them
  translated.
- **Do not copy an existing translation** of the book that is still in copyright, not
  even in part.
- **Quotation marks:** type the ones your language uses.

In `<book>.typ` and `translation.toml` the template's own words ("Chapters",
"Contents", the publisher's page) are there as comments: take out the `//` or `#` and
translate them. What you leave stays English. `lang` there gives the right
hyphenation and small capitals. For a script that Libertinus Serif does not have (it has Latin,
Greek, Cyrillic and Hebrew), give `font: "..."` a freely licensed typeface, both to
`book.with(...)` and to `publisher-page(...)`, and say so in the pull request.

## Check and build

```sh
./fgb translation                 # every translation, and how far each one is
./fgb translation check NAME      # what is still English; what is missing
./fgb translation build NAME      # the PDF and ebook, in dist/translations/
```

`check` fails if a paragraph, heading or footnote is missing or one too many. What is still
English it only lists, so you can open a pull request with the first chapters done
and go on from there. A paragraph that is the same in both languages (a Latin quotation)
stays on that list; that is fine.

`build` warns about the inside margin and about pages that end badly. Leave those
until the text is finished; we help with them, and the cover is ours to make.

## When the English changes

Corrections go on being made to the English. `check` names the chapters that
have changed since you translated them and the `git diff` that shows how. Bring the change in, then
record it:

```sh
./fgb translation follow NAME [CHAPTER.typ ...]
```

## Before it is published

Read the whole of it once more against the English. A second reader who knows the
language is a great help, if you can find one. Say in the pull request who has read it,
and how the translation was made, the use of a machine or AI included. The editor decides when it is ready. A translation is built and checked here, but
publishing one (sign-off, the website, the paperback) is not set up yet; we will do
that with the first one that is finished.

Not possible yet: books in several volumes, and the paperbacks that put several books
together. `new` says so if you pick one.
