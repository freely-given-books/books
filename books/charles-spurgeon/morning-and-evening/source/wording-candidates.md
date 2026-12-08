# Morning and Evening: wording candidates (Classic, stage 4)

The editor asked for "very gentle modernization; Spurgeon is already remarkably current". The machine
pass (`source/transcription/modernize.py`) applied only what EDITION-RULES and All of Grace's approved
table already settle. That means: American spelling; whilst → while and amongst → among (spelling
defaults); the -t verbs smelt → smelled and burnt up → burned up; ere → before, mayhap → perhaps and
ay → yes in Spurgeon's own prose; English money (pence/pounds/farthings → pennies/dollars/pennies, 3
places); spaced dashes; 7 missing final stops; references; drop-cap words in ordinary case.

The editor decided every item on 2026-12-06 (Vikunja card #229): the last column says what was done. Items 1-5 are
rules in `source/transcription/modernize.py` (WORDING, and `--verse-refs` after refstyle for item 1), so a rerun of
`machine_reg.py` keeps them.

| # | Where | Text | Question | Recommendation | Editor 12-06 |
| --- | --- | --- | --- | --- | --- |
| 1 | every verse line (732) | "— Josh 5:12", "— 1 Chr 5:22" | EDITION-RULES gives SBL short names for a standalone reference. The approved layout pages (jan1-spread, jun8-verse) show full names: "— Joshua 5:12", "— 1 Chronicles 5:22". Which is it? | **Full names on the verse line**, as on the approved pages and in the printed book. In-text references keep SBL. A longer reference sometimes wraps whole onto a second line (Jun 8, as approved). The page fit then needs re-checking. | applied (736 verse lines; book names in full) |
| 2 | Evening Nov 24 | "or ere the solemn day shall dawn" | "or ere" is an old doubled form of "ere". Every other "ere" became "before". | **"before the solemn day"**, consistent with the 35 others. | applied |
| 3 | Evening Oct 5 | "“Ay,” rejoined a third" | Inside quoted speech, so the rule left it. The 5 in Spurgeon's own prose became "yes". | **"“Yes,” rejoined a third"**, consistent. | applied |
| 4 | Morning Dec 10 | "to gaze on that blessed face for aye" | "aye" (= forever) now reads as "yes". | **"forever"**. | applied |
| 5 | Morning Mar 19 | "There is no road betwixt my soul and heaven" | betwixt → between? | **"between"**. It has a plain modern form, close to a spelling. | applied (the only "betwixt" in the book) |
| 6 | Morning Mar 18 | "List thee, Little-faith." | "List" (= listen) may read as a noun. | Keep. It is a Bunyan-style address, and the sense is clear from what follows. | kept |
| 7 | 25 places (e.g. Morning Jan 30, Mar 14, Oct 24; Evening May 24 ×4) | "holy in your conversation", "walk and conversation" | "conversation" means conduct (the KJV sense). | Keep. "Walk and conversation" is a set phrase of the period. A Classic keeps it; the Modern will say "conduct". | kept |
| 8 | 5 places (Preface to Evening; Evening Jan 22, Aug 8; Morning Jun 10, Jun 22) | "It is meet that", "made meet for heaven" | "meet" means fitting (Col 1:12). | Keep. These are Scripture echoes. | kept |
| 9 | 4 places (Morning Jan 29; Evening May 15, Jun 1, Jul 20) | "Methinks I" | Archaic, but clear. | Keep. | kept |
| 10 | 3 places (Morning Nov 9, Nov 16, Nov 22) | "and anon lose our hold", "anon he wakes", "anon, another" | anon = soon after / at another time. | Keep. If changed: "soon". | kept |
| 11 | 9 places | "would fain" | fain = gladly. | Keep. | kept |
| 12 | Preface to Evening | "may the Father’s smile be their benison" | benison = blessing. | Keep. It is a deliberate literary word. | kept |
| 13 | Morning Jun 13 | "I cannot drink because I have not five pounds in my pocket" | (applied: "five dollars") The All of Grace money rule. Listed so the editor sees it. | As applied. | kept (as applied) |
| 14 | Evening Feb 11 | "We give to God pence when He deserveth pounds" | (applied: "pennies ... dollars") As item 13. | As applied. | kept (as applied) |
| 15 | Morning Oct 13, Evening May 30 | "as a burnt child dreads fire", "Burnt child, wilt thou play" | The proverb's adjective. It is not an elided verb, so the rule left it. | Keep. | kept |
| 16 | everywhere | nigh, hither, thither, whither, whence, yonder, ofttimes, betimes, wont | Archaic, but understood. | Keep. They are Spurgeon's register, and the Modern will change them. | kept |

Kept by rule, not candidates: Scripture's words and the verse lines ("wist", "anon", "got him out"),
hymns, "the utmost farthing" (Matt 5:26), "ounces of goodness into pounds" (weight), "the quick and
dead", period grammar (hath, thou, -eth), and divine pronouns as printed.
