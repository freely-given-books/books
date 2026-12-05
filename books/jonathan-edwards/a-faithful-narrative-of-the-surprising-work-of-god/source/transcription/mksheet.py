"""Draft sheets for the page readers (2026-12-04).
  mksheet.py BUNDLE OUTDIR PREFIX [pages...]
Per page: Tesseract's lines (word boxes from the .tsv), words outside the page's text block dropped
(the neighbouring page's strip beyond the black gutter), f read for long s repaired from the
bundle's vocabulary (Kraken text), italics marked from each word's slant (*word*). One numbered
line per printed line:   NN | text
Run with the kraken venv python (numpy, PIL)."""
import re, sys, csv, collections
from pathlib import Path
import numpy as np
from PIL import Image

bundle = Path(sys.argv[1]); out = Path(sys.argv[2]); prefix = sys.argv[3]
only = [int(a) for a in sys.argv[4:]]
out.mkdir(parents=True, exist_ok=True)
SHEARS = np.round(np.arange(-8, 23) * 0.02, 3)


def vocab():
    c = collections.Counter()
    import os
    srcs = [Path(x) for x in os.environ.get('VOCAB_FROM', '').split(',') if x] or [bundle]
    for p in [q for b in srcs for q in (b / 'kraken/pages').glob('*.txt')]:
        for w in re.findall(r"[A-Za-z']+", p.read_text().replace('ſ', 's')):
            c[w.lower()] += 1
    return c


V = vocab()


def fixs(w):
    """Tesseract reads long s as f: try f->s, accept when it makes a known word and f-form is unknown."""
    core = re.match(r"^(\W*)([A-Za-z']+)(\W*)$", w)
    if not core or 'f' not in core.group(2).lower(): return w
    pre, c, post = core.groups()
    lc = c.lower()
    if V.get(lc, 0) >= 3 and not any(V.get(lc.replace('f', 's'), 0) > V[lc] * 3 for _ in [0]):
        return w
    idx = [i for i, ch in enumerate(lc) if ch == 'f']
    best = None
    for mask in range(1, 1 << len(idx)):
        t = list(c)
        for j, i in enumerate(idx):
            if mask >> j & 1: t[i] = 's' if c[i] == 'f' else 'S'
        cand = ''.join(t)
        if V.get(cand.lower(), 0) >= 2 and (best is None or V[cand.lower()] > V[best.lower()]): best = cand
    if best and V.get(best.lower(), 0) > V.get(lc, 0): return pre + best + post
    return w


def slant(ink):
    h, w = ink.shape
    ys, xs = np.nonzero(ink)
    if len(xs) < 40: return None
    best, bs, up = -1, 0, 1
    for s in SHEARS:
        x2 = np.round(xs + s * (ys - h)).astype(int); x2 -= x2.min()
        sc = float((np.bincount(x2).astype(float) ** 2).sum())
        if abs(s) < 1e-9: up = sc
        if sc > best: best, bs = sc, s
    return float(bs)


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


pages = sorted(int(p.stem) for p in (bundle / 'tesseract/pages').glob('*.tsv'))
for n in pages:
    if only and n not in only: continue
    imf = bundle / f'pages/{n:06d}.png'
    if not imf.exists(): continue
    im = np.asarray(Image.open(imf).convert('L'))
    lo, hi = block_range(im.astype(float))
    thr = im.mean() - im.std()
    rows = list(csv.reader(open(bundle / f'tesseract/pages/{n:06d}.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]
    lines = collections.OrderedDict()
    for r in rows:
        if len(r) < 12 or r[0] != '5' or not r[11].strip(): continue
        x, y, w_, h_ = (int(r[i]) for i in (6, 7, 8, 9))
        if x + w_ / 2 < lo or x + w_ / 2 > hi: continue
        lines.setdefault((r[2], r[3], r[4]), []).append((x, y, w_, h_, r[11].strip()))
    ordered = sorted(lines.values(), key=lambda ws: min(w[1] for w in ws))
    res = []
    for ws in ordered:
        ws.sort()
        marks = []
        for x, y, w_, h_, t in ws:
            yy0, yy1 = y + h_ // 5, y + h_ - h_ // 5
            s = slant(im[yy0:yy1, x:x + w_] < thr) if len(t) > 2 else None
            marks.append(s is not None and s >= 0.14)
        words = [fixs(w[4]) for w in ws]
        # smooth: a short roman word between two italic ones is part of the run
        for i in range(1, len(marks) - 1):
            if not marks[i] and marks[i - 1] and marks[i + 1] and len(words[i]) <= 3: marks[i] = True
        txt = []; i = 0
        while i < len(words):
            if marks[i]:
                j = i
                while j + 1 < len(words) and marks[j + 1]: j += 1
                txt.append('*' + ' '.join(words[i:j + 1]) + '*'); i = j + 1
            else:
                txt.append(words[i]); i += 1
        res.append(' '.join(txt))
    with open(out / f'{prefix}-{n:02d}.sheet.txt', 'w') as f:
        f.write(f'# {prefix} pdf page {n}; text block x {lo}-{hi}; italics from slant (check), f/s repaired by vocabulary (check)\n')
        for k, l in enumerate(res, 1): f.write(f'{k:02d} | {l}\n')
print('done', len(pages))
