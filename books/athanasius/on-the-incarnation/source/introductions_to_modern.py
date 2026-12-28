"""Robertson's two introductions stand in both editions, word for word; the Modern leaves out the tables of
contents at their ends, which name the Classic's sections. This copies them from chapters/typ to
chapters/modern. Run after a change to them: python3 source/introductions_to_modern.py"""
from pathlib import Path

B = Path(__file__).resolve().parent.parent
for name, title, end in (
    ("introduction-heathen", "Introduction to Against the Heathen", "The contents of the #emph[contra Gentes]"),
    ("introduction-incarnation", "Introduction to On the Incarnation", "Synopsis of the Treatise."),
):
    head, body = (B / f"chapters/typ/{name}.typ").read_text(encoding="utf-8").split("\n", 1)
    assert head.startswith("== Robertson’s Introduction"), head
    assert body.count(end) == 1, name
    body = body[:body.index(end)].rstrip() + "\n"
    (B / f"chapters/modern/{name}.typ").write_text(
        f"== {title}\n\n#align(center)[#emph[Archibald Robertson, 1892]]\n{body}", encoding="utf-8")
