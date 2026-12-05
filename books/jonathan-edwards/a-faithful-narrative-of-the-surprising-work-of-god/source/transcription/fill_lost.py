"""Fill Boston's {{lost}} places from London 1737 (reader-verified later).
  fill_lost.py FIXDIR SHEETDIR LONDON_BUNDLE OUT_PREFIX [first last]
Writes OUT_PREFIX.filled.json (pages -> lines with fills as {{lost:Xxx}}) and OUT_PREFIX.report.tsv.
Boston words are keyed (lower case, s=f=long s, punctuation dropped); London = Kraken text (ſ->s) with
Tesseract as a second reading. A lost fragment is filled when the aligned London word(s) between its
matched neighbours end with the visible letters; otherwise it is flagged."""
import json, re, subprocess, sys
from difflib import SequenceMatcher
from pathlib import Path

fixdir, sheetdir, lb, outp = (Path(a) for a in sys.argv[1:5])
first = int(sys.argv[5]) if len(sys.argv) > 5 else 1
last = int(sys.argv[6]) if len(sys.argv) > 6 else 999
HERE = Path(__file__).parent


def key(w):
    w = w.replace('ſ', 's').lower()
    w = re.sub(r"[^a-z0-9]", '', w).replace('f', 's')
    return w


def boston_pages():
    pages = []
    for f in sorted(fixdir.glob('b-*.fix.txt')):
        n = int(f.stem.split('-')[1].split('.')[0])
        if not (first <= n <= last): continue
        sh = sheetdir / f'b-{n:02d}.sheet.txt'
        d = json.loads(subprocess.check_output([sys.executable, str(HERE / 'applyfix.py'), str(sh), str(f)]))
        pages.append((n, d))
    return pages


def london_tokens(sub):
    toks = []
    d = lb / sub / 'pages'
    for p in sorted(d.glob('*.txt')):
        n = int(p.stem)
        for ln, line in enumerate(p.read_text().replace('ſ', 's').splitlines(), 1):
            line = re.sub(r'\s+', ' ', line).strip()
            if line.endswith(('-', '¬')) :
                line = line[:-1] + '\x00'          # join with next line's first word
            for w in line.split(' '):
                if w: toks.append((w, n, ln))
    # join hyphenated line ends
    out = []; carry = ''
    for w, n, ln in toks:
        if carry:
            w = carry + w; carry = ''
        if w.endswith('\x00'):
            carry = w[:-1]; continue
        out.append((w, n, ln))
    return out


LK = london_tokens('kraken')
LT = london_tokens('tesseract')
bt = []   # Boston tokens: (word, page, line, kind) kind: plain | frag | gap
for n, d in boston_pages():
    for L in d['lines']:
        if L['other'] or L['h'] == 1 and n < 3: pass
        t = L['t']
        if not t.strip(): continue
        for w in t.split(' '):
            if not w: continue
            if w.startswith('{{lost}}'):
                rest = w[len('{{lost}}'):]
                bt.append((w, n, L['n'], 'frag' if rest else 'gap'))
            else:
                bt.append((w, n, L['n'], 'plain'))
bkey = [key(w) if k == 'plain' else None for w, _, _, k in bt]
# align plain Boston tokens to London Kraken tokens
plain_idx = [i for i, k in enumerate(bkey) if k]
a = [bkey[i] for i in plain_idx]
res = {}
for name, L in (('K', LK), ('T', LT)):
    b = [key(w) for w, _, _ in L]
    sm = SequenceMatcher(None, a, b, autojunk=False)
    m = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): m[plain_idx[blk.a + k]] = blk.b + k
    res[name] = (L, m)


def candidate(name, i):
    L, m = res[name]
    lo = next((m[j] for j in range(i - 1, -1, -1) if j in m), None)
    hi = next((m[j] for j in range(i + 1, len(bt)) if j in m), None)
    if lo is None or hi is None or hi - lo > 6: return None
    return [w for w, _, _ in L[lo + 1:hi]]


rows = []; fills = {}
for i, (w, n, ln, kind) in enumerate(bt):
    if kind == 'plain': continue
    frag = w[len('{{lost}}'):]
    cands = {nm: candidate(nm, i) for nm in 'KT'}
    status = 'flag'; fill = None
    for nm in 'KT':
        c = cands[nm]
        if c is None: continue
        if kind == 'frag':
            for cw in c:
                core = re.sub(r"^[^A-Za-z]*|[^A-Za-z]*$", '', cw)
                if key(cw).endswith(key(frag)) and len(key(cw)) > len(key(frag)):
                    fill = cw; break
            # a lost line start can also be a fragment joined to a hyphenated word: accept the whole London word
        elif kind == 'gap' and 1 <= len(c) <= 3:
            fill = ' '.join(c)
        if fill: break
    agree = (cands['K'] is not None and cands['T'] is not None and cands['K'] == cands['T'])
    if fill: status = 'ok' if agree else 'one-engine'
    rows.append((n, ln, w, fill or '', status, ' '.join(cands['K'] or []), ' '.join(cands['T'] or [])))
    fills[(n, ln, i)] = fill
(outp.parent).mkdir(parents=True, exist_ok=True)
with open(str(outp) + '.report.tsv', 'w') as f:
    f.write('page\tline\tboston\tfill\tstatus\tlondonK\tlondonT\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
c = {}
for r in rows: c[r[4]] = c.get(r[4], 0) + 1
print(len(rows), 'lost places', c)
