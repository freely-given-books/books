# Process: how a book moves from intake to release

The book lifecycle as numbered flows. **What** the text must be is in `EDITION-RULES.md` (Classic)
and `MODERN-ENGLISH-RULES.md` (Modern English); global and book decisions, with which books still
owe a newer rule, are in `decisions.toml`. **How** each job is done is in the skills under
`.claude/skills/`. This file says **in what order, who decides, and what must be true before the
next stage starts**.

## Conventions

- **Who decides:** **A** = the agent, by the rules; **E** = the editor; **C** = code (a command
  that fails or reports).
- **Gate marks:** **[auto]** = a command checks it today (the command is named); **[manual]** = the
  agent checks it by eye or by a grep and says so in the PR. A command that only *lists* places to
  look (a skill script, a `page:` warning) is [auto] for finding them; settling each is the
  agent's.
- **One worker per stage**, about 100–120 tool calls or 150k context. Every worker is briefed from
  `.claude/skills/BRIEF-TEMPLATE.md`, and ends its stage by refreshing `work/<book>/STATE.md` (what
  is done, where the files are, next steps, open card numbers) and making a checkpoint commit. The
  next stage gets a fresh worker. The main session runs one book coordinator at a time.
- **Work files** go in `~/Projects/fgbooks/work/<book>/` (Modern: `work/<book>-modern/`), never
  `/tmp` or the scratchpad. Never delete scans, OCR or witnesses under `work/`.
- **GPU jobs** (Kraken, Qwen, gap marker) run one at a time, queued behind whatever is running.
  Ollama is not a service: start it for the job and stop it after. Long overnight runs (the
  editor, 2026-11-23, set for the Institutes) start at 22:00, rest 20 minutes between batches, and
  are done by 09:00. When resuming `local_proof.py`, pass the same `--chunk` size as the first run:
  a resume with another size skips text (a third of the Narrative, 2026-12-06).
- **Stacked PRs:** when the base PR changes, merge it into the stacked branch (never rebase or
  force-push a branch the editor may have reviewed).
- **Every PR** uses `.github/pull_request_template.md`: the stage's exit checklist ticked, "Re-sign
  needed" filled in, editor questions as Vikunja card links only.
- **Commands** run from the books root. `$PY` is `colophon/.venv/bin/python` (made by any `./fgb`
  run), as in `colophon/CLAUDE.md`.
- **No routine step may raise a permission prompt** on the editor's screen: literal absolute
  paths, no `rm` with shell variables, one plain command per call.

(To be automated: `./fgb gate BOOK STAGE` printing each stage's checklist with pass / fail /
waived and writing it to `work/<book>/gates/<stage>.md`. Until then, the agent walks the
checklist by hand and pastes it into the PR.)

---

## Stage 0. Intake and base text

- **Entry:** the book is next in the queue (Vikunja "Book queue"; E chose it).
- **Steps:**
  1. Find the TCP or Evans text (or CCEL ThML), the Monergism and sermonindex witnesses, and scans
     of the base printing and of the author's other lifetime editions (archive.org
     `bim_early-english-books-*`). Cache each scan under `work/<book>/scan-<year>/` with a README.
  2. Choose the base by `EDITION-RULES.md` §1.
  3. Write `books/<author>/<book>/SOURCES.md`: the base, each witness, why.
  4. If §1 leaves a real choice: one Vikunja card (flow A) with the evidence, options and a
     recommendation. Work on with the recommendation meanwhile.
- **Decides:** A by rule; E only for a real choice of base.
- **Exit checklist:**
  - [ ] [manual] `SOURCES.md` names the base and every witness.
  - [ ] [manual] every scan cached in `work/<book>/scan-*/` with a README.
  - [ ] [manual] the base decision recorded (`SOURCES.md`; a card if E chose).
- **Records:** `SOURCES.md`, `work/<book>/STATE.md`.
- **Hand-off:** to stage 1.

## Stage 1. Text recovery (the as-printed layer)

