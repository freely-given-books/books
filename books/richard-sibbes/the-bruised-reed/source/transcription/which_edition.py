"""For each passage the 1630 TCP lacks (base-choice/grosart-only.txt), the share of its word
bigrams found in each printing's archive.org OCR: which lifetime edition first has it."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
def norm(t):
    t = t.replace("ſ", "s").lower()
    t = re.sub(r"-\s*\n\s*", "", t)
    t = re.sub(r"[^a-z ]", " ", t)
    out = []
    for w in t.split():
        w = w.replace("v", "u").replace("j", "i").replace("y", "i")
        w = re.sub(r"e$", "", w); w = re.sub(r"(.)\1", r"\1", w); w = w.replace("ck", "c")
        out.append(w)
    return out
eds = ["1630", "1631b", "1631a", "1632", "1635", "1638", "1658"]
grams = {}
for e in eds:
    ws = norm((W / f"sources/djvu-{e}.txt").read_text())
    grams[e] = set(zip(ws, ws[1:]))
passages = [p for p in (W / "base-choice/grosart-only.txt").read_text().split("\n\n") if p.strip()]
print("words  " + "  ".join(f"{e:>5}" for e in eds) + "  start")
rows = []
for p in passages:
    n, t = re.match(r"\[(\d+)\] (.*)", p, re.S).groups()
    ws = t.split()
    bg = list(zip(ws, ws[1:]))
    sc = [sum(b in grams[e] for b in bg) / max(1, len(bg)) for e in eds]
    rows.append((int(n), sc, " ".join(ws[:12])))
    print(f"{int(n):5d}  " + "  ".join(f"{s:5.2f}" for s in sc) + "  " + " ".join(ws[:12]))
