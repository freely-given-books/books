# Full close read: our transcription of The Bruised Reed (1635) against the page images

We have transcribed Richard Sibbes, *The Bruised Reed* (London, 1635) by correcting an older
transcription (of the 1630 edition) to the 1635 page. Most words are right, but a careful sample
still finds slips, mostly in punctuation, and a few wrong letters or words. Your job: read our text
page by page against the 1635 page image and list every place where our text differs from what
is printed.

## Inputs
- `~/Projects/fgbooks/work/the-bruised-reed/fullread/pages.json`: our text for each frame
  (key = frame number). Italic words are `_…_`, margin notes `[note: …]` (placed near the line
  they stand beside; the place does not need to be exact), a raised letter `^ch` (as in w^ch).
  A combining line over a vowel (ē, ō) stands for the printed line over the vowel.
- Page images: `~/Projects/fgbooks/work/the-bruised-reed/ocr-1635/pages/NNNNNN.png` (frame number,
  six digits; 2375x4000). Read each page in two or three horizontal bands at a size where every
  letter and stop is clear, e.g.
  `magick IN -crop 2375x1450+0+150 -resize 55% OUT.png`, then the next band. Crops go under
  `~/Projects/fgbooks/work/the-bruised-reed/fullread/crops/` (never /tmp).

## What counts as a difference (list these)
- A wrong, missing or extra word or letter (old spelling is right: hee, bee, sinne, owne, then
  for than; long s is written s; u/v and i/j as printed).
- A wrong, missing or extra stop: , ; : . ? ! ( ) and the hyphen in a compound on one line.
- A wrong word division (two words printed as one or the reverse).
- Italic wrongly marked or missing on a whole word (not on single letters or stops).
- A margin note's text wrong or missing (not its exact position).
- Capitals: only CHRIST/GOD in capitals versus Christ/God, and a capital at a sentence start.

## What does not count (do not list)
- Line breaks and line-end hyphens; the running head, page number, catchword and signature mark.
- The paragraph layout, spacing, and where a margin note sits.
- The page break position (a word or two before or after the page change is fine).

## Output
Write `~/Projects/fgbooks/work/the-bruised-reed/fullread/FROM-TO.jsonl` (your frame range), one
line per difference, as you go:
`{"frame": N, "ours": "…exact words from our text, 3-6 words around the place…", "print": "…the same words as printed…", "kind": "word|punct|italic|note|case|division", "sure": true|false}`
`ours` must be copied exactly from our text (so it can be found), `print` the same span as the page
has it. Write `{"frame": N, "ok": true}` for a page with no differences. Resume from where the
file ends if it already exists.

## Report
When done, return the count of pages read, of differences (by kind), and the doubtful ones.
Touch nothing else. One plain command per tool call; absolute paths.
