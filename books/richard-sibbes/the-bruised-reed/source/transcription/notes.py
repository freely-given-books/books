"""Step 6: the margin notes. Each TCP note matched to a margin line of the 1635 page where its
anchor word fell (Kraken's margin lines, joined when a note runs over several); 1635 margin lines
no TCP note matches are listed as new notes, each with the body word printed beside its first line.
Out: t1635/notes.json"""
import difflib, json, re, sys
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
import tcptok, ocrpages
from align import norm

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
root = etree.parse(str(W / "t1635/a1630-norm.xml")).getroot()
toks = tcptok.tokens(root)
pages = {p["frame"]: p for p in json.loads((W / "t1635/ocr.json").read_text())}
ops = json.loads((W / "t1635/align.json").read_text())
pair = {}
for o in ops:
    if o["op"] == "equal" or (o["op"] == "replace" and len(o["t"]) == len(o["o"])):
        for ti, fk in zip(o["t"], o["o"]):
            pair[ti] = tuple(fk)
skip = set(json.loads((W / "t1635/skip-frames.json").read_text()))

# margin blocks per frame: consecutive margin lines close together joined
blocks = {}
for f in ocrpages.frames():
    if f in skip:
        continue
    pg = ocrpages.page(f)
    ls = sorted(pg["margin_lines"], key=lambda l: l["base"])
    out = []
    for l in ls:
        txt = " ".join(w["s"] for w in l["words"])
        if out and l["y"] - out[-1]["y1"] < 0.9 * l["h"] and abs(l["x"] - out[-1]["x"]) < 200:
            out[-1]["text"] += " " + txt; out[-1]["y1"] = l["y"] + l["h"]
        else:
            out.append(dict(text=txt, x=l["x"], y=l["y"], y1=l["y"] + l["h"]))
    blocks[f] = out

# TCP notes, each with the paired body word before it
notes = {}
last_w = None
for t in toks:
    if t["stream"] == "body" and t["kind"] == "w":
        last_w = t["i"]
    elif t["stream"].startswith("note:"):
        n = notes.setdefault(t["stream"], dict(stream=t["stream"], words=[], anchor=last_w,
                                                el=None, div=t["div"]))
        n["words"].append(t["s"])


def nearest_frame(ti):
    k = ti
    while k is not None and k >= 0:
        if k in pair:
            return pair[k]
        k -= 1
    return None


used = set()
res = []
for s, n in notes.items():
    text = " ".join(n["words"])
    fk = nearest_frame(n["anchor"]) if n["anchor"] is not None else None
    best = (0, None)
    if fk:
        for f in (fk[0], fk[0] + 1, fk[0] - 1):
            for bi, b in enumerate(blocks.get(f, [])):
                r = difflib.SequenceMatcher(None, norm(text), norm(b["text"])).ratio()
                if r > best[0]:
                    best = (r, (f, bi))
    if best[1] and best[0] >= 0.5:
        used.add(best[1])
    res.append(dict(stream=s, tcp=text, anchor=n["anchor"], frame=fk[0] if fk else None,
                    match=best[1], score=round(best[0], 2),
                    k=blocks[best[1][0]][best[1][1]]["text"] if best[1] else None))
new = []
for f, bs in blocks.items():
    for bi, b in enumerate(bs):
        if (f, bi) not in used and re.search(r"[A-Za-z]{2,}|\d", b["text"]):
            new.append(dict(frame=f, block=bi, text=b["text"], y=b["y"]))
(W / "t1635/notes.json").write_text(json.dumps(dict(tcp=res, new=new), ensure_ascii=False, indent=0))
from collections import Counter
print("TCP notes", len(res), "matched >=0.5:", sum(1 for r in res if r["score"] >= 0.5),
      "; unmatched 1635 margin blocks:", len(new))
