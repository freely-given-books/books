"""The Boston 1738 Faithful Narrative as a TCP-style TEI source.   emit_fn.py OUT.xml
Reads read/filled/b-NN.filled.json (the reader-corrected pages with the gutter fills from London 1737 and,
for the Boston ministers' preface, an 1831 reprint)."""
import json, re, sys
from pathlib import Path
from xml.sax.saxutils import escape
sys.path.insert(0, str(Path(__file__).parent))
import emitlib
from emitlib import blocks, compound_set, xml_inline
emitlib.PBFACS = 'b1738'
FN = Path('/home/courtney/Projects/fgbooks/work/surprising-work/faithful-narrative/read/filled')
pages = {}
for n in range(1, 98):
    d = json.loads((FN / f'b-{n:02d}.filled.json').read_text()); d['pdf'] = n
    d['pb'] = re.sub(r'^\((.*)\)$', r'\1', d['pb'])
    pages[n] = d
# footnote marks the reader wrote as a lone "*" between italic runs (print's asterisk notes)
NOTES = {}
def patch(n, old, new, note):
    for L in pages[n]['lines']:
        t = L.get('tf', L['t'])
        if old in t:
            L['tf'] = t.replace(old, new); NOTES[len(NOTES) + 1] = note; return
    raise SystemExit(f'patch failed {n} {old}')
note_txt = {}
for n, d in pages.items():
    for L in d['lines']:
        if L.get('note'): note_txt.setdefault(n, []).append(L['note'])
def fnmark(k): return f'\x03FN{k}\x03'
patch(12, '* * *his*', '*' + fnmark(1) + ' *his*', note_txt[12][0])
patch(18, 'lamentable * *Springfield', 'lamentable' + fnmark(2) + ' *Springfield', note_txt[18][0])
patch(21, 'Sabbath* *,', 'Sabbath*' + fnmark(3) + ',', note_txt[21][0])
errors = []; notes_out = []
allp = [pages[n] for n in range(1, 98)]
hy, plain = compound_set(allp)
def div(typ, rng, extra=''):
    bl = blocks([pages[n] for n in rng], hy, plain, errors, notes_out)
    return f'<div type="{typ}"{extra}>\n' + '\n'.join(bl) + '\n</div>'
# title page: one <p> per printed line
tp = '\n'.join('<p>' + xml_inline(re.sub(r'\s+', ' ', L.get('tf', L['t'])), errors, 'title') + '</p>' for L in pages[1]['lines'] if L['t'].strip())
title_page = '<div type="title_page">\n<pb facs="b1738:1"/>\n' + tp + '\n</div>'
front = [title_page,
         div('preface', range(3, 11), ' n="watts_guyse"'),
         div('preface', range(11, 16), ' n="boston_ministers"'),
         div('attestation', range(16, 17))]
body = div('narrative', range(17, 96))
body = re.sub(r'(<g ref="char:EOLhyphen"/>)(<pb [^>]*/>)(<hi>)([A-Za-z]+)', r'\1\3\4\2', body)   # word split by a page break, second half in italics
# the print's title block over the letter (five lines) is the edition's title, set apart; the salutation opens the letter
_i = body.index('<head type="sub">'); _j = body.index('</head>', _i) + 7
_sal = re.sub(r'<head type="sub">(.*)</head>', r'<opener><salute>\1</salute></opener>', body[_i:_j])
_k = body.index('>\n') + 2
body = ('<div type="narrative_title">\n' + body[_k:_i].rstrip('\n').replace('<head>', '<p>').replace('</head>', '</p>') + '\n</div>\n<div type="narrative">\n' + _sal + body[_j:])
xml = '\n'.join(['<?xml version="1.0" encoding="UTF-8"?>', '<TEI xmlns="http://www.tei-c.org/ns/1.0">', HEADER := open(Path(__file__).parent / 'fn-header.xml').read(),
                 '<text xml:lang="eng">', '<front>', *front, '</front>', '<body>', body, '</body>', '</text>', '</TEI>'])
for k, t in NOTES.items():
    nt = xml_inline(re.sub(r'^\*\s+', '', t), errors, 'note')
    nt = re.sub(r'^\*\s*', '', nt)
    xml = xml.replace(fnmark(k), f'<note n="*" place="bottom">{nt}</note>')
# sentence capitals after a gutter-filled stop: the build's lowercasing does not see a stop inside <supplied>,
# so these words get an explicit editor reg that keeps the capital (found 2026-12-05: "God. There were" etc.)
import re as _re
def _keepcap(m):
    w = m.group(3)
    return m.group(1) + '<choice><orig>' + w + '</orig><reg resp="#editor" type="sentence-capital">' + _re.sub(r'<[^>]*>', '', w) + '</reg></choice>'
xml = _re.sub(r'(<supplied[^>]*>[^<]*[.!?]</supplied>)( <pb [^>]*/>| )([A-Z][a-z]+)(?=[ ,;:<])',
              lambda m: m.group(1) + m.group(2) + '<choice><orig>' + _re.sub(r'<[^>]*>', '', m.group(3)) + '</orig><reg resp="#editor" type="sentence-capital">' + _re.sub(r'<[^>]*>', '', m.group(3)) + '</reg></choice>', xml)
# editor 2026-12-05: Boston printing error 'at at peace' (as printed kept, reading text one 'at'); 'Call to' confirmed by editor + three reprints
xml = xml.replace('not at at peace', 'not <choice><orig>at at</orig><reg resp="#editor" type="printing-error">at</reg></choice> peace')
xml = xml.replace('resp="#reprint1831" cert="low">to', 'resp="#reprint1831" cert="high">to')
Path(sys.argv[1]).write_text(xml)
print('written', len(xml), 'errors', errors[:10])
