# Classic faults found by the Modern drafting, each checked on the Christian History page image (2026-12-05)

Durable in `emit_letter.py` (a rebuild keeps them). Rule: where the page shows a printer's slip or an 1744 form, the as-printed layer keeps the print and the reading text gets the correction (orig/reg resp=editor); where our transcription was wrong, it is fixed in the emit.

Printer's slips (the print has the stop; page crops viewed at 400 ppi):
- "Priviledges. Rights" (No. 47 p. 8, covenant): the page has a full stop and a capital R, a slip for a comma. As printed kept; reading text "privileges, rights" (nouns lower, spelling "privileges").
- "an Hope. or Opinion" (No. 48 p. 2): the page has a small low mark after "Hope" and a lowercase "or". Kraken and Tesseract both read a full stop; the mark could be a worn comma. Either way the sense wants a comma: as printed kept ".", reading text "hope, or opinion". "an Hope" itself is the print's wording, kept.
- "former Part of it. in the-Years 1740" (No. 48 p. 3): full stop and lowercase "in" on the page, and a raised hyphen-like mark in "the-Years". As printed kept; reading text "of it, in the years 1740".

1744 spellings (reading text gives today's word):
- "least" for lest ("afraid least there be", No. 48 p. 4): the page has "leaſt". Reading text "lest".
- "loose" for lose ("and loose our Resolutions", No. 48 p. 2): the page has "looſe". Reading text "lose".
- "then here" for than ("commotion then here", No. 48 p. 3): the page has "then here,". "here" is right (more commotion than here). Reading text "than here".

A past form:
- "soon become very apparent" (No. 47 p. 5): the page has "ſoon become". "Become" as a past tense is old usage but reads as a slip today (Satan took the advantage, and his interposition soon became apparent). Reading text "soon became"; as printed kept. For the editor: if you would rather keep the old form, remove that one _ed in emit_letter.py.

Our transcription was wrong (fixed at the emit):
- "affair],wherein" and "youth],do": the print has the comma set tight against the italic word (Affair,whe...), the reader's draft lost the thin space. Now ", wherein" and ", do".
- A quotation mark that opens a page ("\" AND if any of us...", "\" We also promise...") kept a stray space after it because the page marker stood before it; emitlib now strips it.
- Dateline "NORTHAMPTON, Decemb." / "12. 1743.": the print breaks it over two lines. Now one `<dateline>` (emitlib joins consecutive datelines; the capitals no longer defeat the dateline test). The Narrative's "Northampton, Nov." / "6. 1736." closer also became one line.

Doubled-word trap: a bare word inside an editor `<choice>` gets the build's spelling/capital choice wrapped around it and doubles ("Andand", "Peoplespeople's"). Every editor choice here spans the word before and after the changed word. `work/surprising-work/scripts/doubled.py` checks every Edwards book for it.
