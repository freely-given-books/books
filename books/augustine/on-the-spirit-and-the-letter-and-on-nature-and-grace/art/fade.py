"""The cover's plate: Moses with the tables of the law (bloemaert-moses-1610.jpg) without its margin, in one ink on
the cover's ground, the paper's brown and its stains taken out, faded into the ground on every side. 256 colours from
ink to ground, so its edge is exactly the ground. Run with numpy and pillow: python -I fade.py (from this folder)."""
import numpy as np
from PIL import Image
INK, GROUND = (0x2A, 0x23, 0x20), (0xF1, 0xE9, 0xD7)  # scripts/fathers_cover.typ
im = Image.open("bloemaert-moses-1610.jpg").convert("L").crop((100, 90, 3300, 4250))
im = im.resize((3000, round(3000 * im.height / im.width)), Image.LANCZOS)
a = np.asarray(im, float)
lo, hi = np.percentile(a, 1), np.percentile(a, 33)
a = np.clip((a - lo) / (hi - lo), 0, 1)
# stains on the bare paper of the tables and the robe (left, top, right, bottom)
for x0, y0, x1, y1 in ((60, 950, 330, 1230), (200, 1880, 520, 2130), (520, 1840, 620, 1920), (1130, 1000, 1260, 1130),
                       (180, 2700, 340, 2900), (290, 3230, 420, 3330), (820, 1560, 930, 1640)):
    a[y0:y1, x0:x1] = 1
h, w = a.shape
y, x = np.mgrid[0:h, 0:w].astype(float)
s = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
m = s(x / 260) * s((w - 1 - x) / 260) * s(y / 260) * s((h - 1 - y) / 260)
v = np.rint((1 - m * (1 - a)) * 255).astype("uint8")
out = Image.fromarray(v, "L").convert("P")
out.putpalette([round(i + (g - i) * k / 255) for k in range(256) for i, g in zip(INK, GROUND)])
out.save("plate.png", optimize=True)
print(out.size)
