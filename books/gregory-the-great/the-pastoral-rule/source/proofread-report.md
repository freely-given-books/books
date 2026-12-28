# The Pastoral Rule: proofreading report

2026-12-28; both editions, Barmby's preface included (Classic 67,864 words, Modern 66,720). Outputs: `work/church-fathers/gregory-pastoral/proof/`.

| step | Classic | Modern |
| --- | --- | --- |
| Word slips: Qwen 4 (`./fgb proof`) | 714 passages, none unanswered; 22 flags: 7 corrected, 15 are Barmby's own words | 712 passages, none unanswered; 20 flags: 6 reworded, 14 right as they stand |
| Gap marker: Qwen 4 (`./fgb gapmark`); the top 15% of sentences by words, read (seed 1228) | 157 sentences: the wrong name of a book in a reference, five places | 289 sentences: nothing to correct |
| Random 5% of the rest (seed 1228), read | 128 sentences: nothing to correct | 142 sentences: nothing to correct |
| A second random 5% (seed 4242), read | nothing to correct | nothing to correct |
| Bible references with a quotation (`refs.py --quotes`): 429 in both | none weak; 12 "missing" are right: the Apocrypha, and Psalms by the Latin numbers | |

Every flag of the Classic was settled on two scans of the 1895 printing, by their machine reading.

## Corrected in the Classic

- Slips of the typed text we started from, against the 1895 pages: "the law of Christ", "If I be righteous", "twice dyed scarlet",
  "severs the bond", "addressed to many at once" (III.36).
- Ecclesiasticus 7:14, 10:9, 10:13, 11:10 and 12:4 had been labelled Ecclesiastes by our own reference tool
  (`colophon/refs.py` takes "Ecclus" for Ecclesiastes where the chapter exists there). Barmby has "Ecclus." in all five.

## Reworded in the Modern

- I.3 "at a loss to his own weary army" → "with loss to"; II.7 "those under them" → "those who follow", and "made clear" →
  "made it clear"; III.9 "rein itself in within" → "hold itself in check within"; III.11, the hedgehog, "seen all together …
  lost all together"; III.27 "what others carry of his" → "have to bear from him".

## Flagged, and right as they stand

- Classic, Barmby's words in 1895: "so to be understood and edify"; "Hence him He turned"; "the doing of by showing"; "being pander
  to desire"; "seeming frugal in expenditure"; "to how great slips of ruin"; "occasion of impatience"; "to love what they were made";
  "is it said by the divine voice"; "avoid lapse into sin"; "cleanse away by no bewailings"; "sin of deed"; "is reserved them".
- Modern: "Masters too are to be admonished that they are proud against God" (Gregory's sense: they are proud, if they do not
  see their equals); "when guilt is hidden, it is driven away" (his point: shame at being seen leads to shame at being);
  "punishments then" (then, against now); "+" beside "you" is the mark of the plural.
