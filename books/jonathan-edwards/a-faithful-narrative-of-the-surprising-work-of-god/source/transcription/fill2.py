"""Fill Boston's lost letters/words from London 1737 and write the supplied text.
  fill2.py OUTDIR
Reads read/fix + read/sheets (reader's Boston text), london-1737 Kraken + Tesseract.
A run of consecutive lost-marked tokens is filled from the London words between the aligned plain
neighbours; Boston's visible letters win.  Supplied letters are written [[s:letters]] (for words) or
[[s:word word]] (for whole words).  Writes OUTDIR/b-NN.filled.json and OUTDIR/lostfill.tsv
(status ok = both London readings agree and fit the visible letters; one = one engine only;
flag = no fit: a reader must look at London's page)."""
import json, re, subprocess, sys
from difflib import SequenceMatcher
from pathlib import Path
W = Path('/home/courtney/Projects/fgbooks/work/surprising-work')
FN = W / 'faithful-narrative'
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
LB = FN / 'london-1737'
M = '{{lost}}'


def key(w):
    w = w.replace('ſ', 's').lower()
    return re.sub(r"[^a-z0-9]", '', w).replace('f', 's')


def london(sub):
    toks = []
    for p in sorted((LB / sub / 'pages').glob('*.txt')):
        n = int(p.stem)
        carry = ''
        for ln, line in enumerate(p.read_text().replace('ſ', 's').splitlines(), 1):
            line = re.sub(r'\s+', ' ', line).strip()
            if not line: continue
            hy = line.endswith(('-', '¬'))
            if hy: line = line[:-1]
            ws = line.split(' ')
            if carry: ws[0] = carry + ws[0]; carry = ''
            if hy: carry = ws.pop()
            toks += [(w, n, ln) for w in ws if w]
    return toks


LK, LT = london('kraken'), london('tesseract')
pages = {}
for f in sorted((FN / 'read/fix').glob('b-*.fix.txt')):
    n = int(f.stem.split('-')[1].split('.')[0])
    pages[n] = json.loads(subprocess.check_output([sys.executable, str(W / 'scripts/applyfix.py'), str(FN / f'read/sheets/b-{n:02d}.sheet.txt'), str(f)]))
bt = []   # (word, page, lineidx)
for n in sorted(pages):
    for li, L in enumerate(pages[n]['lines']):
        if L['other']: continue
        for w in L['t'].split(' '):
            if w: bt.append((w, n, li))
islost = [M in w for w, _, _ in bt]
bkey = [None if islost[i] else key(re.sub(r'\[\[\??|\]\]|\[\[sic\]\]', '', w)) for i, (w, _, _) in enumerate(bt)]
bkey = [k if k else None for k in bkey]
plain = [i for i, k in enumerate(bkey) if k]
a = [bkey[i] for i in plain]
maps = {}
for name, L in (('K', LK), ('T', LT)):
    b = [key(w) for w, _, _ in L]
    sm = SequenceMatcher(None, a, b, autojunk=False)
    m = {}
    for blk in sm.get_matching_blocks():
        for t in range(blk.size): m[plain[blk.a + t]] = blk.b + t
    maps[name] = (L, m)


def where(name, lo_i, hi_i):
    L, m = maps[name]
    lo = next((m[j] for j in range(lo_i, -1, -1) if j in m), None)
    hi = next((m[j] for j in range(hi_i, len(bt)) if j in m), None)
    a_ = L[lo][1:] if lo is not None else None
    b_ = L[hi][1:] if hi is not None else None
    return a_, b_


def cand(name, lo_i, hi_i):
    L, m = maps[name]
    lo = next((m[j] for j in range(lo_i, -1, -1) if j in m), None)
    hi = next((m[j] for j in range(hi_i, len(bt)) if j in m), None)
    if lo is None or hi is None or hi <= lo or hi - lo > 8: return None
    return [w for w, _, _ in L[lo + 1:hi]]


