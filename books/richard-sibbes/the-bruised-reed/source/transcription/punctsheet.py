"""A random sample of the punctuation the two OCRs agree on against the TCP, to measure it."""
import base64, io, json, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from vlm import crop2
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
d = json.loads((W / "t1635/decide.json").read_text())
p = [x for x in d["punct"] if x["verdict"] == "ocr2"]
random.Random(7).shuffle(p)
items = p[:60]
font = ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", 13)
COLS, ROWS, CW, CH = 3, 10, 420, 110
out = W / "t1635/punct"; out.mkdir(exist_ok=True)
for s in range(0, len(items), COLS * ROWS):
    sheet = Image.new("RGB", (COLS * CW, ROWS * CH), "white"); dr = ImageDraw.Draw(sheet)
    for i, w in enumerate(items[s:s + COLS * ROWS]):
        x, y = (i % COLS) * CW, (i // COLS) * CH
        im = Image.open(io.BytesIO(base64.b64decode(crop2(w["frame"], w)))); im.thumbnail((CW - 6, CH - 34))
        sheet.paste(im, (x + 3, y + 30))
        dr.text((x + 3, y + 2), f"{w['after']}  T:[{w['tcp']}]  K:[{w['kraken']}]", fill=(0, 0, 160), font=font)
        dr.rectangle((x, y, x + CW - 1, y + CH - 1), outline=(180, 180, 180))
    sheet.save(out / f"sheet-{s // (COLS * ROWS)}.png")
json.dump([x["after"] for x in items], open(out / "items.json", "w"))
