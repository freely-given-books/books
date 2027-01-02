#!/usr/bin/env python3
"""settled-text.txt -> ../CF1852.tcp.xml, a TCP-style TEI source for colophon.   emit_charity.py [--hyphens]

One element to one paragraph, heading or title-page line of the print; <hi> italic; <seg rend="smallcaps"> small
capitals, large and small letters as printed; <g ref="char:EOLhyphen"/> a word the print divides at a line end. A
compound the print has with its hyphen elsewhere keeps a plain hyphen when it falls at a line end (compound_set, and
hyphens.tsv for the ones seen only at a line end; --hyphens lists them). <pb n facs>: facs is the image of the copy,
c1852 = the Library of Congress copy, g1852 = the Google copy (pp. 302-303, which the first lacks). The print's slips
stand as printed: print-slips.tsv lists them for the reading text."""
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape
import settle

HERE = Path(__file__).resolve().parent
P = settle.pages('settled-text.txt')
ROMAN = 'I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI'.split()
W = r"[A-Za-z’]+"


def facs(p):
    if not p.isdigit():
        return f"c1852:{6 + 'i ii iii iv v vi vii viii ix'.split().index(p)}"
    n = int(p)
    return f'g1852:{n + 18}' if n in (302, 303) else f'c1852:{n + (13 if 304 <= n <= 325 else 15)}'


def strip(s):
    return re.sub(r'</?sc>|_', '', s)


def compound_set():
    hy, solid = set(), set()
    for ls in P.values():
        for l in ls:
            t = strip(re.sub(r'^(#\w|¶) ', '', l))
            t = re.sub(r"\S+-\|$", '', t)
            for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", t):
                (hy if '-' in w else solid).add(w.lower())
    return hy, solid


HY, SOLID = compound_set()
KEEP = {r[0].lower() for r in settle.rows('hyphens.tsv')} if (HERE / 'hyphens.tsv').exists() else set()
DIVIDED = {}


def real_hyphen(a, b):
    a, b = a.lower(), b.lower()
    c = a + '-' + b
    yes = c in KEEP or (c in HY and a + b not in SOLID)
    DIVIDED.setdefault(c, [yes, c in HY, a + b in SOLID, 0])[3] += 1
    return yes


def inline(lines):
    """[(text, page or None)] -> XML of one block"""
    s = ''
    for k, (t, p) in enumerate(lines):
        s += ('\n' if k else '') + (f'\x01{p}\x01' if p else '') + t
    PB = r'(?:\x01\w+\x01)?'
    s = re.sub(rf'_\n({PB})_', r'\n\1', s)
    s = re.sub(rf'</sc>\n({PB})<sc>', r'\n\1', s)
    s = s.replace('</sc> <sc>', ' ')

    def join(m):
        a, pb, tag, b = m.groups()
        h = '-' if real_hyphen(a.split('-')[-1] if a.split('-')[-1] else a, b) else '\x02'
        return a + h + tag + b + pb.replace('\x01', '\x03')
    s = re.sub(rf'([A-Za-z’-]+)-\|\n({PB})((?:</?sc>|_)?)({W})', join, s)
    assert '-|' not in s, s
    # a dash at a line's end or head is printed close: the line's end is no space beside it
    s = re.sub(rf'(—(?:</?sc>|_)*)\n', r'\1', s)
    s = re.sub(rf'\n(?={PB}(?:</?sc>|_)*—)', '', s)
    s = re.sub(r'\n', ' ', s)
    s = escape(s.replace('<sc>', '\x04').replace('</sc>', '\x05'))
    on = False
    out = ''
    for c in s:
        if c == '_':
            on = not on
            out += '<hi>' if on else '</hi>'
        else:
            out += c
    assert not on, s
    out = out.replace('\x04', '<seg rend="smallcaps">').replace('\x05', '</seg>').replace('\x02', '<g ref="char:EOLhyphen"/>')
    out = re.sub(r'\x01(\w+)\x01', lambda m: f'<pb n="{m[1]}" facs="{facs(m[1])}"/>', out)
    return re.sub(r'\x03(\w+)\x03', lambda m: f'<pb break="no" n="{m[1]}" facs="{facs(m[1])}"/>', out)


def blocks():
    """[(mark, [(text, page)])], mark '' for a paragraph"""
    out = []
    for p in settle.ORDER:
        pb = p
        for l in P[p]:
            m = re.match(r'(#\w|¶) (.*)$', l)
            mk, t = (m[1], m[2]) if m else ('', l)
            if mk == '' or (mk in ('#T', '#S') and out[-1][0] == mk):
                out[-1][1].append((t, pb))
            else:
                out.append((mk, [(t, pb)]))
            pb = None
    return out


def emit():
    front, body, cur = [], [], None
    tp = ['<div type="title_page">']
    closer = []
    B = blocks()
    toc = ['<div type="table_of_contents">']
    n = 0
    for mk, ls in B:
        if mk == '#C':
            t, p = ls[0]
            num, title, pg = t.split(' | ')
            x = inline([(num, p)]) + ' ' + inline([(title, None)])
            toc.append(f'<item>{x} {pg}</item>')
            continue
        x = inline(ls)
        if mk == '#P':
            if 'n="ii"' in x:
                tp += ['</div>', '<div type="imprint">']
            tp.append(f'<p>{x}</p>')
        elif mk == '#L' and 'INTRODUCTION' in x:
            cur = front
            cur += ['<div type="introduction">', f'<head>{x}</head>']
        elif mk == '#L' and 'CONTENTS' in x:
            toc.append(f'<head>{x}</head>')
            toc.append('<list>')
        elif mk == '#L':
            if n:
                body.append('</div>')
            n += 1
            assert strip(ls[0][0]) == f'LECTURE {ROMAN[n - 1]}.', ls
            cur = body
            cur += [f'<div type="lecture" n="{n}">', f'<head>{x}</head>']
        elif mk == '#T':
            cur.append(f'<head type="sub">{x}</head>')
        elif mk == '#S':
            # the reference's small capitals marked apart: the reading edition sets its own reference, plain
            x = x.replace('<seg rend="smallcaps">', '<seg rend="small-capitals">')
            cur.append(f'<epigraph><p>{x}</p></epigraph>')
        elif mk == '#G':
            closer.append(f'<signed>{x}</signed>')
        elif mk == '#D':
            closer.append(f'<dateline>{x}</dateline>')
        elif mk == '#E':
            cur.append(f'<trailer>{x}</trailer>')
        else:
            assert mk == '¶', (mk, ls[0])
            cur.append(f'<p>{x}</p>')
    front += ['<closer>' + '\n'.join(closer) + '</closer>', '</div>']
    toc += ['</list>', '</div>']
    body.append('</div>')
    return '\n'.join(['<?xml version="1.0" encoding="UTF-8"?>', '<TEI xmlns="http://www.tei-c.org/ns/1.0">',
                      (HERE / 'cf-header.xml').read_text(encoding='utf-8').rstrip(), '<text xml:lang="eng">', '<front>', *tp, '</div>',
                      *front, *toc, '</front>', '<body>', *body, '</body>', '</text>', '</TEI>']) + '\n'


if __name__ == '__main__':
    s = emit()
    if '--hyphens' in sys.argv:
        for c, v in sorted(DIVIDED.items()):
            print(c, *v, sep='\t')
    else:
        (HERE.parent / 'CF1852.tcp.xml').write_text(s, encoding='utf-8')
        print(len(s), 'bytes')
