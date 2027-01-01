"""The 1635 margin references are set tight ("Ioh.20. 27.", "Zac.13 9", "Psal.51."): in the reading
text's notes, a space after the book's stop and a stop between chapter and verse, so refstyle can
read them (spacing and punctuation only; the as-printed layer keeps the print's)."""
import re
from pathlib import Path
B = Path("/home/courtney/Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/chapters/typ")
BOOK = r"(?:[1-3] ?)?[A-Z][a-z]{1,6}"
# the 1635 margin's book names, I for J and the old short forms, in the forms refstyle reads
NAMES = [("Iohn", "John"), ("Ioh", "John"), ("Ier", "Jer"), ("Iam", "Jas"), ("Ios", "Josh"),
         ("Iudg", "Judg"), ("Iud", "Jude"), ("Jud,", "Jude"), ("Iob", "Job"), ("Ionas", "Jonah"),
         ("Esay", "Isa"), ("Esa", "Isa"), ("Es", "Isa"), ("Ez", "Ezek"), ("Zach", "Zech"),
         ("Zac", "Zech"), ("Reve", "Rev"), ("Epes", "Eph"), ("Pro,", "Prov."), ("Pro", "Prov"),
         ("Psa", "Ps"), ("Chron:", "Chron."), ("Heb,", "Heb."), ("Phil,", "Phil."), ("Cor,", "Cor."),
         ("Ro,", "Rom."), ("Rō", "Rom")]
n = 0
for f in sorted(B.glob("*.typ")):
    t = f.read_text()
    def fix(m):
        s = m.group(1)
        for a, b in NAMES:
            s = re.sub(rf"(?<![A-Za-z]){a}(?=[.,:]? ?\d)", b, s)
        s = re.sub(rf"\b({BOOK})\.(\d)", r"\1. \2", s)            # Ioh.20 -> Ioh. 20
        s = re.sub(rf"\b({BOOK}) ?(\d+)\.(\d)", r"\1 \2. \3", s)  # 20.27 -> 20. 27
        s = re.sub(rf"\b({BOOK})\.? (\d+) (\d+)\b", r"\1. \2. \3", s)  # Zac 13 9 -> Zac. 13. 9
        return "#footnote[" + s + "]"
    new = re.sub(r"#footnote\[([^\[\]]*)\]", fix, t)
    if new != t:
        n += sum(1 for a, b in zip(re.findall(r"#footnote\[[^\[\]]*\]", t), re.findall(r"#footnote\[[^\[\]]*\]", new)) if a != b)
        f.write_text(new)
print("reference notes respaced:", n)
