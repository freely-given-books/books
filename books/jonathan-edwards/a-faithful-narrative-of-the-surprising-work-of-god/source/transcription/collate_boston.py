"""Boston reader text vs Kraken + Tesseract (agreeing readings only).  collate_boston.py FIRST LAST"""
import json, re, subprocess, sys
from pathlib import Path
from difflib import SequenceMatcher
W = Path('/home/courtney/Projects/fgbooks/work/surprising-work')
FN = W / 'faithful-narrative'
first, last = int(sys.argv[1]), int(sys.argv[2])
TOK = re.compile(r"[A-Za-z0-9]+(?:['’][A-Za-z]+)*|[.,;:!?()\[\]&]")
def k(t): return t.replace('’', "'").lower().replace('f', 's')
def join_hy(lines):
    s = ''
    for l in lines:
        l = l.strip()
        if not l: continue
        if s.endswith(('-', '¬', '⸗')): s = s[:-1] + l
        else: s += ' ' + l
    return s
mt = []
for n in range(first, last + 1):
    f = FN / f'read/fix/b-{n:02d}.fix.txt'
    if not f.exists(): continue
    d = json.loads(subprocess.check_output([sys.executable, str(W / 'scripts/applyfix.py'), str(FN / f'read/sheets/b-{n:02d}.sheet.txt'), str(f)]))
    lines = []
    for L in d['lines']:
        t = re.sub(r'\{\{lost\}\}\S*', ' ', L['t']); t = re.sub(r'\[\[sic\]\]|\[\[\?|\]\]', ' ', t).replace('*', '').replace('"', ' " ')
        lines.append(t)
    mt += [(t, n) for t in TOK.findall(join_hy(lines))]
def engine(name):
    out = []
    for n in range(first, last + 1):
        p = FN / 'boston-1738' / name / 'pages' / f'{n:06d}.txt'
        if p.exists(): out += [(t, n) for t in TOK.findall(join_hy(p.read_text().replace('ſ', 's').splitlines()))]
    return out
a = [k(t) for t, _ in mt]
def opmap(x):
    b = [k(t) for t, _ in x]
    return {(i1, i2): ' '.join(b[j1:j2]) for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op == 'replace'}
kt = engine('kraken'); tt = engine('tesseract')
tm = opmap(tt); km = opmap(kt)
rows = [(mt[i1][1], ' '.join(t for t, _ in mt[max(0, i1 - 4):i1]) + ' [' + ' '.join(t for t, _ in mt[i1:i2]) + '] ' + ' '.join(t for t, _ in mt[i2:i2 + 3]), km[(i1, i2)]) for (i1, i2) in km if tm.get((i1, i2)) == km[(i1, i2)]]
print(len(mt), len(rows), 'agreed places')
with open(FN / f'read/collate-b-{first}-{last}.tsv', 'w') as f:
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
