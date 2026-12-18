# How the line for art/plate.jpg is made: ChatGPT's redraw ("Wyclif On Simony (redraw, one
# horse)") upscaled 2x as the skill says, with one patch: the horse's belly is taken from the
# coloured copy ("... (redraw, coloured)"), whose colourist smoothed away the anatomy there.
# Usage: uv run --with numpy,pillow python -I line.py REDRAW.png COLOURED.png line-2x.png
import sys
import numpy as np
from PIL import Image, ImageFilter

red_p, col_p, out = sys.argv[1:4]
red = Image.open(red_p).convert("L")
W, H = red.size[0] * 2, red.size[1] * 2
line = red.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
col = Image.open(col_p).convert("L").resize((W, H), Image.LANCZOS)
# the coloured copy's line, its wash divided out (paper -> white)
paper = col.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4))
c = np.asarray(col, float) / np.maximum(np.asarray(paper, float), 1) * 255
l = np.asarray(line, float)
# the belly patch, 1x box x 775-825, y 970-1010, feathered
m = np.zeros((H, W)); m[1940:2020, 1550:1650] = 1
m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)), float) / 255
l = l * (1 - m) + c * m
Image.fromarray(l.clip(0, 255).astype(np.uint8)).save(out)
