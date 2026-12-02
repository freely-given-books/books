"""The print's point numbers in the reading text (the editor, 2026-12-01: "pp. 41-48 run 1, 2, 4").
Read on the 1635 page: where a margin note gives a point's number together with its label
("3. Doubtfull disputes."), the number goes on its paragraph as the point's mark ("3\\. We should
not thirdly ...") and the note keeps only its label; a number Sibbes prints at a paragraph's
start without a stop ("2 This showeth") gets its stop, so the outline marks count it; a number
whose point starts inside a paragraph is set there in the text, as Sibbes sets his own ("As,
1. Such as"). Applied after the hand edits (review/edits_*.py), before gen_numerals.py; the
as-printed layer keeps the notes as printed."""
import re
from pathlib import Path
B = Path("/home/courtney/Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/chapters/typ")

EDITS = [
    # ch01: the reasons for bruising (frame 62): 1 before conversion, 2 after
    ("This bruising is#footnote[1] required before conversion,#footnote[Why bruising is requisite, 1 Before conversion.]",
     "1\\. This bruising is required before conversion,#footnote[Why bruising is requisite. Before conversion.]"),
    ("Nay, after conversion#footnote[2 After conversion.]", "2\\. Nay, after conversion#footnote[After conversion.]"),
    # ch05: the uses for ministers (1-4), then 2 the church, 3 magistrates, 4 private Christians
    ("We should not thirdly rack their wits with#footnote[3.Doubtful disputes.]",
     "3\\. We should not thirdly rack their wits with#footnote[Doubtful disputes.]"),
    ("So in the censures of the#footnote[2 For the Church in censures.]",
     "2\\. So in the censures of the#footnote[For the Church in censures.]"),
    ("As for civil magistrates,#footnote[3 For civil Magistrates.]",
     "3\\. As for civil magistrates,#footnote[For civil Magistrates.]"),
    ("In the last place, there is#footnote[4 For private christians.]",
     "4\\. In the last place, there is#footnote[For private Christians.]"),
    # censuring (frame 136): its first branch starts inside the paragraph, the second is a paragraph
    ("temptations. Some will#footnote[1 For the use of indifferent things.]",
     "temptations. 1. Some will#footnote[For the use of indifferent things.]"),
    ("Men must not be too#footnote[2\\. For weaknesses.]", "2\\. Men must not be too#footnote[For weaknesses.]"),
    # ch06: the trial, 1 rules, 2 signs
    ("These things premised#footnote[2\\. Particular signs to know if we be smoking Flax.]",
     "2\\. These things premised#footnote[Particular signs to know if we be smoking Flax.]"),
    # ch06: the sixth sign has no number or break on the page (frame 162, p. 110: "lets sin lye
    # quiet. Where fire is in any degree"); the editor, 2026-12-01: add (6.) so the signs run 1-11
    ("lets sin lye quiet. Where fire is in any degree,", "lets sin lye quiet.\n\n6\\. Where fire is in any degree,"),
    # ch11: the sixth and seventh offenders
    ("Again, considering this#footnote[6.]", "6\\. Again, considering this"),
    ("This mercy#footnote[Rom 12:1.] of Christ likewise should#footnote[7.]",
     "7. This mercy#footnote[Rom 12:1.] of Christ likewise should"),
    # ch13: the caution's first point is "this 1, be remembered"
    ("So that#footnote[1 Caution]", "So that#footnote[Caution.]"),
    # ch15: the answers to "I seem to stand at a stay"
    ("Grace (as the seed in the#footnote[#emph[Ans.] 1]", "1\\. Grace (as the seed in the#footnote[#emph[Ans.]]"),
    ("Sometimes victory is#footnote[#emph[An.] 2.]", "2\\. Sometimes victory is#footnote[#emph[An.]]"),
]

STOPLESS = re.compile(r"^(\d)(#footnote\[\d\.?\])? (?=(#emph\[)?[A-Z])", re.M)

bad = 0
texts = {f: f.read_text() for f in sorted(B.glob("*.typ"))}
for old, new in EDITS:
    hits = [f for f, t in texts.items() if old in t]
    if len(hits) != 1 or texts[hits[0]].count(old) != 1:
        print("not applied:", old[:60]); bad += 1; continue
    texts[hits[0]] = texts[hits[0]].replace(old, new)
n = 0
for f, t in texts.items():
    t, k = STOPLESS.subn(lambda m: m.group(1) + "\\. ", t)
    n += k
    f.write_text(t)
print(f"{len(EDITS) - bad} numbers set from the notes, {bad} not applied; {n} printed numbers given their stop")
