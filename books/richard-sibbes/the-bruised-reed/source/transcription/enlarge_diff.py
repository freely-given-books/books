"""Measure what the later lifetime text (Grosart's reprint of 1635, with his notes of B 1631)
has that the 1630 TCP lacks: word-level alignment on normalized words."""
import re, sys, difflib
from pathlib import Path
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed/sources"
x = (W / "tcp-A12171/A12171.xml").read_text()
body = x[x.find('type="to_the_reader"'):]
body = re.sub(r'<div[^>]*type="table_of_contents".*?</div>', ' ', body, flags=re.S)
body = re.sub(r'<note.*?</note>', ' ', body, flags=re.S)
body = re.sub(r'<g ref="char:EOLhyphen"/>', '', body)
body = re.sub(r'<[^>]+>', ' ', body)
g = (W / "grosart-br.txt").read_text()
# drop footnote lines and running heads
lines = []
for ln in g.splitlines():
    s = ln.strip()
    if re.match(r"^[*†‡§|f1tJ]\s*['‘«<•]", s) or re.search(r"in  A|in  B|added", s): continue
    if re.match(r"^\d*\s*THE  B.UISED", s) or re.match(r"^THE  B.UISED.*\d+$", s): continue
    lines.append(ln)
g = "\n".join(lines)
g = re.sub(r"-\s*\n\s*", "", g)
g = re.sub(r"\[CHAPTER[^\]]*\]", " ", g, flags=re.S)
def norm(t):
    t = t.replace("ſ", "s").lower()
    t = re.sub(r"[^a-z ]", " ", t)
    out = []
    for w in t.split():
        w = w.replace("v", "u").replace("j", "i").replace("y", "i")
        w = re.sub(r"e$", "", w); w = re.sub(r"(.)\1", r"\1", w)
        w = w.replace("ck", "c")
        out.append(w)
    return out
a = norm(body); b = norm(g)
print("1630 words", len(a), "Grosart words", len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
gtoks = g.split()
adds = []; dels = []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op in ("insert", "replace") and (j2 - j1) >= 8 and (j2-j1) > 2*(i2-i1):
        adds.append((j2 - j1, " ".join(b[j1:j2])))
    if op in ("delete", "replace") and (i2 - i1) >= 8 and (i2-i1) > 2*(j2-j1):
        dels.append((i2 - i1, " ".join(a[i1:i2])))
print("Grosart-only runs >=8 words:", len(adds), "words", sum(n for n, _ in adds))
print("1630-only runs >=8 words:", len(dels), "words", sum(n for n, _ in dels))
out = W.parent / "base-choice"
out.mkdir(exist_ok=True)
(out / "grosart-only.txt").write_text("\n\n".join(f"[{n}] {t}" for n, t in adds))
(out / "1630-only.txt").write_text("\n\n".join(f"[{n}] {t}" for n, t in dels))
print("ratio", sm.ratio())
