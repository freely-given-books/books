"""The cover's plate: Schelte a Bolswert's engraving after Rubens (bolswert-sun.jpg), the sun low over a landscape, without its border
and its lower left corner, in one ink on the cover's ground, faded into the ground on every side. 256 colours from ink to ground, so its
edge is exactly the ground. Run with numpy and pillow: python -I fade.py (from this folder)."""
import numpy as np
from PIL import Image
INK, GROUND = (0x2A, 0x23, 0x20), (0xF1, 0xE9, 0xD7)  # scripts/fathers_cover.typ
im = Image.open("bolswert-sun.jpg").convert("L").crop((1180, 330, 6290, 3830))
im = im.resize((2760, round(2760 * im.height / im.width)), Image.LANCZOS)  # 4.6in at 600 dpi
a = np.asarray(im, float)
lo, hi = np.percentile(a, 1), np.percentile(a, 88)
a = np.clip((a - lo) / (hi - lo), 0, 1) ** 0.8
h, w = a.shape
y, x = np.mgrid[0:h, 0:w].astype(float)
s = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
m = s(x / 260) * s((w - 1 - x) / 260) * s(y / 260) * s((h - 1 - y) / 260)
v = np.rint((1 - m * (1 - a)) * 255).astype("uint8")
out = Image.fromarray(v, "L").convert("P")
out.putpalette([round(i + (g - i) * k / 255) for k in range(256) for i, g in zip(INK, GROUND)])
out.save("plate.png", optimize=True)
print(out.size)