- **Entry:** stage 0 done.
- **Steps:** (the `eebo-tcp-book` skill, runbook steps 2–3)
  1. OCR each scan with the engines for its print (2026-12-17, measured on `work/ocr-bench`; one GPU
     job at a time, `./fgb ocr export BUNDLE ENGINE` for each):
     - English, Latin and other roman print, old or new: Kraken (`kraken --alto`), PaddleOCR
       PP-OCRv6 (`paddle --lang en|la|fr`) and PaddleOCR-VL (`paddlevl`).
     - Czech (and any print with ď/ť or other accents Paddle drops): PP-OCRv6 (`paddle --lang cs`)
       and Tesseract (`tesseract`), PaddleOCR-VL as a third. Never Kraken.
     - Never PaddleOCR-VL alone: it can write fluent words that are not on the page.
     - Fallback, the old way, when PaddleOCR cannot run (no GPU, its environment broken):
       Kraken + Tesseract as before. Say so in `STATE.md`.
  2. `./fgb collate BOOK work/<book>/collate W1.witness.txt W2.witness.txt W3.witness.txt --agree 2`;
     `./fgb crops ...` (PaddleOCR's line boxes when the bundle has them, else Tesseract's); read
     each candidate on the page; confirmed slips into the supplement's `<corrections>`.
  3. Every gap and every Greek or Hebrew passage read from the page image into `GAP_FIXES`.
  4. A suspected slip follows the early print (`EDITION-RULES.md` §2); the page image decides, never
     a model. Latin readings are A's call, recorded with the reason.
  5. Spend what a quality Classic text needs; report the cost in `STATE.md`.
- **Decides:** A.
- **Exit checklist:**
  - [ ] [auto] `./fgb check BOOK` steps [1]–[5] pass (TEI rebuild, round trips, schema, compile).
  - [ ] [manual] no open gap without a `GAP_NOTES` reason.
  - [ ] [manual] no "non-Latin alphabet" placeholder: `grep -rn "non-Latin alphabet"` over the book
        folder is empty.
  - [ ] [manual] every collation candidate has a verdict.
- **Records:** supplement `<corrections>`, `GAP_FIXES`, collation verdicts in `work/<book>/collate/`,
  cost line in `STATE.md`.
- **Hand-off:** to stage 2.

## Stage 2. Classic edition build

