"""Rough gauge: the TCP body words against Kraken's plain text (head and catchword lines dropped)."""
import difflib, re, sys
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
import tcptok
from align import norm
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
root = etree.parse(str(W / "t1635/a1630-norm.xml")).getroot()
tw = [t for t in tcptok.tokens(root) if t["stream"] == "body" and t["kind"] == "w"]
ow = []
for p in sorted((W / "ocr-1635/kraken/pages").glob("*.txt")):
    L = p.read_text().splitlines()
    if len(L) > 3: L = L[1:-1]
    txt = re.sub(r"¬\s*\n", "", "\n".join(L))
    for w in re.findall(r"[\w̃̄]+", txt):
        ow.append((int(p.stem), w))
a = [norm(t["s"]) for t in tw]; b = [norm(w) for _, w in ow]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
from collections import Counter
c = Counter(); exact = 0; varpairs = Counter()
for op, i1, i2, j1, j2 in sm.get_opcodes():
    c[op] += max(i2 - i1, j2 - j1)
    if op == "equal":
        for d in range(i2 - i1):
            x = tw[i1 + d]["s"]; y = ow[j1 + d][1]
            if x == y: exact += 1
            else: varpairs[(x, y)] += 1
print(len(a), len(b), dict(c), "exact", exact, "norm-equal but different", sum(varpairs.values()))
for k, v in varpairs.most_common(60): print(v, k)

print("\nINSERTS >= 8 words (frame: text)")
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op in ("insert", "replace") and (j2 - j1) >= 8 and (j2 - j1) > 2 * (i2 - i1):
        print(f"[{j2-j1}] f{ow[j1][0]}-f{ow[j2-1][0]} after TCP '{' '.join(t['s'] for t in tw[max(0,i1-4):i1])}': {' '.join(w for _, w in ow[j1:j1+18])}")
