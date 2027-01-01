# How art/plate.jpg is made from art/rutherford-st-andrews.jpg (the St Andrews oil, Wikimedia Commons
# "File:Samuel Rutherford St. Andrews.jpg", 1200x1263, the largest original Commons holds; see SOURCES.md):
# the painting is set on a wider canvas of the cover's ground and faded into it on every side, an ellipse
# round the head, so the picture is unframed and no edge shows (the painting's own background is nearly
# the ground already). The painting's pixels are not resampled: placed at 5.0in wide on the cover the
# canvas is 300 ppi. Opaque JPEG (no transparency on a cover).
# Usage: uv run --with numpy,pillow python -I fade.py rutherford-st-andrews.jpg plate.jpg
import sys
import numpy as np
from PIL import Image

GROUND = (0x2B, 0x24, 0x1F)
PAD_X, PAD_TOP, PAD_BOTTOM = 150, 90, 60
src, out = sys.argv[1:3]
p = np.asarray(Image.open(src).convert("RGB"), dtype=float)
H, W, _ = p.shape
CH, CW = H + PAD_TOP + PAD_BOTTOM, W + 2 * PAD_X
canvas = np.empty((CH, CW, 3)); canvas[:] = GROUND
canvas[PAD_TOP:PAD_TOP + H, PAD_X:PAD_X + W] = p
# the fade: full picture inside the inner ellipse, ground outside the outer, smoothstep between;
# centred a little above the face (the face at about x 620, y 600 of the painting)
cy, cx = PAD_TOP + 560, PAD_X + 600
y, x = np.mgrid[0:CH, 0:CW]
r = np.sqrt(((x - cx) / 560.0) ** 2 + ((y - cy) / 640.0) ** 2)
t = np.clip((r - 0.70) / (1.0 - 0.70), 0, 1)
t = t * t * (3 - 2 * t)
a = (1 - t)[..., None]
canvas = canvas * a + np.array(GROUND, dtype=float) * (1 - a)
Image.fromarray(np.clip(canvas + 0.5, 0, 255).astype(np.uint8)).save(out, quality=93, subsampling=0)
print(out, CW, "x", CH)
