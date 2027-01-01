"""MACRON_M for editorial.py, from build_tei.py --list: a line over a vowel stands for m where the
word with m is a word of the book (or its 1635 OCR) and the word with n is not; "thē" is them
unless its sentence reads "then" (THEN below, by context). Rewrites MACRON_M in editorial.py."""
import json, re, subprocess, sys
from collections import Counter
from pathlib import Path
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
R = Path.home() / "Projects/fgbooks/wt-bruised-reed"
ED = R / "books/richard-sibbes/the-bruised-reed/source/editorial.py"
THEN = ["the Gospell indeed [then]", "first called Iudges [then]", "faith or hope [then]",
        "no more the cause [then]", "to be otherwise [then]"]
_s = ED.read_text()
ED.write_text(re.sub(r"MACRON_M = \{[^}]*\}", "MACRON_M = set()", _s))
lst = subprocess.run([str(R / "colophon/.venv/bin/python"), str(R / "colophon/build_tei.py"),
                      str(ED.parent / "bruised-reed-1635.tcp.xml"), "--list"], capture_output=True, text=True).stdout
x = (W / "t1635/a1630-norm.xml").read_text()
voc = Counter(w.lower() for w in re.findall(r"[A-Za-z]+", re.sub(r"<[^>]+>", " ", x)))
for p in json.loads((W / "t1635/ocr.json").read_text()):
    for w in p["words"]:
        voc[w["s"].lower()] += 1
M = []
for m in re.finditer(r"macron\s+(\d+)\s+\[[nm]\]\s+'([^']+)'.*\n\s+(.*)", lst):
    i, wn, ctx = int(m.group(1)), m.group(2).lower(), m.group(3)
    if wn == "then":
        if not any(t in ctx for t in THEN):
            M.append(i)
        continue
    if wn in ("confort", "conmand", "ponpous", "peccatorun", "humanan", "conmad", "connad"):
        M.append(i); continue
    cands = [wn[:k] + "m" + wn[k + 1:] for k, c in enumerate(wn) if c == "n"]
    best = max((voc[c] for c in cands), default=0)
    if voc[wn] == 0 and best > 0:
        M.append(i)
s = ED.read_text()
s = re.sub(r"MACRON_M = \{[^}]*\}|MACRON_M = set\(\)", "MACRON_M = {" + ", ".join(map(str, sorted(set(M)))) + "}", s)
ED.write_text(s)
print(len(M), "macrons for m")
