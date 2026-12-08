"""Morning and Evening: old and British spellings in chapters/typ, and words no dictionary knows
(likely misprints), for modernize.py's tables.   colophon/.venv/bin/python -I spellsurvey.py"""
import re
import sys
from collections import Counter
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK.parents[2] / "colophon"))
from spellchecker import SpellChecker  # noqa: E402

words = Counter()
where = {}
for f in sorted((BOOK / "chapters/typ").rglob("*.typ")):
    t = f.read_text()
    t = re.sub(r"#[a-z-]+(?=\[)|#import.*", " ", t)
    for w in re.findall(r"[A-Za-z][A-Za-z’'-]*[A-Za-z]|[A-Za-z]", t):
        words[w] += 1
        where.setdefault(w, f.stem)
lower = Counter()
for w, n in words.items():
    lower[w.lower()] += n
PAT = re.compile(r"(our|ours|oured|ouring|ourable|ourite|ence|ences|lled|lling|ller|llers|llous|lment"
                 r"|tre|tres|bre|gre|ise|ised|ising|isation|yse|ness)$")
SPECIAL = re.compile(r"^(to-day|to-morrow|to-night|shew|shewn|shewed|grey|plough|waggon|connexion|gaol"
                     r"|cheque|mould|moult|ancle|despatch|enquire|enquiry|fulness|dulness|skilful|wilful"
                     r"|instil|fulfil|fulfils|fulfilment|towards|afterwards|upwards|downwards|forwards|backwards"
                     r"|whilst|amongst|learnt|spelt|spilt|burnt|dreamt|leapt|dropt|blest|stript|axe|draught"
                     r"|practise|practised|licence|programme|labour|honour|saviour|neighbour|favour)", re.I)
sp = SpellChecker()
print("## old or British forms")
for w, n in sorted(lower.items()):
    if SPECIAL.match(w) or (PAT.search(w) and w.endswith(("our", "ours", "oured", "ouring", "ourable", "ourite",
                                                          "lled", "lling", "ller", "llers", "llous", "tre", "tres", "fence", "fences",
                                                          "lment", "dulness", "fulness"))):
        print(n, w)
print("## elided -'d / -’d")
for w, n in sorted(lower.items()):
    if re.search(r"[’']d$", w) or re.search(r"[’']st$", w):
        print(n, w)
print("## unknown to the dictionary (once or twice)")
for w, n in sorted(words.items()):
    lw = w.lower().replace("’", "'")
    if n <= 2 and "-" not in lw and len(lw) > 2 and not w[0].isupper() and sp.word_usage_frequency(lw.strip("'")) < 2e-8:
        print(n, w, where[w])
