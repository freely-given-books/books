# How art/plate-wide.jpg is made from art/plate.jpg: the scene runs edge to edge (Gehazi's
# heel at the left, the horse's nose at the right), so the canvas is widened on both sides and
# the plate set smaller (~400 px/in). Each new strip starts in the plate's own paper colour at
# that row (the light of its edge columns, so a line or the tree is not smeared out) and fades
# into the plate's own paper colour, so the picture ends softly, unframed; the sky is carried
# up at the top as one colour. The plate itself is untouched but for a few px at each join.
# Usage: uv run --with numpy,pillow python -I extend.py plate.jpg plate-wide.jpg
import sys
import numpy as np
from PIL import Image

src, out = sys.argv[1:3]
p = np.asarray(Image.open(src).convert("RGB"), dtype=float)
H, W, _ = p.shape
L, R, T = 76, 126, 428          # px added left, right, top
BAND, RUN, JOIN = 30, 151, 8    # edge columns sampled, rows smoothed, px blended at each join

k = np.ones(RUN) / RUN
def smooth(c):                   # a running mean down the rows
    return np.stack([np.convolve(np.pad(c[:, i], RUN // 2, mode="edge"), k, "valid")
                     for i in range(3)], axis=1)

# the plate's own paper, row by row (the light of the whole row), so the strips end in the
# picture's paper colour and no box shows round it
ground = smooth(np.percentile(p[:, 100:W - 100], 80, axis=1))

def strip(cols, width, outward):
    c = smooth(np.percentile(cols, 97, axis=1))          # paper, not line
    s = np.linspace(0, 1, width); s = s * s * (3 - 2 * s)
    s = s if outward else s[::-1]                        # 0 at the plate, 1 at the outer edge
    return c[:, None, :] * (1 - s[None, :, None]) + ground[:, None, :] * s[None, :, None]

left = strip(p[:, :BAND], L, outward=False)
right = strip(p[:, W - BAND:], R, outward=True)
wide = np.concatenate([left, p, right], axis=1)
j = np.linspace(0, 1, JOIN)[None, :, None]
wide[:, L:L + JOIN] = p[:, :JOIN] * j + left[:, -1:] * (1 - j)
wide[:, L + W - JOIN:L + W] = p[:, W - JOIN:] * j[:, ::-1] + right[:, :1] * (1 - j[:, ::-1])
# the sky carried up as one colour (the plate's top rows, averaged), the plate's head blended in
sky = wide[:40].reshape(-1, 3).mean(axis=0)
top = np.broadcast_to(sky, (T,) + wide.shape[1:]).copy()
b = np.linspace(0, 1, 120)[:, None, None]
wide[:120] = sky * (1 - b) + wide[:120] * b
wide = np.concatenate([top, wide], axis=0)
Image.fromarray(wide.clip(0, 255).astype(np.uint8)).save(out, quality=93, subsampling=0)
print(wide.shape)
