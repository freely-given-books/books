"""The cover's plate: Noah's ark upon the waters (callot-ark.jpg) without its margin and
the number XXI in its corner, in one ink on the cover's ground, faded into the ground on every side. 256 colours from ink to
ground, so its edge is exactly the ground. Run with numpy and pillow: python -I fade.py (from this folder)."""
import numpy as np
from PIL import Image
INK, GROUND = (0x2A, 0x23, 0x20), (0xF1, 0xE9, 0xD7)  # scripts/fathers_cover.typ
im = Image.open("callot-ark.jpg").convert("L").crop((500, 330, 4760, 3560))
im = im.resize((3000, round(3000 * im.height / im.width)), Image.LANCZOS)
a = np.asarray(im, float)
lo, hi = np.percentile(a, 1), np.percentile(a, 60)
a = np.clip((a - lo) / (hi - lo), 0, 1) ** 1.3
h, w = a.shape
y, x = np.mgrid[0:h, 0:w].astype(float)
s = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
X, Y = (4300 - 500) * w / 4260, (520 - 330) * w / 4260  # the middle of the number
m = s(np.hypot((x - X) / 1.5, y - Y) / 110 - 0.8) * s(x / 420) * s((w - 1 - x) / 420) * s(y / 300) * s((h - 1 - y) / 320)
v = np.rint((1 - m * (1 - a)) * 255).astype("uint8")
out = Image.fromarray(v, "L").convert("P")
out.putpalette([round(i + (g - i) * k / 255) for k in range(256) for i, g in zip(INK, GROUND)])
out.save("plate.png", optimize=True)
print(out.size)
