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
# sentence capitals after a gutter-filled stop: the build's sentence-start test does not see a stop inside
# <supplied> and lowercases the next word ("God. There were" -> "God. there were"; found 2026-12-05).
# So the stop itself is written outside the <supplied> (the fill stays recorded in gutter-fills.tsv).
import re as _re
def _unwrap(m):
    return ('<supplied' + m.group(1) + '>' + m.group(2) + '</supplied>' if m.group(2) else '') + m.group(3)
xml = _re.sub(r'<supplied([^>]*)>([^<]*?)([.!?])</supplied>(?=(?: <pb [^>]*/>)? ?(?:<supplied[^>]*>)?[A-Z])', _unwrap, xml)
# editor 2026-12-05: Boston printing error 'at at peace' (as printed kept, reading text one 'at'); 'Call to' confirmed by editor + three reprints
xml = xml.replace('not at at peace', 'not <choice><orig>at at</orig><reg resp="#editor" type="printing-error">at</reg></choice> peace')
# editor 2026-12-06: six places where the print drops its full stop (scan pp. 25, 29, 36, 52 x2, 64): the stop is supplied
# in the reading text only (one orig/reg resp=editor spanning the word before the stop and the word after it, so the
# build keeps the sentence capital; as-printed layer keeps the print). p. 52 second place: the print has a comma.
def _fix(old, new, ctx=''):
    global xml
    assert xml.count(old + ctx) == 1, old
    xml = xml.replace(old + ctx, f'<choice><orig>{old}</orig><reg resp="#editor" type="supplied-stop">{new}</reg></choice>' + ctx)
_fix('their Husbands', 'their Husbands.', ' <hi>The goings of God')
xml = xml.replace('<hi>The goings of God', '<hi><choice><orig>The goings</orig><reg resp="#editor" type="sentence-capital">The goings</reg></choice> of God', 1)   # italic run: the build never capitalizes it
_fix('Souls there And', 'Souls there. And')
_fix('Extravagancies When', 'Extravagancies. When')
_fix('knew nothing It', 'knew nothing. It')
_fix('Admiration, In', 'Admiration. In')
_fix('altered in this respect', 'altered in this respect.', '</p>\n<p>There is a vast')
xml = xml.replace('resp="#reprint1831" cert="low">to', 'resp="#reprint1831" cert="high">to')

# ---- editor readings after the Modern drafting found faults in the Classic (2026-12-05; see source/transcription/editor-notes.md) ----
# each check against the Boston 1738 page image. As-printed layer keeps the print; the reading text carries the editor's correction.
def _sub(old, new):
    global xml
    assert xml.count(old) == 1, old
    xml = xml.replace(old, new)
def _ed(old, orig, reg, kind, resp='editor'):
    return f'<choice><orig>{orig}</orig><reg resp="#{resp}" type="{kind}">{reg}</reg></choice>'
