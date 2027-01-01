"""How art/wrap.jpg is made (the full-wrap cover, 2026-11-29). From ChatGPT's extension of the
coloured vineyard with its join through the wall redrawn ("Gospel Minister (vineyard, wrap, wall
joined)", 1448x1086):
  - the sky (paper above the hill line, found column by column) washed a pale blue, deeper
    toward the top, the lines kept (multiply);
  - the pale straw ground below it turned a soft grass green (hue moved, saturation lifted),
    the basket, knife and near stake left as drawn;
  - the rest of the paper warmed to cream (cover.typ's ground, so the sheet below is one);
  - upscaled 2x as the plates are.
The editor asked for a coloured sky and greener grass; an earth band at the foot was tried and
dropped ("looks weird"). Usage: uv run --with numpy,pillow,scipy python wrap.py SOURCE.png"""
import sys, colorsys
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import median_filter, gaussian_filter

src = Image.open(sys.argv[1]).convert("RGB")
a = np.asarray(src, dtype=float) / 255
H, W, _ = a.shape
mx, mn = a.max(2), a.min(2)
sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
paper = (mx > 0.93) & (sat < 0.07)

# the hill line: the first row in each column that is not paper
horizon = np.full(W, H, dtype=float)
for x in range(W):
    col = ~paper[:, x]
    col[: int(H * 0.25)] = False          # the top quarter is all sky
    ys = np.nonzero(col)[0]
    if len(ys): horizon[x] = ys[0]
horizon = median_filter(horizon, size=25)
yy = np.arange(H)[:, None]
sky = (yy < horizon[None, :] - 2).astype(float)
sky = gaussian_filter(sky, 2.5)

# sky colour: pale blue at the top, nearly paper at the hill
top, low = np.array([0.80, 0.87, 0.92]), np.array([0.95, 0.95, 0.91])
# one gradient for the whole sky (by height, not per column: per column streaked above the tower)
t = np.clip(yy / (np.median(horizon) * 0.95), 0, 1)[..., None] * np.ones((1, W, 1))
skycol = top * (1 - t) + low * t

# grass: pale straw below the hill line -> soft green
r, g, b = a[..., 0], a[..., 1], a[..., 2]
hsv = np.vectorize(colorsys.rgb_to_hsv, otypes=[float, float, float])
hh, ss, vv = hsv(r, g, b)
below = yy >= horizon[None, :]
# the straw wash is a touch greener in hue (0.11-0.13) than the stones and tower (0.096-0.101):
# a smoothed hue, cut softly at 0.104-0.112, keeps the wall and the tower stone-coloured
hs_ = gaussian_filter(hh, 2)
wash = np.clip((hs_ - 0.104) / 0.008, 0, 1) * (hh < 0.17) * (ss > 0.04) * (ss < 0.45) * (vv > 0.62)
# bare paper on the hill: a pale meadow, full down to 77% of the height, gone by 85% (the foot stays cream)
meadow = paper * np.clip((0.85 * H - yy) / (0.08 * H), 0, 1)
straw = below * np.maximum(wash, meadow)
keep = np.zeros((H, W), bool)                 # the basket, knife and near stake as drawn
for x0, y0, x1, y1 in [(1060, 720, 1230, 890), (945, 845, 1090, 895), (960, 450, 1045, 890)]:
    keep[y0:y1, x0:x1] = True
keep &= (ss > 0.24) | (vv < 0.62)            # only the objects' own colour; the grass round them greens
straw = straw * ~keep
m = gaussian_filter(straw.astype(float), 1.2)
gh = np.full_like(hh, 0.22)                   # a soft spring green
gs = np.clip(ss * 1.25 + 0.07, 0, 0.5)
vv = np.where(paper, 0.97, vv)
grass = np.stack(np.vectorize(colorsys.hsv_to_rgb, otypes=[float, float, float])(gh, gs, vv), -1)
out = a * (1 - m[..., None]) + grass * m[..., None]

cream = np.array([0xF3, 0xEC, 0xDA]) / 255
out = out * cream * (1 - sky[..., None]) + out * skycol * sky[..., None]
img = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
img = img.resize((W * 2, H * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
img.save("wrap.jpg", quality=93, subsampling=0)
print("wrap.jpg", img.size)
