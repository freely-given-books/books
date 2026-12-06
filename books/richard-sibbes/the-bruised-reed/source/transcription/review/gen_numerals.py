"""Margin numerals (a margin note that is only a point's number: "1", "2.", "3") in the reading
text: EDITION-RULES 4 drops a note that only repeats the point's number. Where the paragraph does
not open with a number or an ordinal word and the numeral stands in its first line, the number
is moved into the text as the point's printed label ("4. And likewise those are failing");
otherwise the note is dropped. Applied to chapters/typ after the hand edits (remachine.sh)."""
import re
from pathlib import Path
B = Path("/home/courtney/Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/chapters/typ")
NOTE = re.compile(r"#footnote\[(\d+)[.,]?\]")
ORD = re.compile(r"^(\(?\d+[.,)]?|first|secondly|thirdly|fourthly|fifthly|fiftly|sixthly|lastly|again|and (first|secondly|thirdly|fourthly)|\d)", re.I)
# paragraphs whose first margin numeral counts a list inside the paragraph, not the paragraph
# (read on the 1635 page): the numeral is dropped, not moved into the text
DROP = ("This bruised reed is a", "Now for the second", "Two things trouble the peace")
edits = []
for f in sorted(B.glob("*.typ")):
    for para in f.read_text().split("\n\n"):
        if not NOTE.search(para) or para.startswith(("=", "#align", "+", "-")):
            continue
        new = para
        plain = re.sub(r"#footnote\[[^\]]*\]|#emph\[|\]", "", para)
        first = NOTE.search(para)
        lead = ORD.match(plain.strip())
        # the number printed in the text just before the note as well ("so far as. 1 We may"):
        # the note repeats it, and is dropped
        before = re.sub(r"#footnote\[[^\]]*\]|#emph\[|\]", "", para[:first.start()])[-35:]
        inline = re.search(r"(^|[\s,(])" + first.group(1) + r"[.,]?(\s|$)", before) \
            and not re.match(r"And " + first.group(1) + r"\.", plain)    # "And 3. Those": the point's own
        if not lead and first.start() < 150 and not inline and not plain.startswith(DROP):
            new = f"{first.group(1)}\\. " + para[:first.start()] + para[first.end():]
            new = NOTE.sub("", new)
        else:
            new = NOTE.sub("", para)
        if new != para:
            edits.append((para, new))
for f in sorted(B.glob("*.typ")):
    t = f.read_text()
    for old, new in edits:
        if old in t:
            t = t.replace(old, new, 1)
    f.write_text(t)
print(len(edits), "paragraphs;", sum(1 for o, n in edits if not o.startswith(n[:3])), "with a number moved into the text")
