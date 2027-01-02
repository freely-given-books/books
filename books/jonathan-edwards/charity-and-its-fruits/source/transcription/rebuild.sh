#!/bin/sh
# the machine text from the cached readings; about three minutes, no GPU, 4 GB cap (run.sh)
set -e
cd "$(dirname "$0")"
mkdir -p ../out/img
python3 pagemap.py > ../out/pagemap.txt
pdftotext ../scan-1852-nisbet/source/1852-nisbet.pdf ../out/nisbet.txt
python3 foundation.py
python3 decide.py > ../out/open.txt
./run.sh slant.py
./run.sh machine.py
python3 missing.py
python3 layout.py
