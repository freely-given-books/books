"""Contact sheets of the region crops, each labelled with its number, the TCP's words and Kraken's."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
items = json.loads((W / "t1635/regions.json").read_text())
done = {l.split(":")[0] for l in (W / "t1635/region-decisions.txt").read_text().splitlines() if l and not l.startswith("#")}
items = [it for it in items if it["key"] not in done and not it.get("toc")]
font = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 15) if Path("/usr/share/fonts/TTF/DejaVuSans.ttf").exists() else ImageFont.load_default()
PER = int(sys.argv[1]) if len(sys.argv) > 1 else 14
out = W / "t1635/regions/sheets"; out.mkdir(exist_ok=True)
for s in range(0, len(items), PER):
    group = items[s:s + PER]
    ims = []
    for it in group:
        im = Image.open(W / it["img"]).convert("L")
        if im.width > 760:
            im = im.resize((760, int(im.height * 760 / im.width)))
        if im.height > 260:
            im = im.crop((0, 0, im.width, 260))
        lab = Image.new("L", (760, 40), 255)
        d = ImageDraw.Draw(lab)
        d.text((4, 2), f"{it['key']} [{it['kind']}] before: …{it['ctx_before'][-40:]}", fill=0, font=font)
        d.text((4, 20), f"TCP: {it['tcp'][:45]}   K: {it['kraken'][:45]}", fill=0, font=font)
        ims.append(lab); ims.append(im)
    h = sum(i.height for i in ims) + 6 * len(ims)
    sheet = Image.new("L", (760, h), 200); y = 0
    for i in ims:
        sheet.paste(i, (0, y)); y += i.height + 6
    sheet.save(out / f"sheet-{s // PER:03d}.png")
print(len(items), "items,", (len(items) + PER - 1) // PER, "sheets")
