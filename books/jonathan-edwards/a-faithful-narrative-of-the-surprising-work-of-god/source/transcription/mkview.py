"""Reading views: each page cut to its text block (the neighbour's strip and gutter dropped),
into a top and a bottom half with a 120 px overlap.   mkview.py BUNDLE OUTDIR PREFIX
Run with the kraken venv python."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.argv_ = sys.argv
bundle = Path(sys.argv[1]); out = Path(sys.argv[2]); prefix = sys.argv[3]
out.mkdir(parents=True, exist_ok=True)


def block_range(im):
    h, w = im.shape
    col = im.mean(axis=0)
    runs = []; s = None
    for x in range(w):
        d = col[x] < 70
        if d and s is None: s = x
        if not d and s is not None:
            if x - s > 15: runs.append((s, x))
            s = None
    if s is not None and w - s > 15: runs.append((s, w))
    lo, hi = 0, w
    for a, b in runs:
        if b < w * 0.3: lo = max(lo, b)
        if a > w * 0.6: hi = min(hi, a)
    return lo, hi


for f in sorted((bundle / 'pages').glob('*.png')):
    n = int(f.stem)
    img = Image.open(f).convert('L')
    a = np.asarray(img)
    lo, hi = block_range(a.astype(float))
    lo = max(0, lo - 10)
    # vertical extent: rows with ink inside the block
    ink = (a[:, lo:hi] < a.mean() - a.std()).sum(axis=1)
    rows = np.nonzero(ink > 3)[0]
    y0, y1 = (max(0, rows[0] - 20), min(a.shape[0], rows[-1] + 20)) if len(rows) else (0, a.shape[0])
    crop = img.crop((lo, y0, hi, y1))
    h = crop.size[1]; mid = h // 2
    crop.crop((0, 0, crop.size[0], mid + 60)).save(out / f'{prefix}-{n:02d}-a.png')
    crop.crop((0, mid - 60, crop.size[0], h)).save(out / f'{prefix}-{n:02d}-b.png')
print('ok')
