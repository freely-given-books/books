"""Step 5: the regions the word-for-word pass could not settle (decide.json kinds small, missing,
space-case): where on the 1635 page each one sits (the lines from the paired word before it to the
paired word after it), as crops to read. Out: t1635/regions.json; t1635/regions/rNNNN.png"""
import json, sys
from pathlib import Path
from lxml import etree
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import tcptok

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
root = etree.parse(str(W / "t1635/a1630-norm.xml")).getroot()
toks = tcptok.tokens(root)
body = [t for t in toks if t["stream"] == "body" and t["kind"] == "w"]
bpos = {t["i"]: n for n, t in enumerate(body)}
pages = {p["frame"]: p for p in json.loads((W / "t1635/ocr.json").read_text())}
ops = json.loads((W / "t1635/align.json").read_text())
pair = {}
for o in ops:
    if o["op"] == "equal" or (o["op"] == "replace" and len(o["t"]) == len(o["o"])):
        for ti, fk in zip(o["t"], o["o"]):
            pair[ti] = tuple(fk)
d = json.loads((W / "t1635/decide.json").read_text())
specs = json.loads((W / "t1635/additions/specs.json").read_text())
spec_first = {s["before"] + "|" + s["after"] for s in specs}
(W / "t1635/regions").mkdir(exist_ok=True)


def neighbour(n, step):
    """The nearest body word from position n (step -1 or +1) that is paired with Kraken."""
    while 0 <= n < len(body):
        if body[n]["i"] in pair:
            return pair[body[n]["i"]]
        n += step
    return None


out = []
for n, r in enumerate(d["regions"]):
    if r["kind"] not in ("small", "missing", "space-case"):
        continue
    if r["toks"]:
        a, b = bpos[r["toks"][0]], bpos[r["toks"][-1]]
    elif r["anchor"] is not None:
        a = bpos[r["anchor"]] + 1; b = a - 1      # an insertion after the anchor word
    else:
        continue
    pre, post = neighbour(a - 1, -1), neighbour(b + 1, 1)
    if pre is None or post is None:
        continue
    key = f"t{r['toks'][0]}" if r["toks"] else f"a{r['anchor']}"
    divs = {toks[i]["div"] for i in r["toks"]} | ({toks[r["anchor"]]["div"]} if r["anchor"] is not None else set())
    item = dict(n=n, key=key, toc="table_of_contents" in divs or "title_page" in divs, kind=r["kind"], tcp=r["tcp"], kraken=r["kraken"], toks=r["toks"], ocr=r["ocr"],
                pre=pre, post=post,
                ctx_before=" ".join(x["s"] for x in body[max(0, a - 4):a]),
                ctx_after=" ".join(x["s"] for x in body[b + 1:b + 5]))
    crops = []
    for f in sorted({pre[0], post[0]}):
        ws = pages[f]["words"]
        k0 = pre[1] if f == pre[0] else 0
        k1 = post[1] if f == post[0] else len(ws) - 1
        boxes = [ws[k]["lbox"] for k in range(k0, k1 + 1)] + [ws[k]["lbox0"] for k in range(k0, k1 + 1) if ws[k].get("lbox0")]
        x0 = min(bx[0] for bx in boxes); y0 = min(bx[1] for bx in boxes)
        x1 = max(bx[2] for bx in boxes); y1 = max(bx[3] for bx in boxes)
        if y1 - y0 > 1200:
            y1 = y0 + 1200
        im = Image.open(W / f"ocr-1635/pages/{f:06d}.png")
        crops.append(im.crop((max(0, x0 - 420), max(0, y0 - 20), min(im.width, x1 + 420), y1 + 20)))
    wmax = max(c.width for c in crops); h = sum(c.height for c in crops) + 10 * (len(crops) - 1)
    c = Image.new("L", (wmax, h), 255); y = 0
    for cc in crops:
        c.paste(cc, (0, y)); y += cc.height + 10
    c = c.resize((c.width // 3, c.height // 3))
    item["img"] = f"t1635/regions/r{n:04d}.png"
    c.save(W / item["img"])
    out.append(item)
(W / "t1635/regions.json").write_text(json.dumps(out, ensure_ascii=False, indent=0))
from collections import Counter
print(len(out), Counter(o["kind"] for o in out))
