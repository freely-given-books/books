#!/bin/sh
# Rebuild the machine pass from editorial.py and re-apply the review edits (refstyle; the hand
# edits in review/edits_*.py), then sync and check.
set -e
W=/home/courtney/Projects/fgbooks/wt-bruised-reed
B=$W/books/richard-sibbes/the-bruised-reed
PY=$W/colophon/.venv/bin/python
$PY /home/courtney/Projects/fgbooks/work/the-bruised-reed/scripts/macrons.py
cd $B/source
$PY $W/colophon/build_tei.py bruised-reed-1635.tcp.xml the-bruised-reed.tei.xml
rm -f ../chapters/typ/*.typ
$PY $W/colophon/tei_extract.py the-bruised-reed.tei.xml ../chapters/typ --layer reg
cd $W
python3 /home/courtney/Projects/fgbooks/work/the-bruised-reed/review/refspace.py
$PY colophon/refstyle.py books/richard-sibbes/the-bruised-reed --write --report /home/courtney/Projects/fgbooks/work/the-bruised-reed/refstyle-report.txt
cd $B/chapters/typ
sed -i -e 's/the holy Ghost/the Holy Ghost/g' -e 's/\bwch\b/which/g' -e 's/\bwth\b/with/g' *.typ
python3 /home/courtney/Projects/fgbooks/work/the-bruised-reed/review/review_edits.py
[ -n "$STOP_BEFORE_NUMBERS" ] && exit 0
python3 /home/courtney/Projects/fgbooks/work/the-bruised-reed/review/numbers.py
python3 /home/courtney/Projects/fgbooks/work/the-bruised-reed/review/gen_numerals.py
cd $W && $PY /home/courtney/Projects/fgbooks/work/the-bruised-reed/review/levels.py
cd $W && ./fgb sync the-bruised-reed > /home/courtney/Projects/fgbooks/work/the-bruised-reed/sync.log 2>&1 && ./fgb check the-bruised-reed 2>&1 | grep -E "^\[|OK|FAIL" || true
