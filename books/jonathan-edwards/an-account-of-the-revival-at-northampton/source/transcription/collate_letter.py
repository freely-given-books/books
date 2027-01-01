import re, sys
from pathlib import Path
from difflib import SequenceMatcher
W = Path('/home/courtney/Projects/fgbooks/work/surprising-work/christian-history')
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
# mine
mine = []
cur = None
for line in (W / 'read/letter.assembled.txt').read_text().splitlines():
    m = re.match(r'\[\[pb (\S+) \| (\w+) p(\d+)\]\]', line)
    if m: cur = (m.group(2), int(m.group(3)), m.group(1)); buf = []; mine.append([cur, []]); continue
    mine[-1][1].append(line.lstrip('¶ ').replace('*', '').replace('"', ' " ').replace('“', ' " '))
mt = []
for cur, lines in mine:
    s = join_hy(lines)
    mt += [(t, cur) for t in TOK.findall(s)]
def engine(name):
    kt = []
    for cur, _ in mine:
        c, n, pb = cur
        p = W / c / name / 'pages' / f'{n:06d}.txt'
        lines = [l for l in p.read_text().replace('ſ', 's').splitlines()]
        kt += [(t, cur) for t in TOK.findall(join_hy(lines))]
    return kt
a = [k(t) for t, _ in mt]
kt = engine('kraken'); tt = engine('tesseract')
def ops(x):
    b = [k(t) for t, _ in x]
    return {(i1, i2): ' '.join(b[j1:j2]) for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != 'equal'}, SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
tops, _ = ops(tt)
b = [k(t) for t, _ in kt]
sm = SequenceMatcher(None, a, b, autojunk=False)
rows = []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal': continue
    # keep only places where Tesseract differs from the reader's text in the same span, in the same way
    if tops.get((i1, i2)) != ' '.join(b[j1:j2]): continue
    if op == 'insert' and (j2 - j1) <= 1 and kt[j1][0] in '.,;:' : pass
    ctx = ' '.join(t for t, _ in mt[max(0, i1 - 4):i1]) + ' [' + ' '.join(t for t, _ in mt[i1:i2]) + '] ' + ' '.join(t for t, _ in mt[i2:i2 + 3])
    pg = mt[min(i1, len(mt) - 1)][1]
    rows.append((pg[0], pg[1], pg[2], op, ctx, ' '.join(t for t, _ in kt[j1:j2])))
print(len(mt), len(kt), len(rows))
with open(W / 'read/letter.kraken-diff.tsv', 'w') as f:
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
