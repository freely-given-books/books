# Classic faults found by the Modern drafting, each checked on the Boston 1738 page image (2026-12-05)

Durable in `emit_fn.py` (a rebuild keeps them). Rule: where the page shows a printer's slip, the as-printed layer keeps it and the reading text gets the correction (orig/reg resp=editor); where our transcription was wrong, it is fixed at its source (read/filled/b-NN.filled.json) and re-emitted.

Our transcription was wrong (fixed at the source):
- Scan p. 38 line 36: print "Depravity,& Deadness" (comma touching the word); we had " ,&". Now "Depravity, & Deadness".
- Scan p. 49 line 40: the print has long-s "ſelf" ("self condemned as guilty of Death"); we had "felt". Now "self condemned"; reading text "self-condemned" (hyphen lost in the gutter or not printed).
- Scan pp. 8 and 9: the italic run was closed early inside the hyphenated words "Cir-cumstances" and "Wednes-day" (the whole word is italic in the print, like the line above); the two halves are joined in the emit. Not rechecked on the image line by line (the page crop could not be located twice); decided from the italic run on both neighbouring lines.
- Scan p. 69: "Messi" is what the page has (Messi., Messieurs); the print has no stop. Reading text "Messrs."
- Scan p. 58 "most illustrious Works," is what the page prints (not "Marks"). No change.
- "BLESS- ED" (scan p. 82): the word is split over a line end in the print; joined as BLESSED in the reading text.

Printer's slips (print kept, reading text corrected):
- "Take the Town is general" (p. 19): is -> in.
- "one so every young" (p. 10): so every -> so very.
- "they begin as first" (p. 35): as -> at.
- "relief their." (p. 74): their -> there.
- "to consider with a miserable Condition" (p. 75; a pencil word is scribbled over "with" on the scan): with -> what.
- "where in a Room" (p. 87): where -> were.
- "Owen. who" (p. 69): the stop is a damaged comma; reading text "Owen, who".
- "their Thoughts so such and such Passages" (p. 41): so -> to (already marked [[sic]]).
- Stray marks printed: "is a. Conviction" (p. 45), "for. the least Sin" (p. 45), "Adam's, Sin" (p. 74), "'and the Love" (p. 41): dropped in the reading text.
- Missing apostrophes: "others Affairs" (p. 91) -> others'; "Peoples Lives" (p. 9) and "Peoples Minds" (p. 91) -> People's.

1738 spellings (reading text gives today's word): "then" for than (Narrative, "speak freely of her then of living Instances"); "here" for hear (p. 82); "wreathing" for writhing (p. 82).

Build faults (reading text):
- "The Revd. And worthy" (capital after the abbreviation): lowercase "and" kept through an explicit editor reg.
- "&c. Were" after the italic list (p. 51): lowercase kept the same way.
- "Feb. 11: 1728 9" (p. 19): the reading text is "Feb. 11, 1728/9" (Old Style year).
- "Rev. iii.20." (p. 86): reading text "Rev 3:20."
- "Psalm 78. 34.—36 When" (Boston ministers' preface, p. 12): reading text "Ps 78:34–36", "When" kept capital.
- "i e." (p. 75): reading text "i.e."

Left as printed, for the editor: Phebe's "SUP WITH GOD" (p. 86) is a quotation of the print's capitals (Rev 3:20 "sup with him"), unchanged. No paragraph ending without its stop was found in the Narrative (the six dropped stops are already supplied); the two missing-period paragraphs the Modern drafting named were not located in the emit (a scan of every paragraph end found none).

Doubled words from the last emit (fixed 2026-12-05): "The Revd. And worthy" came out "Andand", and "Peoples Lives" / "Peoples Minds" came out "Peoplespeople's". Cause: an editor choice around a bare word is wrapped again by the build's own spelling/capital choice. Now each choice spans the neighbouring word ("Revd. and worthy", "Peoples Lives", "Peoples Minds"). Check: work/surprising-work/scripts/doubled.py (copy in source/transcription/) over every Edwards book, typ and modern.
- 2026-12-05: reading text: spaces inside parentheses closed up ("( though too rashly )" → "(though too rashly)", 12 places; the print spaces them); full stop supplied after "after God and Christ" before "Several of our young children" (the print drops it), as the 12-06 supplied-stop decision.
