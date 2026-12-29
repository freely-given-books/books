# How art/plate.jpg is made from art/apple-tree.png (ChatGPT, 1536x1024; see cover.typ): enlarged twice, its
# white paper taken to pure white, and the whole multiplied onto the cover's cream, so the picture
# has no edge and no frame. Opaque JPEG (no transparency on a cover).
# Usage: uv run --with numpy,pillow python -I ground.py apple-tree.png plate.jpg
import sys
import numpy as np
from PIL import Image, ImageFilter

GROUND = np.array((0xEF, 0xE8, 0xD2), dtype=float)
src, out = sys.argv[1:3]
im = Image.open(src).convert("RGB")
im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
p = np.asarray(im, dtype=float)
print("corner paper", p[:80, :80].reshape(-1, 3).mean(0).round(1))
p = np.clip(p / 248.0, 0, 1)
# the outermost pixels are pure ground
H, W, _ = p.shape
y, x = np.mgrid[0:H, 0:W]
edge = np.clip(np.minimum.reduce([x, y, W - 1 - x, H - 1 - y]) / 50.0, 0, 1)[..., None]
p = 1 - (1 - p) * edge
Image.fromarray((p * GROUND + 0.5).astype(np.uint8)).save(out, quality=94, subsampling=0, dpi=(600, 600))
print(out, W, "x", H)
