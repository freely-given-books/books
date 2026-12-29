# Freely Given Books — working notes for early printed sources

How books from early printed sources are prepared in this repo, and what
was learned doing it for William Perkins' *Christian Oeconomie* (1609,
EEBO-TCP `A09377`) and *The Anatomy of Simon Magus* (1700, `A25330`, a
heavily edited edition brought into the pipeline after it was finished).
Read this before starting a new book from the same kind of source.

**`EDITION-RULES.md` holds the press's standing decisions** (the base, the as-printed layer, the
reading edition, typesetting, what still goes to the editor). Follow it without asking; a new
question, once the editor answers it, becomes a rule there. The Modern English edition's rules are
in `MODERN-ENGLISH-RULES.md`; decisions, and what each book still owes, in `decisions.toml`.

**`PROCESS.md` is the book lifecycle**: stages 0-10 from intake to release (11: a printed edition locked until a reprint), who decides at each,
and the exit checklist that must pass before the next stage, plus the flows for editor questions,
rule changes and colophon changes. Every worker brief follows `.claude/skills/BRIEF-TEMPLATE.md`;
every PR body follows `.github/pull_request_template.md` (questions for the editor go on Vikunja
cards, never only in a PR).

**Working in a fork, for someone outside the press?** `CONTRIBUTING.md` and `TRANSLATING.md` are
your guide. The steps here and in `PROCESS.md` that merge, sign, release, or use Vikunja, Nextcloud,
R2 or Lulu are the press's own: leave them out, and end with a pull request.