- **Entry:** stage 1 done.
- **Steps:** (`eebo-tcp-book` runbook steps 4–6)
  1. `editorial.py` layout (`LAYOUT`, house typesetting); machine pass; `chapters/typ`.
  2. Reading edition by `EDITION-RULES.md` §3. All of these, every book (Lex, Rex 12-15 missed them):
     the `editorial.py` switches `SPELLING` (a book `spelling_book.py` from a sweep of the old
     spellings left), `MODERNIZE_NOTES`, `LATIN_RUNS`, `LOWERCASE_COMMON_NOUNS` (a book `nouns.py`);
     the word pass (possessives, compounds, "least" for "lest", "then" → "than" where it compares;
     Shepard's `work/theses-sabbaticae/stage2/words_than.py` is the model); elided forms filled;
     `$PY colophon/refstyle.py books/<author>/<book> --write`, then `./fgb sync BOOK`. Edits made by
     script live in a `work/<book>/stage2/rebuild.sh` so a machine rebuild can make them again.
  3. `./fgb outline BOOK`; settle every "?" in `source/outline.json`; `./fgb outline BOOK --write`;
     `./fgb sync BOOK`. Deep outlines use the outline-marks layout.
  4. Wording candidates (`EDITION-RULES.md` §3) gathered into **one** batch card; the early print
     checked first.
  5. Front matter by `EDITION-RULES.md` §6: publisher page and `ebook-front.html` give the edition,
     place, year and transcription id; nothing else.
  6. `books/publishing.toml`: `year` and reader's `description` (per volume where needed).
  7. `./fgb release record BOOK`, filled in, **in this PR** (not a follow-up).
- **Decides:** A by rule; E for the wording batch and for grammar modernization (cards).
- **Exit checklist:**
  - [ ] [auto] `./fgb check BOOK` passes (all six steps, including `rules.py`).
  - [ ] [manual] the reading text has the spelling layer: `grep -c "Gods\b\|more then\|it self"` over
        `chapters/typ` finds none (or only places read and kept), and capitals mid-sentence are lowered.
  - [ ] [auto] `./fgb outline BOOK` shows no "?".
  - [ ] [manual] each numbered sequence unbroken at its level: no gaps, no doubles, no lone (1.).
  - [ ] [auto] `$PY colophon/refs.py books/<author>/<book> --quotes`: no missing verse; [manual]
        every weak quote match read against the print.
  - [ ] [manual] `<short>` running-head labels: one per chapter (or none); heads render the right
        chapter on three spreads.
  - [ ] [manual] publisher page and `ebook-front.html` within `EDITION-RULES.md` §6.
  - [ ] [auto] `./fgb release` shows no record or site problem for the book (`gate_record`,
        `gate_site`: `RELEASE.toml` sources, `year`, `description`).
- **Records:** `source/review-report.md`, `source/outline.json`, `RELEASE.toml`, the wording card.
- **Hand-off:** to stage 3.

## Stage 3. Classic proofread

- **Entry:** stage 2 done.
- **Steps:** by size (`EDITION-RULES.md` §5; the `book-review` skill).
  1. **Over about 15k words:** `./fgb proof BOOK work/<book>/proof/qwen.jsonl` (Qwen 3.8 27B),
     `./fgb gapmark BOOK work/<book>/proof/gapmark.json`, `./fgb marked work/<book>/proof/gapmark.json
     work/<book>/proof/read.txt`. Settle every flag against the sources; read the top 15% of
     sentences and the random 5% in `read.txt`, the paragraphs Qwen cannot answer, and the second
     random 5% that `EDITION-RULES.md` §5 asks for before the editor's reading.
  2. **Under about 15k words:** one Sonnet agent reads and writes its flags to a file; A settles them.
  3. Check every reference's quotation against its verse (`refs.py --quotes`, above).
  4. A full read, or extra Opus readers, only on E's yes to a cost estimate (a Vikunja card).
- **Decides:** A; suspected slips follow the early print.
- **Exit checklist:**
  - [ ] [manual] the recipe run (GPU / Sonnet), the model, the seed and the counts of flags and
        fixes written in `source/proofread-report.md`.
  - [ ] [manual] every flag has a verdict.
  - [ ] [auto] `./fgb check BOOK` still passes.
- **Records:** `source/proofread-report.md`.
- **Hand-off:** to stage 4.

(To be automated: a `work/<book>/proof/RUN.toml` the gate reads.)

## Stage 4. Page fit and cover

- **Entry:** stage 3 done; text frozen for this round.
- **Steps:**
  1. `./fgb build BOOK`: PDF, cover and EPUB together, always (never `./fgb pdf` alone for a draft).
  2. `python3 -I .claude/skills/page-fit/scripts/pagefit.py BOOK --fix`; rebuild; repeat until no
     `page:` line (the `page-fit` skill). Anything that adds space or text later means running it
     again.
  3. Cover (the `cover-design` skill): propose one image from the book's own figures, one round of
     2–3 low-resolution options, as one card. Build on `scripts/plate_cover.typ`; back text from this
     edition; art clear of the spine fold; opaque only.
- **Decides:** C finds page faults, A fixes them; E chooses the cover image and colour.
- **Exit checklist:**
  - [ ] [auto] `./fgb build BOOK` prints no `page:` line (warning only today: read the build output).
  - [ ] [auto] no `lulu: WARNING` line, or each stray footnote listed in `RELEASE.toml`
        `accepted_print`.
  - [ ] [auto] the build prints `cover: N pages, from <book>.pdf` (spine from the real page count).
  - [ ] [auto] every EPUB passes epubcheck (skipped with a message if epubcheck is not installed:
        then it is not checked).
  - [ ] [manual] cover PDF opaque: `pdfimages -list` shows no smask; no `/SMask`, no `/ca` below 1,
        no transparency group.
  - [ ] [manual] cover art clear of the spine fold.
- **Records:** cover files, the cover card.
- **Hand-off:** to stage 5.

## Stage 5. Draft to the editor (Classic and Modern alike)

- **Entry:** stage 4 done (stage 8 for a Modern).
- **Steps:**
  1. `./fgb build BOOK` on the commit to be reviewed: print, cover, EPUB, reader and compare pages.
  2. Grep the outputs (`pdftotext` of each PDF, the unpacked EPUB) for "non-Latin alphabet", stray
     markup (`#emph`, `\[`) and quotes curled the wrong way.
  3. Look at the rendered pages: every page with a list or outline in print **and** EPUB; each
     feature (lists, tables, diagrams, notes) in print, EPUB, reader and the site's Then & Now;
     running heads on three spreads.
  4. Copy the outputs to `~/Nextcloud/claude/fgbooks/drafts/<book>/` (one folder per book, no dated
     copies), overwriting with `cp -f` and literal paths. If the editor reports a stale file there,
     delete it by its literal absolute path and copy it fresh. Refresh the site preview
     (`npm run build:unsigned` in `commonwealpress/`, preview on port 4321).
  5. Open or update the PR with the template, the checklist below ticked.
  6. One Vikunja card per open question (flow A). The PR lists card links only.
  7. Move the book's Signing card (project 16) to **Review** (bucket 51) with the Nextcloud path.
- **Decides:** A.
- **Exit checklist:**
  - [ ] [manual] the previous stage's checklist still holds on this commit.
  - [ ] [manual] output grep clean (step 2).
  - [ ] [manual] rendered pages looked at (step 3), with a one-line note each.
  - [ ] [manual] Nextcloud `drafts/<book>/` holds this build, EPUBs included; site preview refreshed.
  - [ ] [manual] PR body follows the template; "Editor questions" holds only card links.
  - [ ] [manual] Signing card in Review.
- **Records:** the PR, the cards, `STATE.md`.
- **Hand-off:** to E. Do not ask E to run, restart or check anything you can check yourself.

(To be automated: `./fgb draft BOOK [--modern]`: refuse unless the earlier gates passed on this
commit, build everything, grep the outputs, copy to Nextcloud fresh, write
`work/<book>/gates/draft.md`, print the PR body.)

## Stage 6. Editor review

- **Entry:** Signing card in Review.
- **Steps:**
  1. E reads the draft and answers cards as "card N option M".
  2. A applies each answer exactly as the option is worded (no new wording neither option offered),
     ticks the card with a done-note ("Done <date>: what, where"), and records a general answer as
     a rule (flow B).
  3. A rebuilds and repeats stage 5 steps 1–5.
  4. E merges the books PR.
  5. E says the book is ready: A checks the merge on GitHub, runs `./fgb release ready BOOK`
     (`--modern` for a Modern) on `main`, and moves the card to **Ready to Sign** (bucket 65),
     dropping the "Open questions" / "Needs your read" labels.
- **Decides:** E. After E says "Done", A checks PR state, tags and CI before acting on it.
- **Exit:** no open card for this book; PR merged; `./fgb release` shows "ready to sign since …".

## Stage 7. Modern English draft

- **Entry:** the Classic is merged, or its branch is named as the base; E has picked the drafter
  (Opus workers or Codex).
- **Steps:** the `modern-english` skill, stages 1–5, one worker per stage.
  1. First step of every stage: `git fetch`, bring the latest Classic in (rebase only while
     unpushed; after that `git merge origin/<classic-branch>`, never a force-push), and check that
     `git diff HEAD origin/<classic-branch> -- books/<author>/<book>/chapters/typ` is empty.
  2. Settle the glossary (`source/modern-glossary.md`) before drafting.
  3. Draft, join, lint, targeted checks, by the skill.
  4. Classic slips found here go to `work/<book>-modern/classic-suspects.tsv` and become one Classic
     PR whose template states "Re-sign needed".
- **Decides:** A within `MODERN-ENGLISH-RULES.md`; E for new wording questions (cards).
- **Exit checklist:** (scripts in `.claude/skills/modern-english/scripts/`, run with `python3`)
  - [ ] [auto] `check.py`: same files and paragraph counts as `chapters/typ`, notes, references,
        archaic forms.
  - [ ] [auto] `lint.py` clean or every line explained (markup, outline marks, you⁺ against ye,
        notes or Latin changed).
  - [ ] [manual] outline marks and levels equal the Classic's; numbered sequences unbroken,
        counting points brought in from margin notes.
  - [ ] [manual] footnote markers at the end of their sentence or clause (dry run of
        `~/Projects/fgbooks/work/the-bruised-reed-modern/fnend.py`; `--keep` for notes on a word).
  - [ ] [manual] no "Jehovah" outside quoted verse or hymn: `grep -rn Jehovah chapters/modern`.
  - [ ] [auto] `plurals.py` settled; [manual] the front note has the "every plural" wording.
  - [ ] [auto] `ff-scan.py`: every hit classified in `source/modern-glossary.md`.
  - [ ] [manual] "Catholic"/"catholic" and old place names each judged by `MODERN-ENGLISH-RULES.md`.
  - [ ] [auto] `audit-scripture.py` and `split-points.py` rows all answered.
- **Records:** `source/modern-glossary.md`, `classic-suspects.tsv`, `work/<book>-modern/REPORT.md`.
- **Hand-off:** to stage 8.

(To be automated: a `modern` text gate in `run_gates`; today the Modern's release gates are record,
site, clean, print and epub only.)

## Stage 8. Modern review

- **Steps:** the `modern-english` skill, stage 6: one Opus sample read (top 15% by risk + a random
  5%); the GPU proofread, or a Sonnet read under about 15k words; the split-sentence check; the GPU
  meaning check optional, high-confidence flags only. A full read only on E's yes to a cost
  estimate.
- **Exit checklist:**
  - [ ] [manual] seed, counts and recipe recorded in `REPORT.md`.
  - [ ] [manual] every sample finding and proofread flag settled.
  - [ ] [manual] the stage 7 checklist still holds.
  - [ ] [auto] `./fgb release` shows no record or site problem for the Modern: `RELEASE.toml`
        `[modern]` with `based_on`, written in this PR.
- **Then** stages 4, 5 and 6 again for the Modern: page fit; cover with the MODERN ENGLISH label and
  a Modern back text; draft; editor review.

## Stage 9. Sign-off

- **Entry:** Signing card in Ready to Sign; `./fgb release` shows "ready to sign since …", not
  "changed since".
- **Steps:**
  1. A runs `./fgb release --check` (every gate, without signing) and posts on the Signing card:
     the units to sign, whole or point version and why, and the exact commands in order (books
     before the volumes made from them). It does **not** ask about audio: no edition is marked ready
     for audio at sign-off (D-124). `audio_ready` stays false.
  2. E runs `./fgb release sign BOOK [--modern] [--point]` (or `./release`).
- **Decides:** E signs; C gates. A never cuts sign-off tags.
- **Exit gate:** [auto] `run_gates` passes: record, site, clean, report, verify, print (Lulu
  margins, footnotes unless in `accepted_print`), epub. (A Modern: record, site, clean, print,
  epub.)

## Stage 10. Release, site, Lulu

- **Release** (as today; release speed-up in progress):
  1. E runs `./release [--point] [BOOK ...]` on `main`: it signs any BOOK not yet signed, runs
     `./fgb release make`, and after E's yes pushes `stable` and the signed release tag, makes the
     GitHub release, and commits `books/revisions.json` on `main`.
  2. Publishing the release runs the `R2 files` workflow (downloads to R2).
  3. A checks the books.freely.giving owner's sync report after the release (it rejects books
     missing a year, description or tags, and print volumes it cannot place; see
     `scripts/sync-freely-given.js` in that repository). Each rejection is fixed in colophon or
     `publishing.toml` before the next release.
