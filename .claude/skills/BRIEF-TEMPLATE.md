# Worker brief template

Every brief for a worker agent (Claude or Codex) follows this template. Fill in each part; keep the
"Always" block word for word. The stages and their exit checklists are in `PROCESS.md`.

---

## 1. Stage

Book: `books/<author>/<book>/` — edition: Classic / Modern English.
Stage: <PROCESS.md stage number and name>. **One stage only**: stop when its exit checklist passes,
or when the budget runs out.

## 2. Inputs

- Branch and worktree: `<branch>` in `~/Projects/fgbooks/wt-<book>` (from `origin/<base>`; run
  `git submodule update --init`). Modern: first `git fetch`, merge the latest Classic branch, and
  check `git diff HEAD origin/<classic-branch> -- books/<author>/<book>/chapters/typ` is empty.
- State: `~/Projects/fgbooks/work/<book>/STATE.md` (read it first).
- Rules to read before working: `EDITION-RULES.md` (Classic), `MODERN-ENGLISH-RULES.md` (Modern),
  `decisions.toml` (decisions, and what this book still owes).
- Skill: `.claude/skills/<skill>/SKILL.md`, sections <…>.
- What the editor has said about this book: <cards, dates>.

## 3. The exit gate to pass

<Paste the stage's exit checklist from PROCESS.md.> Report each line as pass / fail / not done
and why, with the command output for [auto] lines.

## 4. Budget

- About 100–120 tool calls, or about 150k context. One stage per worker; the next stage gets a
  fresh worker.
- Split big sub-jobs into slices of about 12–15 pages or 7–9k words per agent.
- Proofread: the GPU pass, or one Sonnet read for a piece under about 15k words; every flag
  settled; then the sample reads (Classic: `EDITION-RULES.md` §5; Modern: the modern-english
  skill, stage 6). No full read of the text or of page images, and no extra Opus readers, without
  the editor's yes to a cost estimate. These ceilings bind Modern work hardest; a Classic's text
  recovery (gaps, collation, page images where the scan or OCR is poor, second witnesses) may
  spend what a quality text needs: report the cost.
- Opus for judgement only; builds, syncs and re-running edits go to Sonnet or scripts. GPU jobs
  one at a time.
- Models and effort per job: `.claude/skills/modern-english/references/models.md` (pass `model`
  and `effort` on every spawn).

## 5. Always

- **Questions become Vikunja cards, never only PR text.** Every question for the editor goes on a
  card in Editor decisions (project 18) when it arises: where, the texts, the question, numbered
  options, your recommendation with its reason, what happens on each answer. If you cannot write
  cards, put each one, written out in full, in your report and in `STATE.md` for the coordinator to
  file at once. No card for Latin readings (your call, with the reason recorded), for anything a
  rule settles, or as an FYI. Answers are applied in the chosen option's exact wording.
- **Write `STATE.md` and checkpoint-commit between stages.** End by refreshing
  `work/<book>/STATE.md` (done, file locations, next steps, open card numbers) and committing with
  explicit paths (never `git add -A books` after a build). You may push to your PR branch.
- **Lists and outlines right first time.** `./fgb outline` with every "?" settled; numbered
  sequences unbroken at each level (no gaps, no doubles, no lone (1.)); the Modern's levels and
  counts equal the Classic's, margin-note points brought into the body counted; points after a
  `#linebreak` indented like paragraph points; deep outlines in the outline-marks layout; the pages
  with lists rendered and looked at in print and EPUB.
- **All outputs built and checked.** `./fgb build BOOK` (PDF, cover and EPUB together, never the
  PDF alone); no `page:` or `lulu: WARNING` line left unexplained; epubcheck passes; every feature
  shows in print, EPUB, reader and the site's Then & Now; publisher page and ebook front within
  `EDITION-RULES.md` §6; no "non-Latin alphabet" placeholder; cover opaque (no SMask); a Modern
  cover carries the MODERN ENGLISH label and Modern back text; `publishing.toml` year and
  description; `RELEASE.toml` (and `[modern]` with `based_on`) in this PR.
- **Nextcloud copy.** Copy the outputs a draft needs to `~/Nextcloud/claude/fgbooks/drafts/<book>/`
  with `cp -f` and literal paths (no `rm` with shell variables: it raises a prompt on the editor's
  screen); refresh the site preview.
- **Do not pull the editor to the computer.** Check your own side first (your copy, build and push
  steps, versions, timestamps); ask only for what truly needs the editor, saying what you checked.
- **Work files** in `~/Projects/fgbooks/work/<book>/`, never `/tmp` or the scratchpad; never delete
  scans, OCR or witnesses there. One plain command per tool call, absolute paths, logic in script
  files.
- **PR** body from `.github/pull_request_template.md`. Merging a books PR is the editor's.

## 6. Report

Short: the checklist with pass / fail, what you fixed by kind with a few examples, card numbers
written, cost, and where `STATE.md` says to go next.
