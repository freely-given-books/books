"""The cover's plate: a gardener with his spade beside a bed of lilies (Jacques Callot, about 1625-1629),
gardener.jpg without its margin, frame and plate number, in one ink on the cover's ground, faded into the ground on every side. 256 colours from
ink to ground, so its edge is exactly the ground. Run with numpy and pillow: python -I fade.py (from this folder)."""
import numpy as np
from PIL import Image, ImageDraw
INK, GROUND = (0x2A, 0x23, 0x20), (0xF1, 0xE9, 0xD7)  # scripts/fathers_cover.typ
im = Image.open("gardener.jpg").convert("L")
d = ImageDraw.Draw(im)
paper = int(np.median(np.asarray(im)[900:1100, 1800:2400]))
d.rectangle((3480, 480, 3830, 710), fill=paper)  # the plate number
im = im.crop((462, 640, 3850, 2985))
im = im.resize((2000, round(2000 * im.height / im.width)), Image.LANCZOS)
a = np.asarray(im, float)
hi = np.percentile(a, 40)
lo = np.percentile(a, 0.5)
a = np.clip((a - lo) / (hi - lo), 0, 1)
h, w = a.shape
y, x = np.mgrid[0:h, 0:w].astype(float)
s = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
m = s(x / 300) * s((w - 1 - x) / 300) * s(y / 120) * s((h - 1 - y) / 130)
v = np.rint((1 - m * (1 - a)) * 255).astype("uint8")
out = Image.fromarray(v, "L").convert("P")
out.putpalette([round(i + (g - i) * k / 255) for k in range(256) for i, g in zip(INK, GROUND)])
out.save("plate.png", optimize=True)
print(out.size, paper)
