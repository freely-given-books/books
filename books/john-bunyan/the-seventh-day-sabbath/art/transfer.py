# How art/plate.jpg is made: the colour of ChatGPT's coloured copy ("Seventh-Day Sabbath
# (plough laid by, coloured)") lifted off its lines and laid under the approved
# engraving's own lines, so no line, face or hand can change (Grace Abounding's
# art/transfer.py). Usage: uv run --with numpy,pillow transfer.py LINE.png COLOURED.png plate.jpg

"""Colour transfer: wash = the coloured copy with its dark lines closed over
(max filter) and softened; plate = wash x the original line. The copy is
first aligned to the line by phase correlation (a small shift)."""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageOps

line_p, col_p, out = sys.argv[1:4]
line = Image.open(line_p).convert("L")
W, H = line.size
col = Image.open(col_p).convert("RGB").resize((W, H), Image.LANCZOS)

# align: the shift that best lays the copy's grey over the line
a = np.asarray(line.resize((W // 4, H // 4)), dtype=float)
b = np.asarray(col.convert("L").resize((W // 4, H // 4)), dtype=float)
F = np.fft.fft2(a - a.mean()) * np.conj(np.fft.fft2(b - b.mean()))
r = np.fft.ifft2(F / (np.abs(F) + 1e-9)).real
dy, dx = np.unravel_index(np.argmax(r), r.shape)
dy = dy - r.shape[0] if dy > r.shape[0] // 2 else dy
dx = dx - r.shape[1] if dx > r.shape[1] // 2 else dx
col = ImageChops.offset(col, dx * 4, dy * 4)
print(f"shift {dx * 4},{dy * 4} px")

# the wash: lines closed over, then softened as watercolour
wash = col.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4))
ink = (58, 34, 14)                       # the dark of barley-brown #9A5A1E
lines = ImageOps.colorize(line, black=ink, white=(255, 255, 255))
# warmed toward the cover's wheat ground (#EFE3C8): a little less saturation, a wheat veil
from PIL import ImageEnhance
wash = ImageEnhance.Color(wash).enhance(0.8)
wash = Image.blend(wash, Image.new("RGB", wash.size, (239, 227, 200)), 0.18)
plate = ImageChops.multiply(wash, lines)

# the cover's picture: the field cropped wide, doubled for print (Lanczos, a light unsharp), its
# edges faded into the ground through a blurred rounded rectangle; opaque
ground = (239, 227, 200)                  # wheat, the cover's ground
plate = plate.crop((0, 720, W, 720 + 648)).resize((2 * W, 1296), Image.LANCZOS)
plate = plate.filter(ImageFilter.UnsharpMask(radius=1.2, percent=50, threshold=2))
mask = Image.new("L", plate.size, 0)
from PIL import ImageDraw
ImageDraw.Draw(mask).rounded_rectangle((150, 110, 2 * W - 150, 1296 - 110), 120, fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(70))
plate = Image.composite(plate, Image.new("RGB", plate.size, ground), mask)
plate.save(out, quality=93, subsampling=0)
