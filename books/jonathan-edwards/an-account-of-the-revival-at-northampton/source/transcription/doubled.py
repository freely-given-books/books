#!/usr/bin/env python3
"""doubled.py : find a word fused to a repeat of itself ("Andand", "thethe", "Peoplespeople's", "Itit")
in every Edwards book's chapters/typ and chapters/modern (any case).   doubled.py [BOOKS_ROOT]
Exit 1 if anything is found. Real words go in ALLOW."""
import re, sys
from pathlib import Path
ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else '/home/courtney/Projects/fgbooks/wt-surprising/books/jonathan-edwards')
ALLOW = {'bonbon', 'murmur', 'tartar', 'mimic', 'mama', 'papa', 'dodo', 'tutu', 'cancan', 'beriberi', 'couscous'}   # real words (prefix match)
# a word of 2+ letters fused to itself: Andand, thethe, Peoplespeople's (case-insensitive repeat, remainder may continue)
PAT = re.compile(r"\b([A-Za-z]{2,})(?=\1)", re.I)
bad = 0
for f in sorted(ROOT.glob('*/chapters/*/*.typ')):
    if f.parent.name not in ('typ', 'modern'): continue
    for n, line in enumerate(f.read_text().splitlines(), 1):
        for m in re.finditer(r"[A-Za-z][A-Za-z']*", line):
            w = m.group(0); lw = w.lower().replace("'", '')
            if any(lw.startswith(a) for a in ALLOW): continue
            # the word starts with a stretch of 2+ letters repeated at once: and|and, it|it, peoples|people
            for k in range(2, len(lw) // 2 + 1):
                if lw[:k] == lw[k:2 * k]:
                    print(f'{f.relative_to(ROOT)}:{n}: {w}'); bad += 1; break
print('doubled.py:', 'CLEAN' if not bad else f'{bad} found')
sys.exit(1 if bad else 0)
