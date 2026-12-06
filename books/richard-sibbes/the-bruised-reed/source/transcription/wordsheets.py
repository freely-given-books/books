"""Contact sheets of single words to read by eye: every 'judge' word (Kraken, Tesseract and the TCP
all differ) and every 'ocr2' word in the italic front matter (frames <= 51), plus a random sample
of body 'ocr2' words (the measure of the OCR-agreed readings). Each cell: the word boxed on its line,
labelled with its id and the readings T (TCP 1630), K (Kraken), S (Tesseract).
Out: t1635/words/sheet-NNN.png and t1635/words/items.json"""
import base64, io, json, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from vlm import crop2

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
d = json.loads((W / "t1635/decide.json").read_text())
import os
if os.environ.get("ODD"):
    keep = set(json.loads((W / "t1635/words/odd2.json").read_text()))
    items = [w for w in d["words"] if w["tok"] in keep]
    sample = []
    out = W / "t1635/words2"
else:
    items = None
body_ocr2 = [w for w in d["words"] if w["verdict"] == "ocr2" and w["frame"] > 51]
random.Random(1635).shuffle(body_ocr2)
if items is None:
    items = [w for w in d["words"] if w["verdict"] == "judge" or (w["verdict"] == "ocr2" and w["frame"] <= 51)]
    sample = body_ocr2[:120]
    out = W / "t1635/words"
for w in sample:
    w["sample"] = True
items = sorted(items + sample, key=lambda w: w["tok"])
out.mkdir(exist_ok=True)
font = ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", 13)
COLS, ROWS, CW, CH = 3, 12, 420, 110
for s in range(0, len(items), COLS * ROWS):
    sheet = Image.new("RGB", (COLS * CW, ROWS * CH), "white")
    dr = ImageDraw.Draw(sheet)
    for i, w in enumerate(items[s:s + COLS * ROWS]):
        x, y = (i % COLS) * CW, (i // COLS) * CH
        im = Image.open(io.BytesIO(base64.b64decode(crop2(w["frame"], w))))
        # keep the part of the line around the red box
        im.thumbnail((CW * 2, 400))
        bx = w["box"]
        im = im.resize((CW - 6, max(20, int(im.height * (CW - 6) / im.width)))) if im.width > CW else im
        im.thumbnail((CW - 6, CH - 34))
        sheet.paste(im, (x + 3, y + 30))
        lab = f"{w['tok']}{'*' if w.get('sample') else ''}  T:{w['tcp']}  K:{w['kraken']}  S:{w['tess']}"
        dr.text((x + 3, y + 2), lab[:58], fill=(0, 0, 160), font=font)
        dr.rectangle((x, y, x + CW - 1, y + CH - 1), outline=(180, 180, 180))
    sheet.save(out / f"sheet-{s // (COLS * ROWS):03d}.png")
(out / "items.json").write_text(json.dumps([dict(tok=w["tok"], tcp=w["tcp"], kraken=w["kraken"], tess=w["tess"],
                                                  frame=w["frame"], verdict=w["verdict"], sample=w.get("sample", False))
                                             for w in items], ensure_ascii=False))
print(len(items), "items;", (len(items) + COLS * ROWS - 1) // (COLS * ROWS), "sheets")
