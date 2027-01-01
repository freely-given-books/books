"""The 1635 additions as reading jobs: each region the TCP lacks (decide.json kind 'addition', and a
few hand-picked), with the words just before and after it, the frames, and Kraken's reading."""
import json, sys
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
import tcptok
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
d = json.loads((W / "t1635/decide.json").read_text())
pages = {p["frame"]: p for p in json.loads((W / "t1635/ocr.json").read_text())}
order = [(p["frame"], k) for p in sorted(pages.values(), key=lambda p: p["frame"]) for k in range(len(p["words"]))]
pos = {x: n for n, x in enumerate(order)}
EXCLUDE = {43, 44, 45, 46, 47, 48, 49, 50, 51}
specs = []
for r in d["regions"]:
    if r["kind"] != "addition" or r["frames"][0] in EXCLUDE or len(r["ocr"]) < 9:
        continue
    a = pos[tuple(r["ocr"][0])]; b = pos[tuple(r["ocr"][-1])]
    w = lambda n: pages[order[n][0]]["words"][order[n][1]]["s"]
    specs.append(dict(id=f"a{len(specs) + 1:02d}", frames=sorted({order[n][0] for n in range(a, b + 1)}),
                      before=" ".join(w(n) for n in range(max(0, a - 8), a)),
                      kraken=" ".join(w(n) for n in range(a, b + 1)),
                      after=" ".join(w(n) for n in range(b + 1, min(len(order), b + 9))),
                      tcp_replaced=r["tcp"], toks=r["toks"], ocr=r["ocr"]))
(W / "t1635/additions/specs.json").write_text(json.dumps(specs, ensure_ascii=False, indent=1))
for s in specs:
    print(s["id"], s["frames"], len(s["kraken"].split()), "| before:", s["before"][-50:], "| after:", s["after"][:40])
