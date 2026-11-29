#!/bin/sh
# How art/wrap.jpg is made (the full-wrap cover, 2026-11-29): ChatGPT's extension of the
# coloured vineyard ("Gospel Minister (vineyard, wrap)", 1448x1086), upscaled 2x as the plates
# are, its white paper warmed to cream, and its foot settling into an earth band (the seal and
# name plate sit there), from 80% of the height to solid earth at 85%.
# Usage: sh wrap.sh SOURCE.png   (writes wrap.jpg beside this script)
set -e
cd "$(dirname "$0")"
T=$(mktemp -d)
magick "$1" -filter Lanczos -resize 200% -unsharp 0x1.2+0.6+0.02 "$T/up.png"
W=$(magick identify -format %w "$T/up.png"); H=$(magick identify -format %h "$T/up.png")
A=$((H * 80 / 100)); B=$((H * 85 / 100))
magick "$T/up.png" \( -size ${W}x${H} xc:"#F3ECDA" \) -compose multiply -composite "$T/cream.png"
magick -size ${W}x${H} xc:black \( -size ${W}x$((B - A)) gradient:black-white \) -geometry +0+$A -composite \
  \( -size ${W}x$((H - B)) xc:white \) -geometry +0+$B -composite "$T/mask.png"
magick "$T/cream.png" \( -size ${W}x${H} xc:"#3A2B1F" \) "$T/mask.png" -composite -quality 93 wrap.jpg
rm -r "$T"