**Who merges what:** Claude merges its own colophon PRs once checked, tags and publishes the
colophon release, and merges the books "Pin colophon X.Y.Z" PR, without asking (the editor,
2026-11-14 and 2026-11-18). Books PRs are the editor's to merge (2026-11-14), except the release
speed-up PRs (colophon, books, commonwealpress) and the process-docs PRs (PROCESS.md, the
templates, the rule files' wording, `decisions.toml`), which Claude merges once checked
(2026-12-06); a new or changed editorial rule still goes to the editor as a card first.
Pushing to an open PR's branch never needs asking (2026-11-15). Sign-off tags are the editor's
alone.

The tools are **colophon**, the `colophon/` submodule
(github.com/freely-given-books/colophon): its architecture, the TEI
encodings, book settings and the lessons learned building it are in
`colophon/CLAUDE.md`, imported here:

@colophon/CLAUDE.md

## Getting sources

**EEBO-TCP (quod.lib.umich.edu).** The site blocks programmatic access;
don't fight it. Every text is on GitHub as plain TEI:
`git clone --depth 1 https://github.com/textcreationpartnership/<ID>` →
`<ID>.xml`. `<ID>` is the `A#####` in the quod.lib URL. The `1:N` in a
quod.lib URL is the Nth top-level `<div>` across front/body/back.
`<pb n="90" facs="tcp:2719:61"/>` gives the printed page and page image.

**CCEL** (ccel.org; first book: Spurgeon, *All of Grace*). Take the ThML,
not the plain text: `https://www.ccel.org/ccel/<letter>/<author>/<work>.xml`
(e.g. `.../s/spurgeon/grace.xml`), kept untouched as
`source/<work>.thml.xml`; how colophon reads it is in `colophon/CLAUDE.md`.

When the user published a book before from another copy, **CCEL is the
text** (the user's preference): build the machine pass, extract it into
`chapters/typ`, fix only clear CCEL errors there, and compare the old copy
and any other witness (an EEBO-TCP first edition, kept untouched as
`source/<ID>.witness.xml`, which `sources.find` does not pick up) with
`colophon/drift.py` into `source/witness-report.md`, instead of folding
the old copy in as the review.

**Modern witnesses: Monergism and sermonindex.net.** Look on both for every
new book; they are witnesses only, never the text. Kept beside the sources as
`source/*.monergism.*` and `source/*.sermonindex.htm`, git-ignored.
Monergism's pages are behind Cloudflare: read a page through
`https://web.archive.org/web/2024/<page>` and fetch its files through
`https://web.archive.org/web/2025id_/<file url>`. sermonindex.net lists books
at `/books/letter-<x>/` by title (a book can have several copies there); a
book's chapters are `/books/<slug>/<N>`, the text in
`#book-reader-content`. Many of its copies mirror CCEL or Monergism
(including W. H. Gross's modernizations), so measure each against the base
before counting it as a separate witness; say in `SOURCES.md` which is which.

## Commands

Day to day, use `./fgb` at the repo root: it works from any folder, keeps
colophon's environment up to date (uv, `colophon/uv.lock`), and takes a book
by part of its name (or none inside the book):

```sh
./fgb sync gouge          # after editing chapters/typ: fold into the TEI, show changes
./fgb find gouge thorow   # where a word is, as printed, and what was decided
./fgb page gouge --open   # side-by-side page(s)
./fgb changes gouge --open  # before-after.html: the EPUB published before the TEI
                          # next to the one built now (--old REV|FILE.epub, --new FILE.epub)
./fgb check gouge         # verify.py
./fgb check --all         # every book in parallel (after a change to colophon)
./fgb epub gouge          # EPUB + epubcheck (settings: EPUB in editorial.py;
                          # EPUB["volumes"]: one EPUB per volume, as Gouge)
./fgb pdf gouge           # print edition(s) (PRINT in editorial.py)
./fgb build [gouge ...]   # PDFs + covers + checked EPUB into dist/ (git-ignored);
                          # no book = every TEI book; --pdf/--epub, --out DIR
```

Built PDFs and EPUBs of TEI books are not kept in git (the root
`.gitignore` lists each book's folder); `./fgb build` remakes them.

colophon is a submodule: after cloning, `git submodule update --init`. It
is **pinned to colophon's release tags** (`0.2.0`, like the Typst templates'
tags), never to a branch or an untagged commit; the `colophon release`
workflow fails a PR that pins anything else. `./fgb` reports colophon's
version in each `build-info.txt` (`git describe`: `0.2.0`, or
`0.2.0-3-gabc1234` while working on it).

A change to the tools:

1. In `colophon/`, on a branch: make the change, run `./fgb check --all`
   here (it must pass, or the books' TEI must be updated with it), commit,
   push, PR to freely-given-books/colophon; its CI runs the same check.
2. Bump `version` in `colophon/pyproject.toml` (and `uv lock`) in that PR:
   patch (0.2.1) when no book's output changes, minor (0.3.0) for new
   features or anything that changes a book's TEI or builds.
3. After the merge, tag the merge commit and publish the release:
   `git -C colophon fetch && git -C colophon tag -a X.Y.Z origin/main -m
   "colophon X.Y.Z" && git -C colophon push origin X.Y.Z`, then
   `gh release create X.Y.Z --repo freely-given-books/colophon --verify-tag`
   with notes.
4. Pin it here, in a commit of its own: `git -C colophon checkout X.Y.Z`,
   `./fgb check --all`, `git add colophon`.

## Editions in other languages

`translations/<lang>/<author>/<book>/` holds a book in another language, any language, outside
`books/` so that it never holds back a signed English edition (`TRANSLATING.md`; colophon's
`translation.py`). `./fgb translation new|check|build|follow`; the `translations` workflow checks a
pull request and builds its files. A translation follows one English edition (Modern by default)
paragraph for paragraph; `translation.toml` records the SHA-256 of each English chapter it was made
from, so `check` names the ones that have changed. Not set up yet: sign-off, release, the site; the
`stable` branch leaves the tree out. Name no one language in the docs, tools or tests: the
placeholder is `xx`.

## Releases: done books

A book is **done** only when the editor signs a version of it off: a signed
tag `<author>/<book>/vN` (`./fgb release sign BOOK`, which runs every gate
first). Claude never cuts these tags. The book's `RELEASE.toml` records
what the edition is made from (each source file with its SHA-256, the
witnesses, a summary for the catalog); `./fgb release record BOOK` starts
one. A sign-off holds while the book's folder is as tagged: after any later
change, a colophon release that rewrites the TEI included, the book is held
back (the `releases` workflow warns on such a PR), and a release **carries**
its last signed version, built from its tag, its folder in `stable` as
tagged, until it is signed off again (colophon 0.29.0). Books move to a new
template version one at a time, when they are worked on, not all together:
some drift between books is fine (the editor, 2026-10-26). Versions continue the Lulu revisions in `books/revisions.json`, which `make` updates (commit it on `main` after a release).
A whole version vN is a print revision and matches Lulu's revision N. A point
version, `./fgb release sign BOOK --point` (or `./release --point BOOK`), is
an improved edition between Lulu revisions (an ebook fix, say): vN.1, vN.2,
the next whole version still N+1. Its EPUBs and web pages are named vN.M; its
print stays revision N's, so `make` builds the print PDFs and covers from the
vN tag and names them vN (what Lulu sells), and print corrections wait for
N+1. Its sign-off says whether its print is still revision N's, page for page
as rendered.

A **print volume** (a folder with a `volume.toml`, as `books/john-owen/owen-on-sin/`: Of
Temptation and The Mortification of Sin in one paperback) is built and released like a
book, print only. Its `RELEASE.toml` names the signed version of each book it is made from
(`./fgb release record owen-on-sin` writes them; run it again after a book is re-signed, then
sign the volume again), and it is held back whenever one of those books changes.

`books/publishing.toml` keeps where each book is published: its Lulu links
(one per volume) and notes for the site import. It lives outside the book
folders, so editing it never holds a signed-off book back. `./fgb export DIR`
lays the newest release out for books.freely.giving (the
`abereanone/books-freelygiv-ing` repository) in DIR: per book the PDFs,
covers, EPUBs, front covers and print-ready ZIPs, with `site.json` and an
`IMPORT.md` for the site owner's Claude. The editor zips DIR and sends it.

Day to day, `./release [BOOK ...]` at the root does all of it: signs off
each BOOK not yet signed off (and pushes its tag), runs `make`, and after a
yes sends the files to R2 through the files Worker (below; needs `FGB_FILES_TOKEN`),
pushes `stable` and the signed release tag, makes the GitHub release (only
`catalog.json`, `CATALOG.md`, `site.json`, `SHA256SUMS` when the files went to R2) and
commits `books/revisions.json` on `main`. A book's `RELEASE.toml` comes
first (`./fgb release record BOOK`, filled in, merged), and its site data in
`books/publishing.toml`: a `year` (the date signed in the book, else its first
printing) and a reader's `description`, per volume too for a book in volumes
(`volume_descriptions`). The `site` gate refuses an edition without them
(colophon 0.66.0), because books.freely.giving builds a new book's page from
them. Every book in a release also needs its page copy on commonwealpress.org
(`src/data/books.ts` on that repository's main: year, hook, description, topics):
`./release` reads it from GitHub after `make` and stops, publishing nothing, for a
book without it, and the site's build stops too (2026-12-08; Morning and Evening
went out without it and the site showed its year as 0). Write the entry when the
book's draft goes up, and merge it before the release. The steps by hand:

```sh
./fgb release                 # done / held back / not signed off, per book
./fgb release sign simon      # the editor: gates, then the signed tag
./fgb release make            # gates on every done book, dist/release/<date>/
                              # and a commit on the local `stable` branch
./fgb release make --trial    # the same with unverified tags or tools, to stable-trial
./fgb export DIR               # the newest release laid out for the site, with IMPORT.md
```

**Ready to sign.** The editor may call a book ready before signing it (the
signing waits until its Lulu revision is made): `./fgb release ready BOOK`
records the date and commit in `books/publishing.toml` (`--clear` takes it
back), `./fgb release` shows "ready to sign since …", or "changed since" if
the book's folder has moved on, and the site's unsigned preview
(`npm run build:unsigned`) marks the book "Ready to sign".

**Locked editions** (the editor, 2026-12-10; colophon 0.80.0; PROCESS.md stage 11): once an
edition is printed, `./fgb release lock BOOK [--modern] --reason "printed: Lulu revision N"` records
`locked` and `locked_reason` under its unit in `books/publishing.toml`; `./fgb release unlock BOOK
[--modern]` takes them out. A locked edition takes no edits, ebook included, until a reprint: `sign`
refuses it (whole or point), `./fgb release` shows "locked since DATE (N pending edits)", the
`releases` workflow warns on a PR touching its files, and `make` carries its last signed version.
Fixes found meanwhile go in `books/pending-edits/<author>--<book>.toml` (README there), not the
chapters; at unlock they are applied in one PR and the editor signs a whole version and reprints.
Locking also marks the edition ready for audio (`audioReady` in `site.json`, as `audio_ready = true`
does); unlocking turns that off.

**Downloads on R2** (the editor, 2026-11-23; through the Worker from 2026-12-06): the PDFs,
EPUBs, covers and print-ready zips go to the Cloudflare R2 bucket under their release names, and
the reader, compare and parallel pages under `web/<sha256>/<name>.html`, only what is not there
yet (`cloudflare/files/upload.py`). `./release` sends them itself, after the yes and before
anything is pushed: `upload.py RELEASE_DIR --via-worker $FILES_URL`, a create-only PUT behind the
Worker secret `UPLOAD_TOKEN` (the same value in `FGB_FILES_TOKEN` on the editor's machine), never
an overwrite or a delete; then `upload.py RELEASE_DIR --check $FILES_URL` reads every catalog file
back and compares it; then the release's list (`SHA256SUMS`) goes up to `releases/<tag>/SHA256SUMS`
(`--list-only`, create-only) and `--check --r-only` reads every listed name back through
`/r/<tag>/<name>`. If any step fails, nothing is pushed and `make`'s local changes are undone. The
GitHub release then holds only the record: `catalog.json`, `CATALOG.md`, `site.json`,
`SHA256SUMS`. `FILES_URL` defaults to https://commonweal-files.commonweal-cf.workers.dev. The
first release this way: `./fgb release adopt $FILES_URL` once (R2's bytes are canonical), then
`./release --accept-changed-bytes` once. Without `FGB_FILES_TOKEN` `./release` says so and puts
every file on the GitHub release as before (a draft, filled 20 files at a time with retries
against GitHub's 403 rate limit, then published), and publishing runs the `R2 files` workflow,
which copies them to R2; for a release with only the record it does nothing and succeeds. The
bucket keeps each edition's current version and the whole one before; older ones are listed, and
deleted only when the workflow is run by hand with `prune` (send, then delete) or `prune-only`
(delete, nothing sent). The `commonweal-files` Worker on workers.dev
(`cloudflare/files/worker.js`, deployed by the `Files worker` workflow when it changes) serves
them, cached for a year, and `/r/<tag>/<name>`, a release's file by its plain name (the name
gives a sha256 from `releases/<tag>/SHA256SUMS`, else `archive/<tag>/SHA256SUMS`; the bytes come
from `web/<sha256>/`, the flat name if its stored sha256 matches, else `archive/sha256/`), and
sends a site link `/files/<book>/<file>` on to the current version
by the map the site publishes (`/files-map.json`); commonwealpress.org's httpd redirects its
`/files/` downloads there. Secrets `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`,
`CLOUDFLARE_API_TOKEN`; variables `R2_ACCOUNT_ID`, `R2_BUCKET`.

**The release archive** (2026-12-06, before GitHub's old release files are deleted): every
release's assets, the record files included, are kept in the same bucket under `archive/`
(`cloudflare/files/archive.py`, run by the `Archive releases` workflow, by hand only):
`archive/sha256/<hash>` holds each file's bytes once, however many releases hold it, and
`archive/<tag>/SHA256SUMS` and `archive/<tag>/manifest.json` (name → sha256, bytes) say what
each release held. Each asset is checked against its release's `SHA256SUMS` before it goes up,
and the run ends by listing the bucket and checking every hash of every manifest is there with
its size (`verify_only` runs just that). The Worker serves nothing under `archive/`, and
`upload.py` never prunes it. To get a release back: with the R2 keys in the environment,
`python cloudflare/files/archive.py restore TAG DIR` downloads its files under their release
names and checks each sha256; `gh release upload TAG DIR/* --clobber` puts them back on GitHub.

`stable` is this repository with only the done books, plus `CATALOG.md`;
readers clone it (`git clone --recursive -b stable`). Signatures are checked
against `allowed_signers` at the root. `make` pushes nothing: it prints the
push, the release tag (`YYYY.MM.DD`, as in `revisions.json`) and the
`gh release create` with the built files and `SHA256SUMS` (`./release` does it the R2 way above).

## Lessons from the books

1. **A finished copy from a scanned Victorian edition** (Sibbes, from a
   Grosart-type text) carries OCR misprints (he/be, b/h, "Gentles"). With a
   second modern witness of the same early text (Monergism), list the places
   where the copy departs from the early text *and* the witness agrees with
   the early text (`source/witness-report.md`); those are the likely slips,
   for the user to accept or reject. Folding the copy in keeps them until
   then.
2. **Gaps are often Greek or Hebrew the transcription dropped** (TCP
   `<gap reason="foreign">`; check CCEL texts for missing Greek too).
   Restore them, never leave them out: read each from the page images
   (archive.org `bim_early-english-books-*`, scan index = 2 x TCP image - 3
   or - 2 for two-page images; verify the printed page) and record it as an
   `#editor` entry in `GAP_FIXES`. Give only what the gap stands for: the
   TCP usually keeps the note's closing stop outside the gap. Put the same
   text in `chapters/typ` before syncing, or the review records it as
   deleted. Gouge: 240 restored, and 177 medium-certainty letter fills
   checked on the same images (32 wrong guesses, e.g. "sacrifice" for
   "lust").
3. **Thin spaces in 19th-century prints.** Victorian printers set a thin
   space before : ; ? ! and inside quotation marks; OCR and many keyed
   texts (CCEL included) turn it into a full space: "Cicero : Qui deos",
   "“ Prince of Peace.”", "others ; see". Any text keyed from an
   1800s edition (CCEL, Goold, Beveridge, Grosart, M'Millan) needs its
   `sweep.py` spacing hits cleared before review is done (`./fgb check` now
   fails on them: colophon's `rules.py`); the 1600s TCP
   texts do not have it. Checked 2026-10-16: Spurgeon, Bunyan, Owen and
   Boston clean in the edition; Calvin (Beveridge 1845) clean since.

## Starting a new TCP book

The step-by-step workflow is the `eebo-tcp-book` skill
(`.claude/skills/eebo-tcp-book/SKILL.md`). In short:

1. Clone the TCP repo; copy `<ID>.xml` to `source/<ID>.tcp.xml`.
2. `build_tei.py source/<ID>.tcp.xml --list` prints every macron and gap
   with its index, page and context. Record decisions in
   `source/editorial.py` (`MACRON_M`, `GAP_FIXES`, `LOWERCASE_COMMON_NOUNS`,
   `REPORT_NOTES`; all optional). `build_tei.py` finds it next to the TCP
   file; the shared script itself holds no book data.
3. Build without `--review` for the machine-only edition, extract the reg
   layer into `chapters/typ`, review there, then rebuild with `--review`.
4. Without setup the scripts handle `div[@type='dedication']` and
   `div[@type='chapter']` (with `@n`), one file each. Any other shape gets
   a `LAYOUT` in `editorial.py` (files -> TEI parts; `DIV_LEVELS`,
   `RUN_IN_DIVS`); see `colophon/layout.py` and Gouge's `editorial.py`.
   In a layout book, division heads are text of the file (`=` lines),
   aligned and editable like the rest; the file titles belong to the layout.