def build(tok, c, stem=''):
    """Boston token (with a {{lost}} mark) + London words -> text with [[s:..]] supplied parts, or None."""
    pre, _, post = tok.partition(M)
    post = post.replace(M, '')
    plain_pre = re.sub(r'[*"]', '', pre); plain_post = re.sub(r'[*"]', '', post)
    kpre, kpost = key(plain_pre), key(plain_post)
    if not c: return None
    if not kpre and not kpost and not pre.strip('*"') and post.strip('*"'):
        # punctuation-only visible part after the lost letters: fill = the London word without that punctuation
        w = c[-1]
        if w.endswith(post.strip('*"')) and len(c) == 1:
            return '[[s:' + w[:len(w) - len(post.strip('*"'))] + ']]' + post
    if not kpre: pre = ''
    if not kpost: post = ''
    if stem:
        # previous Boston line ended with this word's first part and a hyphen: London's word begins with it
        w0 = c[0] if len(c) == 1 else None
        if w0 is None: return None
        rest = w0[len(stem):] if key(w0).startswith(key(stem)) and len(key(w0)) > len(key(stem)) else w0
        if len(c) == 1 and not pre and post:
            if key(rest).endswith(kpost) and len(rest) >= len(plain_post):
                return '[[s:' + rest[:len(rest) - len(plain_post)] + ']]' + post
        return None
    if not pre and not post:
        return '[[s:' + ' '.join(c) + ']]' if len(c) <= 4 and AGREE else None
    if pre and not post:
        w = c[0]
        if kpre and key(w).startswith(kpre) and len(key(w)) >= len(kpre):
            rest = w[len(re.sub(r'^\W+', '', plain_pre)) if w[:1].isalnum() else len(plain_pre):]
            extra = ' '.join(c[1:])
            return pre + '[[s:' + rest + (' ' + extra if extra else '') + ']]'
        return None
    if post and not pre:
        w = c[-1]
        if kpost and key(w).endswith(kpost):
            head = re.sub(r'[A-Za-z0-9\'’]*$', '', w[:len(w) - len(post)]) if False else w[:len(w) - len(plain_post)]
            lead = ' '.join(c[:-1])
            return '[[s:' + (lead + ' ' if lead else '') + head + ']]' + post
        return None
    # both
    w = c[0]
    if key(w).startswith(kpre) and key(w).endswith(kpost) and len(c) == 1 and len(w) >= len(plain_pre) + len(plain_post):
        mid = w[len(plain_pre):len(w) - len(plain_post)]
        return pre + '[[s:' + mid + ']]' + post
    return None


FIX = {}
TEXT_OVERRIDE = {'82.40.30075': 'go [[s:to He]]ll*'}   # run of two tokens, three London words (go / to Hell)
fx = FN / 'read/london-fixes.tsv'
if fx.exists():
    for l in fx.read_text().splitlines():
        if '\t' in l and not l.startswith('#'):
            a_, b_ = l.split('\t', 1); FIX[a_.strip()] = b_.split()
REPR = {}
rf = FN / 'read/reprint-fixes.tsv'
if rf.exists():
    for l in rf.read_text().splitlines():
        parts = l.split('\t')
        if len(parts) >= 2 and not l.startswith('#'):
            if parts[1] == 'UNSURE' and len(parts) >= 3:
                m_ = re.match(r'\s*"?([^"\s]+)', parts[2]); FIX.setdefault(parts[0].strip(), [m_.group(1)] if m_ else []); REPR[parts[0].strip()] = 'u'
            elif parts[1] not in ('NO', 'ALT'):
                FIX[parts[0].strip()] = parts[1].split(); REPR[parts[0].strip()] = 'r'
