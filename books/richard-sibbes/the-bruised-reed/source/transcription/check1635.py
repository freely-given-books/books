"""The 1635 transcription against Kraken's reading again: what still differs (after canon), as a
measure and a list to look at. Out: t1635/check-vs-kraken.txt"""
import difflib, json, sys
from collections import Counter
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
import tcptok
from decide import canon, fs
from align import norm
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
root = etree.parse(str(W / "t1635/bruised-reed-1635.tcp.xml")).getroot()
toks = [t for t in tcptok.tokens(root) if t["stream"] == "body" and t["kind"] == "w" and t["div"] not in ("table_of_contents", "title_page")]
pages = json.loads((W / "t1635/ocr.json").read_text())
ow = [(p["frame"], w) for p in pages for w in p["words"]]
a = [norm(t["s"]) for t in toks]; b = [norm(w["s"]) for _, w in ow]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
c = Counter(); lines = []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == "equal":
        for d in range(i2 - i1):
            x, (f, w) = toks[i1 + d], ow[j1 + d]
            if canon(x["s"]) != canon(w["s"]) and fs(canon(x["s"])) != fs(canon(w["s"])):
                c["form"] += 1
                lines.append(f"form f{f}: ours {x['s']!r} kraken {w['s']!r} tess {w['t']!r}")
    else:
        c[op] += max(i2 - i1, j2 - j1)
        lines.append(f"{op} f{ow[j1][0] if j1 < len(ow) else '?'}: ours {' '.join(t['s'] for t in toks[i1:i2])!r} kraken {' '.join(w['s'] for _, w in ow[j1:j2])!r}")
print(len(a), len(b), dict(c))
(W / "t1635/check-vs-kraken.txt").write_text("\n".join(lines))
