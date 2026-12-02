"""Packets for reading every 1635 margin note by eye: per frame, the body lines (numbered, with
Kraken's text and their height on the page), Kraken's margin text, and the 1630 TCP's notes
expected near there (hints only)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import ocrpages
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
skip = set(json.loads((W / "t1635/skip-frames.json").read_text())) | set(range(43, 51))
notes = json.loads((W / "t1635/notes.json").read_text())
byframe = {}
for r in notes["tcp"]:
    if r["frame"]:
        byframe.setdefault(r["frame"], []).append(r["tcp"])
packets = []
for f in ocrpages.frames():
    if f in skip or f > 388:
        continue
    lines = ocrpages.alto_lines(f)
    c = ocrpages.classify(lines)
    body = [dict(n=i + 1, y0=l["y"], y1=l["y"] + l["h"], text=" ".join(w["s"] for w in l["words"]))
            for i, l in enumerate(c["body"])]
    marg = [dict(y=l["y"], text=" ".join(w["s"] for w in l["words"])) for l in sorted(c["margin"], key=lambda l: l["y"])]
    packets.append(dict(frame=f, body=body, kraken_margin=marg,
                        tcp_notes_near=byframe.get(f, []) + byframe.get(f - 1, [])[-2:]))
(W / "t1635/margins/packets.json").write_text(json.dumps(packets, ensure_ascii=False, indent=0))
print(len(packets), "frames")
