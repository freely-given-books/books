"""Reader-corrected pages -> TCP-style TEI blocks (shared by the Faithful Narrative and the Prince letter).
page = {"pb": label, "lines": [{"tf"|"t": text, "p", "h", "sig", "other", "note"}], "pdf": N}"""
import re
from xml.sax.saxutils import escape

SUP = {'s': ('#london1737', None), 'r': ('#reprint1831', None), 'u': ('#reprint1831', 'low')}


def line_text(L):
    t = L.get('tf', L['t'])
    # a fill the reader wrote after the closing star of a word's italics belongs inside them
    return re.sub(r'([A-Za-z])\*(\[\[[sru]:[^\]]*\]\])\s*$', r'\1\2*', t)


def compound_set(pages):
    """hyphenated words seen mid-line and plain words seen anywhere, to decide line-end hyphens."""
    hy, plain = set(), set()
    for pg in pages:
        for L in pg['lines']:
            t = re.sub(r'\[\[[sru]:([^\]]*)\]\]', r'\1', line_text(L)).replace('*', '')
            ws = t.split()
            for i, w in enumerate(ws):
                w = re.sub(r"^[^A-Za-z]+|[^A-Za-z']+$", '', w)
                if '-' in w and not (i == len(ws) - 1 and w.endswith('-')) and w.replace('-', '').isalpha():
                    hy.add(w.lower())
                elif w.isalpha(): plain.add(w.lower())
    return hy, plain


def join_lines(lines, hy, plain):
    """lines: [(text, pbmarker or None)] -> one string with EOL hyphen marks (\x02) and page markers."""
    out = ''
    for k, (t, pbm) in enumerate(lines):
        pbm = pbm or ''
        if k == 0: out += pbm + t; continue
        m = re.search(r"([A-Za-z']+(?:\[\[[sru]:[^\]]*\]\])?)-(\*?)$", out)
        nxt = re.match(r"^(\*?)((?:\[\[[sru]:[^\]]*\]\])?)([A-Za-z']*)", t)
        if nxt and not (nxt.group(2) or nxt.group(3)): nxt = None
        if m and nxt and not out.endswith('--'):
            a_ = m.group(1)
            b_ = re.sub(r'\[\[[sru]:([^\]]*)\]\]', r'\1', nxt.group(2) + nxt.group(3))
            a_p = re.sub(r'\[\[[sru]:([^\]]*)\]\]', r'\1', a_)
            comp = (a_p + '-' + b_).lower()
            if comp in hy and (a_p + b_).lower() not in plain:
                out += pbm + t                      # a real hyphen (New-England) stays
            else:
                out = out[:len(out) - len(m.group(0))] + a_ + m.group(2) + '\x02' + pbm + t
            continue
        out += (' ' if not pbm else ' ') + pbm + t
    return out


def xml_inline(s, errors, where=''):
    s = s.replace('* *', ' ')
    # the print's thin spaces before , ; : ! ? and inside quotation marks are typography, not text
    s = re.sub(r'(\*?) +([,;:!?])(?=[\s*\x01\x02\x03\]]|$)', r'\1\2', s)
    s = re.sub(r'(^|\s|\*|\x01)" +(?=[A-Za-z*\[(])', r'\1"', s)   # \x01: a quote that opens a page (after the page marker)
    s = re.sub(r'(?<=[a-zA-Z.,;:!?*)\]]) +"(?=\s|$|[,.;:!?)*])', '"', s)
    s = re.sub(r'-{4,}', '—', s)
    s = re.sub(r'(\[\[[sru]:[^\]]*\]\])\*(?=[A-Za-z])', r'*\1', s)
    s = re.sub(r'\[\[sic\]\]', '', s)
    s = re.sub(r'\[\[\?([^\]]*)\]\]', r'\1', s)
    if '{{lost}}' in s: errors.append(where + ': lost mark left: ' + s[:80])
    out = []; it = False; q = False
    i = 0
    while i < len(s):
        c = s[i]
        m = re.match(r'\[\[([sru]):([^\]]*)\]\]', s[i:])
        if m:
            resp, cert = SUP[m.group(1)]
            out.append(f'<supplied reason="gutter" resp="{resp}"' + (f' cert="{cert}"' if cert else '') + f'>{escape(m.group(2))}</supplied>')
            i += m.end(); continue
        m = re.match(r'\x01PB:([^:\x01]*):(\d+)\x01', s[i:])
        if m:
            n = m.group(1)
            out.append('<pb' + (f' n="{escape(n)}"' if n else '') + f' facs="{PBFACS}:{m.group(2)}"/>')
            i += m.end(); continue
        if c == '\x02':
            out.append('<g ref="char:EOLhyphen"/>'); i += 1
            m = re.match(r'\x01PB:([^:\x01]*):(\d+)\x01', s[i:])
            if m:       # a word split by a page break: TCP's break="no"
                n = m.group(1)
                # colophon spaces a page break between two words, so the break goes after the word's second half
                j = i + m.end()
                m2 = re.match(r'(?:\[\[[sru]:[^\]]*\]\])?[A-Za-z\u2019\']*', s[j:])
                tail = m2.group(0)
                out.append(xml_inline(tail, errors, where))
                out.append('<pb break="no"' + (f' n="{escape(n)}"' if n else '') + f' facs="{PBFACS}:{m.group(2)}"/>')
                i = j + m2.end()
            continue
        m = re.match(r'\x03FN(\d+)\x03', s[i:])
        if m: out.append(f'\x03FN{m.group(1)}\x03'); i += m.end(); continue
        if c == '*':
            out.append('</hi>' if it else '<hi>'); it = not it; i += 1; continue
        out.append(escape(c)); i += 1
    if it: errors.append(where + ': unclosed italic: ' + s[:90].replace(chr(1), '|'))
    x = ''.join(out)
    x = x.replace('<hi></hi>', '')
    return x


