#!/usr/bin/env python3
"""../CF1852.tcp.xml against settled-text.txt: the same words, stops, italics, small capitals, paragraphs, pages, in order.
The source is read back by its own route (ElementTree), not with the emitter's code."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
HERE = Path(__file__).resolve().parent
N = '{http://www.tei-c.org/ns/1.0}'
root = ET.parse(HERE.parent / 'CF1852.tcp.xml').getroot()
A, pb = [], []          # (character, italic, small capitals); block starts as '¶'
BLOCK = {'p', 'head', 'item', 'signed', 'dateline', 'trailer'}


def put(t, i, s):
    A.extend((c, i, s) for c in t or '' if not c.isspace())


def walk(e, i, s):
    n = e.tag.removeprefix(N)
    if n in BLOCK:
        A.append(('¶', 0, 0))
    if n == 'pb':
        pb.append((e.get('n'), e.get('break'), sum(c[0] != '¶' for c in A)))
    if n == 'g':
        assert e.get('ref') == 'char:EOLhyphen'
        A.append(('\x02', 0, 0))
    i, s = i or n == 'hi', s or e.get('rend') in ('smallcaps', 'small-capitals')
    put(e.text, i, s)
    for c in e:
        walk(c, i, s)
        put(c.tail, i, s)


walk(root.find(N + 'text'), False, False)
B, pages, prev = [], [], ''
for l in (HERE / 'settled-text.txt').read_text(encoding='utf-8').rstrip('\n').split('\n'):
    m = re.match(r'=== p\. (\S+)$', l)
    if m:
        pages.append((m[1], sum(c[0] != '¶' for c in B)))
        continue
    m = re.match(r'(#\w|¶) (.*)$', l)
    mk, t = (m[1], m[2]) if m else ('', l)
    if mk and not (mk in ('#T', '#S') and mk == prev):
        B.append(('¶', 0, 0))
    prev = mk or prev
    i = s = False
    t = t.replace(' | ', ' ') if mk == '#C' else t
    for c in re.sub(r'<sc>', '\x04', t.replace('</sc>', '\x05').replace('-|', '\x02')):
        if c == '_':
            i = not i
        elif c in '\x04\x05':
            s = c == '\x04'
        elif not c.isspace():
            B.append((c, i, s) if c != '\x02' else (c, 0, 0))
bad = 0
assert len(A) == len(B), (len(A), len(B))
kept = 0
for k, (a, b) in enumerate(zip(A, B)):
    if a[0] == '-' and b[0] == '\x02':
        kept += 1           # a compound's own hyphen at a line end
    elif (a[0], bool(a[1]), bool(a[2])) != (b[0], bool(b[1]), bool(b[2])):
        bad += 1
        print('differs at', k, a, b, ''.join(c[0] for c in B[k - 20:k + 20]))
        if bad > 10:
            sys.exit(1)
assert [p[0] for p in pb] == [p[0] for p in pages], 'pages'
late = [(p, q) for p, q in zip(pb, pages) if p[2] != q[1]]
assert all(p[1] == 'no' and p[2] > q[1] for p, q in late), late


def spaced(x):          # the same words: spaces as well as letters
    return re.sub(r'\s+', ' ', x).strip()


src = spaced(' '.join(''.join('\x02' if y.tag == N + 'g' else '' for y in ()) or ''.join(e.itertext()) for e in root.find(N + 'text').iter() if e.tag.removeprefix(N) in BLOCK))
t = '\n'.join(l for l in (HERE / 'settled-text.txt').read_text(encoding='utf-8').split('\n') if not l.startswith('==='))
t = re.sub(r'(—(?:</?sc>|_)*)\n(?:#S )?(?![#¶])', r'\1', t)        # a dash at a line's end or head is printed close
t = re.sub(r'\n(?:#S )?(?=(?:</?sc>|_)*—)', '', t)
t = re.sub(r'(?m)^(#\w|¶) ', '', t).replace(' | ', ' ')
t = re.sub(r'</?sc>|_', '', t)
keep = {c.split('\t')[0] for c in (HERE / 'hyphens.tsv').read_text().split('\n')[1:]}
ws, wt = src.split(), spaced(t.replace('-|\n', '\x02')).split()
assert len(ws) == len(wt), (len(ws), len(wt))
assert all(x == y.replace('\x02', '') or x == y.replace('\x02', '-') for x, y in zip(ws, wt)), [(x, y) for x, y in zip(ws, wt) if x not in (y.replace('\x02', ''), y.replace('\x02', '-'))][:5]
print(f'{len(ws)} words, {len(A)} signs the same; {sum(c[0] == chr(2) for c in A)} divided words, {kept} line-end hyphens kept as the word\'s own; '
      f'{len(pb)} pages in order, {len(late)} of them inside a divided word; {sum(c[0] == "¶" for c in A)} blocks')
