"""Lay the real evening sky over a coloured plate (card #243).

    uv run --with pillow --with numpy python stars.py IN.png OUT.png [--scale 2] [--x 0.55]
        [--belt-alt 17] [--k 15] [--horizon 0.46]

Facing east from London (Spurgeon's sky, lat 51.5 N) on a winter evening, Orion just risen: he
lies on his side, head to the left (north), feet to the right (south), the belt nearly upright.
Positions are computed (RA/Dec -> altitude/azimuth), not drawn by eye. --k is pixels per degree at
1024 wide; --horizon is the true horizon (altitude 0) as a fraction of the height, below the ridge,
so the mountains stand some degrees high and hide what is behind them. --x places the belt.
The sky is found in the coloured image itself: above the first strong line in each column.
No moon: an evening crescent stands in the west, and this view faces east.
With --setting: facing west on a spring evening, Orion going down, head to the right (north).
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

args = sys.argv[1:]
src, dst = Path(args[0]), Path(args[1])


def opt(name, default):
    return float(args[args.index(name) + 1]) if name in args else default


scale = opt("--scale", 2.0)
belt_x = opt("--x", 0.55)
belt_alt = opt("--belt-alt", 17.0)
kdeg = opt("--k", 15.0)
horizon = opt("--horizon", 0.46)
# boxes kept clear of stars, behind the cover's lines of type: fx0,fy0,fx1,fy1 (fractions of the
# plate), repeat --clear; a star whose glow would reach into one is left out
clear = [tuple(float(v) for v in args[i + 1].split(",")) for i, x in enumerate(args) if x == "--clear"]


def in_clear(x, y, r):
    for x0, y0, x1, y1 in clear:
        if x0 * W - r <= x <= x1 * W + r and y0 * H - r <= y <= y1 * H + r:
            return True
    return False


img = Image.open(src).convert("RGB")
W, H = int(img.width * scale), int(img.height * scale)
img = img.resize((W, H), Image.LANCZOS)
rgb = np.asarray(img, np.float32) / 255.0
k = kdeg * W / 1024

# --- sky: above the first strong edge in each column --------------------------------------------
lum = rgb @ np.array([0.299, 0.587, 0.114], np.float32)
sm = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5 * scale)),
                np.float32) / 255.0
gy = np.abs(np.diff(sm, axis=0))
thr = 0.035
ridge = np.empty(W)
for x in range(W):
    hit = np.nonzero(gy[int(0.15 * H):, x] > thr)[0]
    ridge[x] = int(0.15 * H) + (hit[0] if len(hit) else H // 2)
# a rolling median smooths out a stray hit
pad = int(6 * scale)
rp = np.pad(ridge, pad, mode="edge")
ridge = np.array([np.median(rp[i:i + 2 * pad + 1]) for i in range(W)])
yy = np.arange(H)[:, None]
sky = (yy < ridge[None, :] - 3 * scale).astype(np.float32)
sky = np.asarray(Image.fromarray((sky * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5 * scale)),
                 np.float32) / 255.0

# --- the stars: RA (h), Dec (deg), magnitude, colour --------------------------------------------
STARS = {
    "Betelgeuse": (5.9195, 7.407, 0.5, "#FFC48A"), "Rigel": (5.2423, -8.202, 0.13, "#D8E4FF"),
    "Bellatrix": (5.4189, 6.350, 1.64, "#E4ECFF"), "Saiph": (5.7959, -9.670, 2.06, "#E4ECFF"),
    "Mintaka": (5.5334, -0.299, 2.23, "#E8EEFF"), "Alnilam": (5.6036, -1.202, 1.69, "#E8EEFF"),
    "Alnitak": (5.6793, -1.943, 1.77, "#E8EEFF"), "Meissa": (5.5856, 9.934, 3.39, "#E8EEFF"),
    "Aldebaran": (4.5987, 16.509, 0.86, "#FFCF9A"), "Elnath": (5.4382, 28.608, 1.65, "#EEF2FF"),
    "Capella": (5.2782, 45.998, 0.08, "#FFF1C8"), "Procyon": (7.6550, 5.225, 0.34, "#FFF8E8"),
    "Sirius": (6.7525, -16.716, -1.46, "#EAF1FF"), "Pollux": (7.7553, 28.026, 1.14, "#FFE2B0"),
    "Castor": (7.5767, 31.888, 1.58, "#F2F5FF"), "Hatysa": (5.5906, -5.910, 2.77, "#E8EEFF"),
    "M42": (5.5881, -5.391, 4.0, "#E8EEFF"),
    # the Pleiades, seven
    "Alcyone": (3.7914, 24.105, 2.87, "#E4ECFF"), "Atlas": (3.8194, 24.053, 3.62, "#E4ECFF"),
    "Electra": (3.7479, 24.113, 3.70, "#E4ECFF"), "Maia": (3.7637, 24.368, 3.87, "#E4ECFF"),
    "Merope": (3.7721, 23.948, 4.18, "#E4ECFF"), "Taygeta": (3.7535, 24.467, 4.30, "#E4ECFF"),
    "Pleione": (3.8197, 24.137, 5.05, "#E4ECFF"),
    # the Hyades' V beside Aldebaran
    "Ain": (4.4769, 19.180, 3.53, "#FFE6C0"), "Theta Tau": (4.4777, 15.871, 3.40, "#F2F2FF"),
    "Gamma Tau": (4.3299, 15.628, 3.65, "#FFE6C0"), "Delta Tau": (4.3820, 17.543, 3.76, "#FFE6C0"),
    # Orion's shield and club, faint
    "Pi3 Ori": (4.8305, 6.961, 3.19, "#F4F4FF"), "Pi4 Ori": (4.8535, 5.605, 3.68, "#E8EEFF"),
    "Pi5 Ori": (4.9042, 2.441, 3.71, "#E8EEFF"), "Pi2 Ori": (4.8436, 8.900, 4.35, "#E8EEFF"),
    "Pi1 Ori": (4.9076, 10.151, 4.65, "#E8EEFF"), "Pi6 Ori": (4.9758, 1.714, 4.47, "#FFE6C0"),
    "Mu Ori": (6.0397, 9.648, 4.12, "#F4F4FF"), "Xi Ori": (6.2003, 14.209, 4.45, "#E8EEFF"),
    "Nu Ori": (6.1264, 14.768, 4.42, "#E8EEFF"), "Chi1 Ori": (5.9063, 20.276, 4.39, "#FFF8E8"),
    "Chi2 Ori": (6.0652, 20.138, 4.63, "#E8EEFF"), "Eta Ori": (5.4076, -2.397, 3.35, "#E8EEFF"),
    "Phi2 Ori": (5.6137, 9.290, 4.09, "#FFE6C0"), "Kappa Ori": (5.7959, -9.670, 2.06, "#E4ECFF"),
}

LAT = math.radians(51.5)


def altaz(ra_h, dec_d, lst_h):
    hra = math.radians((lst_h - ra_h) * 15)
    dec = math.radians(dec_d)
    alt = math.asin(math.sin(LAT) * math.sin(dec) + math.cos(LAT) * math.cos(dec) * math.cos(hra))
    az = math.atan2(math.sin(hra), math.cos(hra) * math.sin(LAT) - math.tan(dec) * math.cos(LAT))
    return math.degrees(alt), (math.degrees(az) + 180) % 360


# find the sidereal time at which the belt (Alnilam) stands at belt_alt, rising
lst = None
setting = "--setting" in args  # Orion going down in the west (a spring evening) instead of rising
for i in range(0, 2400):
    t = i / 100
    a, z = altaz(5.6036, -1.202, t)
    if (not setting and z < 180 and a >= belt_alt) or (setting and z > 180 and a <= belt_alt):
        lst = t
        break
a0, z0 = altaz(5.6036, -1.202, lst)
hy = horizon * H
light = np.zeros((H, W, 3), np.float32)
layer = Image.new("RGB", (W, H), 0)
d = ImageDraw.Draw(layer)
halo_l = Image.new("RGB", (W, H), 0)
hd = ImageDraw.Draw(halo_l)
placed = []
for name, (ra, dec, mag, col) in STARS.items():
    a, z = altaz(ra, dec, lst)
    if a < 0:
        continue
    x = belt_x * W + (z - z0) * k * math.cos(math.radians(a))  # az compresses with altitude
    y = hy - a * k
    if not (0 <= x < W and 0 <= y < H):
        continue
    r = max(0.8, 3.6 - 0.62 * mag) * scale
    c = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
    if in_clear(x, y, r * (3.2 if mag < 1 else 2.4)):
        print("clear of the type:", name)
        continue
    if name == "M42":  # the nebula: a soft smudge, no point
        hd.ellipse([x - 3 * scale, y - 4 * scale, x + 3 * scale, y + 4 * scale], fill=(150, 160, 200))
        continue
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    if mag < 2.3:
        h = r * (3.2 if mag < 1 else 2.4)
        hc = tuple(int(v * (0.55 if mag < 1 else 0.38)) for v in c)
        hd.ellipse([x - h, y - h, x + h, y + h], fill=hc)
    placed.append((name, round(x / scale), round(y / scale), round(a, 1)))

# faint background stars (decorative: magnitude 4.5-6 scatter, fixed seed)
rnd = np.random.default_rng(31)
n = int(260 * (W * H) / (2048 * 3072))
for x, y, m in zip(rnd.uniform(0, W, n), rnd.uniform(0, hy, n), rnd.uniform(4.4, 6.2, n)):
    r = max(0.6, 3.6 - 0.62 * m) * scale
    if in_clear(x, y, r):
        continue
    v = int(255 * (1.15 - m / 7))
    d.ellipse([x - r, y - r, x + r, y + r], fill=(v, v, min(255, v + 12)))

core = np.asarray(layer.filter(ImageFilter.GaussianBlur(0.7 * scale)), np.float32) / 255.0
halo = np.asarray(halo_l.filter(ImageFilter.GaussianBlur(3.5 * scale)), np.float32) / 255.0
light = np.clip(core + halo, 0, 1)
# fade stars toward the afterglow near the ridge
fade = np.clip((ridge[None, :] - yy) / (0.04 * H), 0, 1) ** 0.8
light *= (sky * fade)[..., None]
if "--dark-only" in args:
    # a sky that runs from day to night (the combined cover): stars only where it is dark
    light *= np.clip((0.62 - sm) / 0.25, 0, 1)[..., None]
out = 1 - (1 - rgb) * (1 - light)  # screen
Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(dst)
Image.fromarray((sky * 255).astype(np.uint8)).resize((W // 4, H // 4)).save(dst.with_name(dst.stem + "-sky.png"))
print(f"LST {lst:.2f}h  belt alt {a0:.1f} az {z0:.1f}")
for p in placed:
    print(*p)
