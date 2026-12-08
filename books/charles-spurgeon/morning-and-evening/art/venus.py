"""Venus, the morning star, low in the dawn over the ridge (card #243).

    uv run --with pillow --with numpy python venus.py IN.png OUT.png [--scale 2] [--x 0.26] [--above 0.075]

A planet, so no fixed place: low in the east before sunrise, in the clear gold left of the main
peak, --above (fraction of the height) over the ridge at --x. A small steady point with a soft
glow, no spikes; strength kept low so it does not compete with the peaks.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

a = sys.argv[1:]
opt = lambda n, d: float(a[a.index(n) + 1]) if n in a else d
scale, fx, above = opt("--scale", 2.0), opt("--x", 0.26), opt("--above", 0.075)
size = opt("--size", 1.0)  # star size factor, for an image already enlarged (--scale 1 --size 2)
img = Image.open(a[0]).convert("RGB")
W, H = int(img.width * scale), int(img.height * scale)
img = img.resize((W, H), Image.LANCZOS)
rgb = np.asarray(img, np.float32) / 255.0
lum = rgb @ np.array([0.299, 0.587, 0.114], np.float32)
sm = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5 * scale * size)), np.float32) / 255
x = int(fx * W)
col = np.abs(np.diff(sm[:, x]))
ridge = int(0.15 * H) + np.nonzero(col[int(0.15 * H):] > 0.035)[0][0]
y = ridge - above * H
core = Image.new("L", (W, H), 0)
halo = Image.new("L", (W, H), 0)
r = 2.4 * scale * size
ImageDraw.Draw(core).ellipse([x - r, y - r, x + r, y + r], fill=255)
ImageDraw.Draw(halo).ellipse([x - 4 * r, y - 4 * r, x + 4 * r, y + 4 * r], fill=110)
L = (np.asarray(core.filter(ImageFilter.GaussianBlur(0.8 * scale * size)), np.float32)
     + np.asarray(halo.filter(ImageFilter.GaussianBlur(4 * scale * size)), np.float32)) / 255
L = np.clip(L, 0, 1)[..., None] * np.array([1.0, 0.99, 0.95], np.float32) * 0.85
out = 1 - (1 - rgb) * (1 - L)
Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(a[1])
print("venus at", round(x / scale), round(y / scale), "ridge", round(ridge / scale))
