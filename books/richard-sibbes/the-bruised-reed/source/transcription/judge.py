"""Step 4: the vision model reads each queued word on the 1635 page (gemma4:31b, choosing among the
TCP's, Kraken's and Tesseract's readings; on the line crop with the word boxed). Resumable:
appends to t1635/judged.jsonl, one line per word (key = TCP token index)."""
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from vlm import crop2, choose

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
MODEL = "gemma4:31b"
out = W / "t1635/judged.jsonl"
done = set()
if out.exists():
    for l in out.read_text().splitlines():
        done.add(json.loads(l)["tok"])
d = json.loads((W / "t1635/decide.json").read_text())
todo = [w for w in d["words"] if w["verdict"] in ("judge", "ocr2") and w["tok"] not in done]
print(len(todo), "to judge", flush=True)
with out.open("a") as fh:
    for n, w in enumerate(todo):
        opts = []
        for o in (w["tcp"], w["kraken"], w["tess"]):
            if o and o not in opts:
                opts.append(o)
        img = crop2(w["frame"], w)
        random.Random(w["tok"]).shuffle(opts)
        try:
            pick, dt = choose(MODEL, img, opts)
        except Exception as e:
            pick, dt = None, 0
        fh.write(json.dumps(dict(tok=w["tok"], options=opts, pick=pick), ensure_ascii=False) + "\n")
        fh.flush()
        if n % 100 == 0:
            print(n, round(dt, 1), flush=True)
print("DONE")
