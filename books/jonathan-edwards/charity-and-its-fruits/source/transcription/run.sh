#!/bin/sh
# run a script that needs Pillow/numpy under a memory cap
exec systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 uv run --no-project --with pillow --with numpy python "$@"
