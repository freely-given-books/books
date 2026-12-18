# How art/plate-wide.jpg is made from art/plate.jpg: the scene runs edge to edge (Gehazi's
# heel at the left, the horses' noses at the right), so on the front it could not sit clear of
# the spine fold. The plate is set a little smaller and the canvas widened: on the left a strip
# of the spine's ground (cover.typ's `ground`, head to foot), the plate's own edge softened into
# it over its first 25 px (Gehazi's heel is ~30 px in), so the picture ends softly near the fold;
# the sky carried up at the top; a few columns mirrored at the right for the bleed.
# Usage: uv run --with numpy,pillow python -I extend.py plate.jpg plate-wide.jpg
import sys
import numpy as np
from PIL import Image

src, out = sys.argv[1:3]
img = Image.open(src).convert("RGB")
p = np.asarray(img, dtype=float)
H, W, _ = p.shape
L, R, T = 130, 16, 240          # px added left, right, top (the plate at ~378 px/in)
EDGE = 25                       # px of the plate's edge softened into the ground

strip = np.zeros((H, L, 3))            # filled with the ground below
wide = np.concatenate([strip, p, p[:, W - R:][:, ::-1]], axis=1)
top = np.repeat(wide[:8].mean(axis=0, keepdims=True), T, axis=0)
wide = np.concatenate([top, wide], axis=0)
HH = wide.shape[0]

# the ground, head to foot (cover.typ): #FBF2DF 0%, #F7EBD5 50%, #F3E1C6 100%
stops = np.array([[0xFB, 0xF2, 0xDF], [0xF7, 0xEB, 0xD5], [0xF3, 0xE1, 0xC6]], dtype=float)
t = np.linspace(0, 1, HH)[:, None]
ground = np.where(t < 0.5, stops[0] + (stops[1] - stops[0]) * (t / 0.5),
                  stops[1] + (stops[2] - stops[1]) * ((t - 0.5) / 0.5))
n = L + EDGE
a = np.clip((np.arange(n) - (L - 4)) / (EDGE + 4), 0, 1)
a = a * a * (3 - 2 * a)          # smoothstep: plate weight
wide[:, :n] = wide[:, :n] * a[None, :, None] + ground[:, None, :] * (1 - a[None, :, None])
Image.fromarray(wide.clip(0, 255).astype(np.uint8)).save(out, quality=93, subsampling=0)
print(wide.shape)
