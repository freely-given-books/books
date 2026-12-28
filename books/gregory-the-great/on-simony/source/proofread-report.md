# On Simony: proofreading report

2026-12-28; both editions, notes included (Classic 33,346 words, Modern 34,448). Outputs: `work/church-fathers/gregory-simony/proof/`.

| step | Classic | Modern |
| --- | --- | --- |
| Word slips: Qwen 4 (`./fgb proof`) | 359 passages, none unanswered; 7 flags: 2 corrected, 5 right as they stand | 385 passages, none unanswered; 4 flags: 1 reworded, 3 right as they stand |
| Gap marker: Qwen 4 (`./fgb gapmark`); the top 15% of sentences by words, read (seed 1228) | 80 sentences: nothing to correct | 129 sentences: 1 reworded |
| Random 5% of the rest (seed 1228), read | 70 sentences: nothing to correct | 66 sentences: nothing to correct |
| A second random 5% (seed 4242), read | 62 sentences: nothing to correct | 64 sentences: nothing to correct |
| Search for split and doubled words | 1 more split word, corrected | nothing to correct |
| Bible references with a quotation (`refs.py --quotes`): 48 | 2 weak and 3 "missing", all right: Psalm 68:4 and 68:10 in the wording of the Latin Bible, Psalm 21:20 by the Latin number, and Ecclesiasticus 34:20 and 41:14 | |

The flags of the Classic were settled on the machine readings of the scans: two of Barmby's volumes, one of Boyle's homily.

## Corrected in the Classic

- Two words split where a page of the print turns: "what soever" → "whatsoever" (the homily, 6), "ob servance" → "observance"
  (a letter of 601).
- A slip of the print, in a note of Barmby's: "the pall for the bishop Autun" → "the bishop of Autun".

## Reworded in the Modern

- "even by being a trouble to them" → "even by being troublesome" (to Queen Brunhild: it is she who is pressed).
- "through him without whom we can rise to do nothing" → "without whom we cannot rise to do anything".

## Flagged, and right as they stand

- Classic, the translators' own words as printed: "for sake of a recompense" (Boyle); "or from virgins who are veiled"; "his whole
  substance were there anything for the sustenance"; "we no less refuse not what is customary" (Barmby). The doubled name
  "Cyriacus" is the word and the first word of its note, side by side only in the text given to the model.
- Modern: "+" beside "you" is the mark of the plural (three times).