- **Site:** E runs `npm version minor && git push --follow-tags` in `commonwealpress/`. A checks the
  built site: each new book has a page, a cover and both editions.
- **Lulu:** A adds a card per paperback on the Lulu board (project 15). When a card reaches "Has
  URL", A copies the link into `books/publishing.toml` and moves the card to Done.
- **Close:** Signing card to Done (bucket 52), ticked; the book's Nextcloud `drafts/<book>/` folder
  removed; `decisions.toml` "applied" lists updated; the handoff note replaced, not appended.

## Stage 11. Locked edition (after a print), pending edits, reprint

The editor, 2026-12-10: once a paperback is printed, an edition may be **locked**: "stop editing
this book until it gets enough errors that it gets a worthy update", ebooks included. Per edition
(Classic and Modern are separate units and Lulu books).

- **Lock:** after the print is made (Lulu revision N on sale), on E's word, A runs
  `./fgb release lock BOOK [--modern] --reason "printed: Lulu revision N"` (colophon 0.80.0): it
  writes `locked` (the date) and `locked_reason` under the unit in `books/publishing.toml` (outside
  the book folders: no re-sign), and A commits it in a small PR. Only a signed edition can be locked.
  A locked edition is **ready for audio**: site.json sends `"audioReady": true` from the next release
  (so lock before sending Michael a book to record).
