# On the Incarnation (with Against the Heathen): proofreading report

2026-12-28; both editions (Classic 59,870 words with Robertson's introductions and notes, Modern 53,356). Outputs: `work/church-fathers/athanasius/proof/`.

| step | Classic | Modern |
| --- | --- | --- |
| Word slips: Qwen 4 (`./fgb proof`) | 18 flags: 1 corrected, 17 are as printed in 1892 | 8 flags: 2 reworded, 6 right as they stand |
| Gap marker: Qwen 4 (`./fgb gapmark`); the top 15% of sentences by words, read | 122 sentences | 185 sentences: nothing to correct |
| Random 5% of the rest (seed 1228), read | 180 sentences | 110 sentences: nothing to correct |
| A second random 5% (seed 4242), read | 158 sentences | 107 sentences: nothing to correct |
| Bible references with a quotation (`refs.py --quotes`) | 130: none missing, none weak | the few weak ones are quotations from the Greek Old Testament, or in the author's own form |

The model stopped once for want of memory in the Classic's gap marker; those files were run again, and every file has a result.

## Corrected in the Classic

- A slip of the 1892 print itself, *On the Incarnation* 42:4: "light and movement and light" → "life" (Greek ζῆν); in `SOURCES.md`.
- The rest are slips of the typed text we started from, corrected from the 1892 page:
- Greek in the notes, garbled in the typed text: ἀΰλως and ἄϋλα, τριταίῳ, ὑπεράϋλον (twice) and ὑπεραΰλως; two loose breathings joined to their letters: Ἴσις, Ἑλλὰς.
- "toute Francaise" → "toute Française".

## Reworded in the Modern

- *Against the Heathen* 10: "the gods talked of everywhere" → "the gods who are talked of everywhere".
- *On the Incarnation* 49: "do the gods they have not keep reverence for him" → "do their own gods not keep reverence for him".

## Flagged in the Modern, and right as they stand

- "and they worship it" (Isa 44:19 in the Greek Old Testament changes from "he" to "they"); "after he has reasoned, he has reasoned again"; "what is consistent with God's being true to his word. that God should prove true" (a note's text run into the sentence); "is Maker and Lord"; "even though it is created"; "+" beside "you" is the mark of the plural.
