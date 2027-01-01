"""The outline levels (source/outline.json, then ./fgb outline --write): every numbered paragraph
at the top level, but for the lists Sibbes sets inside a point, read on the 1635 page, which the
outline marks set as (1.) and [1.]:
  ch05  the uses for ministers 1-4 under the first use (the 2 church, 3 magistrates and
        4 private Christians follow at the top level); private Christians' 2-3 under their 4;
        "2. For weaknesses" under 3 (censuring; its 1 is inside that paragraph)
  ch06  the five rules and the eleven signs, under the trial's 1 rules and 2 signs
  ch07  the reasons Secondly-Thirdly under the fourth scruple
  ch13  the caution's 2-4 under the second use (its 1 is "this 1, be remembered")
Run from the books repository's root with colophon's python (remachine.sh)."""
import json, subprocess, sys
from pathlib import Path
W = Path("/home/courtney/Projects/fgbooks/wt-bruised-reed")
B = W / "books/richard-sibbes/the-bruised-reed"
OUT = Path("/home/courtney/Projects/fgbooks/work/the-bruised-reed/outline-tree.json")
LEVELS = {
    "ch05": {2: ("1\\. Divines had need", "2\\. They should take heed", "3\\. We should not thirdly",
                 "4\\. And likewise those are failing", "2\\. Let men take heed", "3\\. Amongst the things"),
             3: ("2\\. Men must not be too",)},
    "ch06": {2: ("1\\. We must have two eyes", "2\\. We must not judge", "3\\. Take heed of false",
                 "4\\. Know (for a ground", "5\\. Grace sometimes", "First, if there be", "Secondly, the least",
                 "Thirdly, where this", "Fourthly, where this", "Fifthly, so far", "6\\. Where fire is", "7\\. Fire, where",
                 "8\\. Fire maketh", "9\\. Fire turneth", "10\\. Sparks", "11\\. Fire worketh")},
    "ch07": {2: ("Secondly, contraries", "Thirdly, the more grace")},
    "ch13": {2: ("2\\. In the course", "3\\. And when we feel", "4\\. Again, remember")},
}
subprocess.run(["./fgb", "outline", "the-bruised-reed", "--json", str(OUT)], cwd=W, check=True,
               stdout=subprocess.DEVNULL)
tree = json.loads(OUT.read_text())
overrides, used = {}, set()
for name, rows in tree.items():
    want = LEVELS.get(name[:4], {})
    for r in rows:
        if not r.get("numbered"):
            continue
        d = 1
        for lv, prefixes in want.items():
            for p in prefixes:
                if r["text"].startswith(p):
                    d = lv; used.add(p)
        overrides[r["key"]] = d
missing = [p for v in LEVELS.values() for ps in v.values() for p in ps if p not in used]
if missing:
    sys.exit(f"levels.py: not found: {missing}")
(B / "source/outline.json").write_text(json.dumps({"overrides": overrides}, indent=1, ensure_ascii=False) + "\n")
subprocess.run(["./fgb", "outline", "the-bruised-reed", "--write"], cwd=W, check=True, stdout=subprocess.DEVNULL)
print(f"outline: {len(overrides)} numbered paragraphs, {sum(1 for d in overrides.values() if d > 1)} set in")

# A chapter that ends inside a set-in list: the TEI runs on into the next chapter's first
# paragraph (one division holds the part), which the extraction then gives its own first-line
# indent (colophon layout.after_level); chapters/typ says the same, so they stay identical.
PAR_INDENT = "#par(first-line-indent: (amount: 12pt, all: true))"
files = sorted((B / "chapters/typ").glob("ch*.typ"))
wrapped = 0
for prev, f in zip(files, files[1:]):
    last = prev.read_text().rstrip().split("\n\n")[-1]
    if not last.startswith("#pad("):
        continue
    blocks = f.read_text().split("\n\n")
    k = next(i for i, b in enumerate(blocks) if not b.startswith(("=", "#align", "//", "#pad", "#par")))
    if k == 1 or blocks[k - 1].startswith(("=", "#align")):
        blocks[k] = f"{PAR_INDENT}[{blocks[k]}]"
        f.write_text("\n\n".join(blocks)); wrapped += 1
print(f"outline: {wrapped} chapters opened after a set-in list")
