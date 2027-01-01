# How art/plate-wide.jpg is made from art/plate.jpg: the scales reach almost to both edges and
# the picture's empty paper is wanted above (the title) and below (the seal), so the canvas is
# widened on every side and the plate set smaller (480 px/in, the front and its bleed exactly):
# the scales centred on the front, the finial below the title block, the table above the seal.
# The new paper is the plate's own paper colour; the table's rows are carried out to each edge
# by mirroring their ends (the wood runs off the picture as it did).
# Usage: uv run --with numpy,pillow python -I extend.py plate.jpg plate-wide.jpg
import sys
import numpy as np
from PIL import Image

src, out = sys.argv[1:3]
p = np.asarray(Image.open(src).convert("RGB"), dtype=float)
H, W, _ = p.shape
L, R, T, B = 300, 352, 566, 562     # px added left, right, top, bottom
TABLE = (2500, 2645)                # the table's rows in the plate

paper = np.median(p[:400, :].reshape(-1, 3), axis=0)   # the empty paper at the head
wide = np.broadcast_to(paper, (H + T + B, L + W + R, 3)).copy()
wide[T:T + H, L:L + W] = p
t0, t1 = TABLE
rows = p[t0:t1]
left = rows[:, :L][:, ::-1]                    # mirrored ends of the table
right = rows[:, W - R:][:, ::-1]
wide[T + t0:T + t1, :L] = left
wide[T + t0:T + t1, L + W:] = right
Image.fromarray(wide.clip(0, 255).astype(np.uint8)).save(out, quality=93, subsampling=0)
print(wide.shape, "paper", paper.round())
