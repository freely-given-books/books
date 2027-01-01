#!/usr/bin/env python3
"""machine-text.txt + the readings taken on the page images -> settled-text.txt.   settle.py [--check]

  open-readings.tsv   every unsettled place of pp. 1-530 (page, line, nth place in the line)
  line-edits.tsv      small capitals, lines the engines broke, the introduction's places
  italics.tsv         words whose italic the slant measure had wrong (page, line, word, nth in the line, I or r)
  front-pages.txt     title page, its back, contents, and pp. 302-303, typed from the images

Marks in settled-text.txt: '=== p. N' page; one printed line to a line; '¶ ' a paragraph begins; _italic_; <sc>small
capitals</sc> (large and small letters as printed); '-|' the print's line-end hyphen; '#L' lecture number or heading, '#T' title
line, '#S' the lecture's text of Scripture, '#P' title-page line, '#C' contents entry, '#G' signature, '#D' date, '#E' The End."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TITLES = {1: (2, 11), 38: (3, 9), 73: (3, 6), 96: (3, 4), 139: (2, 3), 161: (2, 3), 185: (2, 4), 226: (3, 4), 268: (3, 4), 294: (3, 4),
          318: (3, 5), 361: (4, 5), 386: (2, 3), 410: (3, 4), 436: (4, 8), 463: (2, 8)}     # page: (last title line, last Scripture line)
ORDER = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix'] + [str(n) for n in range(1, 531)]
WORD = re.compile(r"[A-Za-z0-9]+(?:[’'&-][A-Za-z0-9]+)*")


def pages(name):
    out, cur = {}, None
    for l in (HERE / name).read_text(encoding='utf-8').split('\n'):
        m = re.match(r'=== p\. (\S+)$', l)
        if m:
            cur = out.setdefault(m[1], [])
        elif cur is not None and l.strip() and not l.startswith('# '):
            cur.append(l)
    return out


def rows(name):
    for l in (HERE / name).read_text(encoding='utf-8').split('\n')[1:]:
        if l:
            yield l.split('\t')


def plain(line):
    """(text without underscores, italic flag of each character)"""
    t, f, on = '', [], False
    for c in line:
        if c == '_':
            on = not on
        else:
            t += c
            f.append(on)
    return t, f


def words(t):
    """spans of words, tags left out"""
    masked = re.sub(r'</?sc>', lambda m: ' ' * len(m[0]), t)
    return [m.span() for m in WORD.finditer(masked)]


def mark(t, flags, sp):
    """underscores round each run of italic words on the line"""
    runs = []
    for k, (a, b) in enumerate(sp):
        if not flags[k]:
            continue
        if t[b:b + 2] == '-|':
            b += 2
        if t[a - 1:a] == '&':
            a -= 1
        if t[a - 3:b] == 'i. e' and t[b:b + 1] == '.':
            b += 1
        if runs and runs[-1][2] == k - 1 and '<' not in t[runs[-1][1]:a]:
            runs[-1][1:] = [b, k]
        else:
            runs.append([a, b, k])
    for a, b, _ in reversed(runs):
        t = t[:a] + '_' + t[a:b] + '_' + t[b:]
    return t


def build(italics=True):
    P = pages('machine-text.txt')
    opens = {}
    for p, l, n, old, new, *_ in rows('open-readings.tsv'):
        opens.setdefault((p, int(l)), []).append((old, new))
    for (p, l), ed in opens.items():
        for old, new in ed:
            assert P[p][l - 1].count(old) >= 1, (p, l, old)
            P[p][l - 1] = P[p][l - 1].replace(old, new, 1)
    for p, l, old, new, _ in rows('line-edits.tsv'):
        s = P[p][int(l) - 1]
        assert s.count(old) == 1, (p, l, old, s)
        P[p][int(l) - 1] = s.replace(old, new.replace('\\n', '\n'))
    P.update(pages('front-pages.txt'))
    for p in P:
        P[p] = [x.replace('& c', '&c') for x in P[p]]
    for p, (t, s) in TITLES.items():
        for i in range(s):
            x = P[str(p)][i].removeprefix('¶ ')
            P[str(p)][i] = ('#L ' if i == 0 else '#T ' if i < t else '#S ') + x
    P['530'][7] = '#E ' + P['530'][7]
    ed = {}
    if italics:
        for p, l, w, n, to in rows('italics.tsv'):
            ed.setdefault((p, int(l)), []).append((w, int(n), to == 'I'))
    for p in P:
        if p in ('i', 'ii', 'vii', 'viii', 'ix'):
            continue
        for i, line in enumerate(P[p], 1):
            t, f = plain(line)
            sp = words(t)
            fl = [f[a] for a, _ in sp]
            for w, n, to in ed.get((p, i), []):
                k = [k for k, (a, b) in enumerate(sp) if t[a:b] == w][n - 1]
                assert fl[k] != to, (p, i, w, 'already so')
                fl[k] = to
            P[p][i - 1] = mark(t, fl, sp)
    return P


def text(P):
    out = []
    for p in ORDER:
        out.append(f'=== p. {p}')
        out += [y for x in P[p] for y in x.split('\n') if y.strip()]
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    s = text(build())
    left = [l for l in s.split('\n') if re.search(r'[{}~∅"\']|[^\x00-\x7f“”‘’—–¶]', l)]
    f = HERE / 'settled-text.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == s
        print('settled-text.txt', 'is up to date' if ok else 'DIFFERS')
        sys.exit(not ok)
    f.write_text(s, encoding='utf-8')
    print(len(s.split('\n')), 'lines;', len(left), 'lines with a mark left over', left[:20])
