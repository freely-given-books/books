#!/bin/sh
# How art/plate.png is made: ChatGPT's engraving "Sabbaths Sanctification (clock on bracket)"
# (Nextcloud fgbooks-generated-art), cropped, in one olive ink on the cover's pale olive (opaque:
# its white becomes the ground #E6E3CB, so it needs no frame), doubled for print.
magick "$1" -crop 980x1160+137+0 +repage -colorspace gray -level 12%,93%,0.75 \
  +level-colors '#2E2D0C','#E6E3CB' -colorspace sRGB -filter Lanczos -resize 200% plate.png
