# Brief: match the phrases of the author's Latin with our English
Folder: {FOLDER}/. pairs/<chapter>.json holds sections; each has `id` and `pairs` (paragraphs, counted from 0) with `la` (Latin) and `en` (English). A reader who points at a phrase in one language will see its partner in the other light up. You write the list of partners.
The pattern is `work/jerome/malachi/align/1.txt`: read it first. Write in exactly that form:
```
@ <section id> <paragraph number>
Latin phrase = English phrase
Latin … Latin = English phrase          (" … " with a space on each side joins the separated parts of one phrase; also in English)
```
Rules
- Short phrases: 1-4 Latin words, the smallest piece that really answers to a piece of the other language. Never a whole clause where it can be divided. Single words where they match one to one.
- A partner must be a true translation of the phrase in that place. If word order differs, use " … ". Join little words (et, in, est, the, of, to) to the phrase they belong to.
- Copy phrases letter by letter as they stand, with capitals, ⁺, æ/œ, and any punctuation inside them, but without punctuation at either end. Leave out marks in braces, note texts {…}, tags <i> and asterisks: they are not part of the phrase. An apostrophe is ’.
- Lines in the order of the Latin. If a phrase occurs twice in the paragraph, the first line takes the first free place in each language, so keep the order right in both; if that would go wrong, make the phrase longer until it is unique.
- Every paragraph of your sections, lemmas (kind h and g) as well.
- Leave unmatched: verse labels "(Vers. 7.)", "LXX", Migne's references in parentheses, "[Al. …]"; and English words that have no Latin behind them (supplied words). Everything else should have a partner.
Check with: python3 .claude/skills/latin-translation/scripts/align_check.py {FOLDER} <chapter> <your file name>. Repeat until "problems: 0"; then look at every "left over" word: match it, or be sure it is one of the kinds to leave. Work through a few paragraphs at a time and check as you go.
Do not change any other file, do not spawn agents, use no web. If you see a mistranslation, do not fix it: list it in your reply. Reply in under 100 words: paragraphs done, problems left, possible mistranslations.