res = {}   # (page, lineidx) -> list of (token index, text)
rows = []
i = 0
while i < len(bt):
    if not islost[i]: i += 1; continue
    j = i
    while j + 1 < len(bt) and islost[j + 1]: j += 1
    run = bt[i:j + 1]
    cs = {nm: cand(nm, i - 1, j + 1) for nm in 'KT'}
    rid = f"{run[0][1]}.{run[0][2] + 1}.{i}"
    if rid in FIX:
        cs = {'K': FIX[rid], 'T': FIX[rid]}
    texts = {}
    for nm in 'KT':
        c = cs[nm]
        if c is None: texts[nm] = None; continue
        AGREE = cs['K'] is not None and cs['K'] == cs['T']
        stem = ''
        if i > 0 and not islost[i - 1] and bt[i - 1][1] == run[0][1] and bt[i - 1][0].rstrip('*"').endswith('-'):
            stem = re.sub(r'[*"\[\]?]|\-$', '', bt[i - 1][0].rstrip('*"')[:-1] + '')
        if len(run) == 1: texts[nm] = build(run[0][0], c, stem)
        elif len(run) == len(c):
            parts = [build(run[q][0], [c[q]], stem if q == 0 else '') for q in range(len(run))]
            texts[nm] = ' '.join(parts) if all(parts) else None
        else: texts[nm] = None
    t = texts['K'] if texts['K'] else texts['T']
    if rid in TEXT_OVERRIDE: t = TEXT_OVERRIDE[rid]; texts['K'] = texts['T'] = t
    if t and rid in REPR: t = t.replace('[[s:', '[[r:' if REPR[rid] == 'r' else '[[u:')
    st = 'flag'
    if t:
        st = 'ok' if texts['K'] and texts['K'] == texts['T'] else 'one'
    for q, (w, n, li) in enumerate(run):
        res[(n, li, i + q)] = (t if (t and q == 0) else (w if not t else ''), st)
    wa, wb = where('K', i - 1, j + 1)
    wh = (f"{wa[0]}:{wa[1]}" if wa else '?') + '-' + (f"{wb[0]}:{wb[1]}" if wb else '?')
    ctx = ' '.join(re.sub(r'\[\[\??|\]\]', '', w) for w, _, _ in bt[max(0, i - 4):i]) + ' <<' + ' '.join(w for w, _, _ in run) + '>> ' + ' '.join(re.sub(r'\[\[\??|\]\]', '', w) for w, _, _ in bt[j + 1:j + 5])
    rows.append((rid, run[0][1], run[0][2] + 1, ' '.join(w for w, _, _ in run), t or '', st, ' '.join(cs['K'] or []), ' '.join(cs['T'] or []), wh, ctx))
    i = j + 1
with open(OUT / 'lostfill.tsv', 'w') as f:
    f.write('id\tpage\tline\tboston\tfilled\tstatus\tlondonK\tlondonT\tlondon_pdfpage:line\tcontext\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
cnt = {}
for r in rows: cnt[r[5]] = cnt.get(r[5], 0) + 1
print(len(rows), 'runs', cnt)

# write the filled pages
lineTok = {}
for i, (w, n, li) in enumerate(bt):
    lineTok.setdefault((n, li), []).append(i)
for n, d in pages.items():
    for li, L in enumerate(d['lines']):
        if L['other'] or (n, li) not in lineTok: L['tf'] = L['t']; continue
        parts = []
        for i in lineTok[(n, li)]:
            if islost[i]:
                v = res.get((n, li, i))
                parts.append(v[0] if v else bt[i][0])
            else: parts.append(bt[i][0])
        L['tf'] = ' '.join(p for p in parts if p != '')

# a word split over two Boston lines: the lost part of the first line is only the hyphen when the next line
# already carries the rest of the word (the machine and the readers gave the whole remainder)
seq = [(n, L) for n in sorted(pages) for L in pages[n]['lines'] if not L['other'] and L.get('tf', '').strip()]
dups = []
for k in range(len(seq) - 1):
    L = seq[k][1]; nx = seq[k + 1][1]['tf'].lstrip('*')
    m = re.search(r'\[\[([sru]):([^\]]*)\]\](\*?)$', L['tf'])
    if not m: continue
    frag = m.group(2).strip()
    letters = re.sub(r'[^A-Za-z]', '', frag)
    if len(letters) >= 2 and re.sub(r'[^A-Za-z]', '', nx[:len(frag) + 3]).lower().startswith(letters.lower()) and nx.lower().startswith(frag.lower()[:len(letters)]):
        dups.append((seq[k][0], frag))
        L['tf'] = L['tf'][:m.start()] + f'[[{m.group(1)}:-]]' + m.group(3)
(OUT / 'hyphen-fixed.txt').write_text('\n'.join(f'{a}\t{b}' for a, b in dups) + '\n')
for n, d in pages.items():
    (OUT / f'b-{n:02d}.filled.json').write_text(json.dumps(d, ensure_ascii=False))