PBFACS = 'b1738'


FN_MARK = '\x03FN{n}\x03'


def sig_kind(text):
    t = re.sub(r'[*]', '', text)
    if re.search(r'\d', t) or re.match(r'^(Northampton|Boston|London|Westfield|Hatfield)\b', t, re.I): return 'dateline'
    if re.match(r'^(Honoured Sir|With humble|Your (Obedient|humble)|SIR|Sir)', t): return 'salute'
    return 'signed'


def blocks(pages, hy, plain, errors, notes_out):
    """pages -> list of XML strings (one per block) for one division."""
    out = []
    para = []; cur_head = None; closer = []

    def pbm(pg): return f"\x01PB:{pg['pb'] if pg['pb'] not in ('blank',) else ''}:{pg['pdf']}\x01"

    def flush_para():
        nonlocal para
        if not para: return
        s = join_lines(para, hy, plain)
        s = s.replace('*\x02*', '\x02')
        x = xml_inline(s, errors, 'p')
        out.append('<p>' + x + '</p>'); para = []

    def flush_head():
        nonlocal cur_head
        if not cur_head: return
        lvl, ls = cur_head
        s = join_lines(ls, hy, plain).replace('*\x02*', '\x02')
        out.append('<head' + (' type="sub"' if lvl >= 3 else '') + '>' + xml_inline(s, errors, 'head') + '</head>'); cur_head = None

    def flush_closer():
        nonlocal closer
        if not closer: return
        els = []
        for t, pb_ in closer:
            k = sig_kind(re.sub(r'\x01[^\x01]*\x01', '', t))
            if k == 'salute':      # the valediction is a paragraph: colophon's closers hold only the place, date and name
                out.append('<p>' + xml_inline(pb_ + t, errors, 'closer') + '</p>'); continue
            els.append(f'<{k}>' + xml_inline(pb_ + t, errors, 'closer') + f'</{k}>')
        # a dateline the print breaks over two lines ("NORTHAMPTON, Decemb." / "12. 1743.") is one closer line
        mer = []
        for e in els:
            if mer and e.startswith('<dateline>') and mer[-1].startswith('<dateline>'):
                mer[-1] = mer[-1][:-len('</dateline>')] + ' ' + e[len('<dateline>'):]
            else: mer.append(e)
        els = mer
        sg = [e for e in els if e.startswith('<signed>')]
        if len(sg) > 1:        # several signatories: one <signed> holding a list, as colophon sets them a line each
            first = els.index(sg[0])
            els = [e for e in els if not e.startswith('<signed>')]
            els.insert(first, '<signed><list>' + ''.join('<item>' + e[len('<signed>'):-len('</signed>')] + '</item>' for e in sg) + '</list></signed>')
        if els: out.append('<closer>' + ''.join(els) + '</closer>')
        closer = []

    for pg in pages:
        first = True
        for L in pg['lines']:
            if L['other']: continue
            t = re.sub(r'\[\[[sru]:-\]\](\*?)$', r'-\1', line_text(L))
            if not t.strip(): continue
            mark = pbm(pg) if first else ''
            first = False
            fn = ''
            if L.get('note'):
                notes_out.append(L['note'])
            if L['h']:
                flush_para(); flush_closer()
                if cur_head and cur_head[0] != L['h']: flush_head()
                if not cur_head: cur_head = (L['h'], [])
                cur_head[1].append((t, mark)); continue
            if L['sig']:
                flush_para(); flush_head()
                closer.append((t, mark)); continue
            flush_head(); 
            if closer and L['p']: flush_closer()
            elif closer: flush_closer()
            if L['p'] or not para:
                flush_para()
            para.append((t, mark))
    flush_para(); flush_head(); flush_closer()
    # a closer in the middle of a division (a dated letter with a postscript after it): TEI allows paragraphs
    # after a closer only inside <postscript>; a place-and-date alone becomes a centered paragraph
    res = []; i = 0
    while i < len(out):
        b = out[i]
        if b.startswith('<closer>') and i + 1 < len(out):
            if '<signed>' not in b:
                res.append('<p rend="center">' + re.sub(r'</?(closer|dateline)>', '', b) + '</p>')
            else:
                res.append(b); res.append('<postscript>'); res.extend(out[i + 1:]); res.append('</postscript>'); break
        else:
            res.append(b)
        i += 1
    return res
