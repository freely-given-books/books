"""Step 7b: after the first build, the punctuation where Kraken and Tesseract still agree against
the transcription (t1635/recheck-decide.json, made by align.py + decide.py run on it) is set to
theirs: the leftovers of the passes (doubled stops where a region and a punctuation edit met).
Rewrites t1635/bruised-reed-1635.tcp.xml."""
import json, sys
from collections import defaultdict
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
import tcptok
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
src = W / "t1635/bruised-reed-1635.tcp.xml"
tree = etree.parse(str(src)); toks = tcptok.tokens(tree.getroot())
d = json.loads((W / "t1635/recheck-decide.json").read_text())
edits = defaultdict(list); n = 0
for p in d["punct"]:
    if p["verdict"] != "ocr2":
        continue
    a, b = toks[p["after"]], toks[p["before"]]
    mids = [t for t in toks[a["i"] + 1:b["i"]] if t["kind"] == "p" and t["stream"] == "body"]
    if any(t["node"] is not a["node"] or t["attr"] != a["attr"] for t in mids) or (mids and b["node"] is not a["node"]):
        continue
    k = p["kraken"]
    if "." in k and "." not in p["tcp"] and b["s"][:1].islower():
        continue          # a speck the OCRs both read as a stop before a lower-case word
    if "(" in k or ")" in k:
        continue
    key = (id(a["node"]), a["attr"])
    for t in mids:
        edits[key].append((a["node"], a["attr"], t["a"], t["b"], ""))
    edits[key].append((a["node"], a["attr"], a["b"], a["b"], k))
    n += 1
for key, ops in edits.items():
    node, attr = ops[0][0], ops[0][1]
    s = node.text if attr == "text" else node.tail
    for _, _, x, y, rep in sorted(ops, key=lambda o: (o[2], o[3]), reverse=True):
        s = s[:x] + rep + s[y:]
    if attr == "text":
        node.text = s
    else:
        node.tail = s
tree.write(str(src), encoding="utf-8", xml_declaration=True)
print("punctuation set from the OCRs:", n)
