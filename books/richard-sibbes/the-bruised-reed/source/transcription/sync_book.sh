#!/bin/sh
# Copy the transcription's scripts and decision files into the book (source/transcription/).
W=/home/courtney/Projects/fgbooks/work/the-bruised-reed
D=/home/courtney/Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/source/transcription
cp $W/scripts/*.py $W/scripts/*.sh $D/
cp $W/t1635/word-decisions.txt $W/t1635/region-decisions.txt $W/t1635/fixups.txt $W/t1635/token-fixes.txt $D/
mkdir -p $D/review $D/fullread
cp $W/review/*.py $D/review/
cp $W/fullread/*.jsonl $W/fullread/rejected.txt $W/fullread/BRIEF.md $D/fullread/