# italic run closed too early at a line end inside one hyphenated word (the print has the whole word in italics)
_sub('</hi> Cir<g ref="char:EOLhyphen"/><hi>cumstances', ' Cir<g ref="char:EOLhyphen"/>cumstances')
_sub('</hi> Wednes<g ref="char:EOLhyphen"/><hi><supplied reason="gutter" resp="#london1737">d</supplied>ay', ' Wednes<g ref="char:EOLhyphen"/><supplied reason="gutter" resp="#london1737">d</supplied>ay')
# printer's slips and 1738 forms: print kept, reading text corrected
# word before and after in one choice: a bare word inside a choice gets the build's own spelling/capital choice wrapped around it and doubles ("Andand")
_sub('The Revd. and worthy', 'The ' + _ed('', 'Revd. and worthy', 'Revd. and worthy', 'sentence-capital'))
_sub('on one so every young', 'on one ' + _ed('', 'so every', 'so very', 'printing-error') + ' young')
_sub('through the Town. Take the <hi>Town</hi> is general', 'through the Town. Take the <hi>Town</hi> ' + _ed('', 'is', 'in', 'printing-error') + ' general')
_sub('they begin as first to be', 'they begin ' + _ed('', 'as', 'at', 'printing-error') + ' first to be')
_sub('<hi>Feb.</hi> 11: 1728 9. So', '<hi>Feb.</hi> ' + _ed('', '11: 1728 9', '11, 1728/9', 'date-style') + '. So')
_sub('Rev. Messi <hi>Lord</hi> and <hi>Owen.</hi> who', 'Rev. ' + _ed('', 'Messi', 'Messrs.', 'abbreviation') + ' <hi>Lord</hi> and <hi>' + _ed('', 'Owen.', 'Owen,', 'printing-error') + '</hi> who')
_sub('some relief their. As', 'some relief ' + _ed('', 'their', 'there', 'printing-error') + '. As')
_sub('to consider with a miserable Condition', 'to consider ' + _ed('', 'with', 'what', 'printing-error') + ' a miserable Condition')
_sub('tinctly here only', 'tinctly ' + _ed('', 'here', 'hear', 'spelling') + ' only')
_sub('and wreathing her Body', 'and ' + _ed('', 'wreathing', 'writhing', 'spelling') + ' her Body')
_sub('<hi>Rev.</hi> iii.20. <hi>Behold', _ed('', '<hi>Rev.</hi> iii.20.', 'Rev 3:20.', 'reference') + ' <hi>Behold')
_sub('Children where in a Room', 'Children ' + _ed('', 'where', 'were', 'printing-error') + ' in a Room')
_sub('more to others Affairs', 'more to ' + _ed('', 'others', "others'", 'apostrophe') + ' Affairs')
_sub('is a. Conviction of the Justice', 'is ' + _ed('', 'a.', 'a', 'stray-stop') + ' Conviction of the Justice')
_sub('Atonement for. the least Sin', 'Atonement ' + _ed('', 'for.', 'for', 'stray-stop') + ' the least Sin')
_sub("Adam</hi>'s, Sin", "Adam</hi>'s" + _ed('', ',', '', 'stray-comma') + ' Sin')
_sub('</hi> &amp;c. were Expressions', '</hi> ' + _ed('', '&amp;c. were', '&amp;c. were', 'sentence-capital') + ' Expressions')
_sub('their Thoughts so such and such', 'their Thoughts ' + _ed('', 'so', 'to', 'printing-error') + ' such and such')
_sub('to have stood self condemned', 'to have stood ' + _ed('', 'self condemned', 'self-condemned', 'hyphen'))
_sub('Peoples Lives and Limbs', _ed('', 'Peoples Lives', "People's lives", 'apostrophe') + ' and Limbs')
_sub('diverted Peoples Minds', 'diverted ' + _ed('', 'Peoples Minds', "People's minds", 'apostrophe'))
_sub('Words, Psalm</hi> <supplied reason="gutter" resp="#reprint1831">78.</supplied> 34.—36 When', 'Words, Psalm</hi> ' + _ed('', '<supplied reason="gutter" resp="#reprint1831">78.</supplied> 34.—36 When', '78:34–36 When', 'reference'))
_sub("divine Grace, 'and the Love", 'divine Grace, ' + _ed('', "'", '', 'stray-mark') + 'and the Love')
_sub('(<hi>i e.</hi> in realizing', '(<hi>' + _ed('', 'i e.', 'i.e.', 'abbreviation') + '</hi> in realizing')
_sub('<hi>PRAY BLESS</hi>- <hi>ED LORD', '<hi>PRAY ' + _ed('', 'BLESS- ED', 'BLESSED', 'hyphen') + ' LORD')
_sub('freely of her then of living Instances', 'freely of her ' + _ed('', 'then', 'than', 'spelling') + ' of living Instances')
Path(sys.argv[1]).write_text(xml)
print('written', len(xml), 'errors', errors[:10])