- **Shake-out month (D-124):** an edition is locked for audio only after at least a month since its
  signing with no blunder found in it (books.freely.giving re-records after any text change, so the
  text must have proved stable first). A asks E about the lock per edition when its month is up;
  a blunder found inside the month is fixed by a point version and the month starts again.
- **While locked:** `./fgb release` shows "locked since DATE (N pending edits)"; `sign` refuses it,
  whole or point version; a release carries its last signed version (frozen files), as before. A fix
  found meanwhile (a reader's note, a proofread, a rule change by flow B) goes into
  `books/pending-edits/<author>--<book>.toml` as an `[[edit]]` entry, not into the chapters (README
  there). A PR that touches a locked edition's files gets a warning from the `releases` workflow
  naming the lock. A slip so bad it cannot wait (a wrong word that changes doctrine) is a card for E.
- **Reprint:** when E judges the list worth a reprint, A runs `./fgb release unlock BOOK [--modern]`,
  applies every entry for that edition in one PR (deleting them from the file; the edits go through
  the usual proofread and stages 5-6 as their size needs), and E signs a whole version (vN+1, a new
  Lulu revision). Then the edition may be locked again. Unlocking turns `audioReady` off: tell
  books.freely.giving that a recording must follow the new wording.

---

## Flow A. Editor questions

1. A question for E is asked as a Vikunja card in **Editor decisions** (project 18). A copy on the
   side-by-side page is fine; a question that is only in a PR body, a PR comment, a Nextcloud notes
   page or a `REPORT.md` has not been asked.
2. Write the card when the question arises, not at the end. A worker that finds a question writes
   the card, or hands it to the coordinator, who writes it at once.
3. The card stands alone: where (book, chapter, paragraph), the texts (Classic / Modern / print /
   BSB), the question in plain words, numbered options, the recommendation with its reason, and what
   happens on each answer.
4. No card for: Latin readings (A's call), anything a rule settles, "please review", FYI.
   Summaries go in the PR or the work folder.
5. Before asking E to do anything at the computer, check your own side (versions, your own copy,
   build and push steps, timestamps) and say what you checked.
6. On the answer: apply the option's exact wording; tick the card at once with a done-note; record a
   general answer by flow B.

## Flow B. A rule change

1. E states a rule (in chat or on a card).
2. A classifies it: book-specific or global; Classic, Modern or both.
3. A writes it in its home (`EDITION-RULES.md`, `MODERN-ENGLISH-RULES.md`, this file or a skill) and
   in `decisions.toml`, in one PR, deleting any sentence it supersedes.
4. A asks E, as one card, how far it reaches: **now** / **each book at its next revision** / **on
   your word**.
5. A greps every edition for the rule and records the books that still break it as `pending` in
   `decisions.toml`, with counts.
6. Where a check exists or is added (colophon `rules.py`), the pending books are waived by name.
7. Memory gets one line pointing at the decision, nothing more.

## Flow C. A colophon change

As `CLAUDE.md` "A change to the tools": branch in `colophon/`, `./fgb check --all`, version bump
(patch or minor), PR, merge, tag, `gh release create`, pin PR. A merges, releases and pins without
asking. Also:

1. A new rule check ships with its waivers filled in, so `./fgb check --all` stays green.
2. The pin PR states which signed books it holds back (from `./fgb release`), so E knows the
   re-sign cost before it merges.
