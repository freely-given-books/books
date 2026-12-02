#!/bin/sh
# The whole 1635 transcription from the work files, in order (every step resumable and
# re-runnable): apply the decisions, recheck against the OCR, polish the punctuation, finalize.
set -e
cd /home/courtney/Projects/fgbooks/work/the-bruised-reed/scripts
P=/home/courtney/Projects/fgbooks/wt-bruised-reed/colophon/.venv/bin/python
$P apply.py
SRC=t1635/bruised-reed-1635.tcp.xml ALIGN=t1635/recheck-align.json DECIDE=t1635/recheck-decide.json $P align.py >/dev/null
SRC=t1635/bruised-reed-1635.tcp.xml ALIGN=t1635/recheck-align.json DECIDE=t1635/recheck-decide.json $P decide.py
$P polish.py
$P finalize.py
