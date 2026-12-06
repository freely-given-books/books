#!/bin/sh
# fit_try.sh A B: set ch14's tracking to A and ch15's to B, build the PDF, print the faults.
F=/home/courtney/Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/the-bruised-reed.typ
python3 - "$1" "$2" <<'PY'
import re, sys
p = "/home/courtney/Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/the-bruised-reed.typ"
s = open(p).read()
for ch, v in (("ch14", sys.argv[1]), ("ch15", sys.argv[2])):
    s = re.sub(r"(#set text\(tracking: )[-0-9.]+em(\)\n  #include \"chapters/typ/" + ch + ")", r"\g<1>" + v + r"em\2", s)
open(p, "w").write(s)
PY
cd /home/courtney/Projects/fgbooks/wt-bruised-reed && ./fgb pdf the-bruised-reed 2>&1 | grep -E "^page:|WARNING|lulu: [0-9]" | sed "s/^/[$1 $2] /"
