#!/bin/sh
# How art/wrap.jpg is made (the full-wrap cover, 2026-11-29): ChatGPT's extension of the
# coloured vineyard ("Gospel Minister (vineyard, wrap)", 1448x1086), upscaled 2x as the plates
# are, its white paper warmed to cream (cover.typ's ground, so the sheet below it is one).
# An earth band at the foot was tried and dropped (the editor: "looks weird").
# Usage: sh wrap.sh SOURCE.png   (writes wrap.jpg beside this script)
set -e
cd "$(dirname "$0")"
T=$(mktemp -d)
magick "$1" -filter Lanczos -resize 200% -unsharp 0x1.2+0.6+0.02 "$T/up.png"
W=$(magick identify -format %w "$T/up.png"); H=$(magick identify -format %h "$T/up.png")
magick "$T/up.png" \( -size ${W}x${H} xc:"#F3ECDA" \) -compose multiply -composite -quality 93 wrap.jpg
rm -r "$T"
