"""Edwards's letter to Prince (Christian History Nos. 46-48) as a TCP-style TEI source.   emit_letter.py OUT.xml"""
import json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import emitlib
from emitlib import blocks, compound_set
emitlib.PBFACS = 'ch1744'
W = Path('/home/courtney/Projects/fgbooks/work/surprising-work')
R = W / 'christian-history/read'
spec = [('ch46', 7), ('ch46', 8)] + [('ch47', i) for i in range(1, 9)] + [('ch48', i) for i in range(1, 6)]
pages = []
for c, n in spec:
    d = json.loads(subprocess.check_output([sys.executable, str(W / 'scripts/applyfix.py'), str(R / f'sheets/{c}-{n:02d}.sheet.txt'), str(R / f'fix/{c}-{n:02d}.fix.txt')]))
    d['pdf'] = int(c[2:]) * 100 + n
    pages.append(d)
errors = []; notes = []
hy, plain = compound_set(pages)
bl = blocks(pages, hy, plain, errors, notes)
xml = '\n'.join(['<?xml version="1.0" encoding="UTF-8"?>', '<TEI xmlns="http://www.tei-c.org/ns/1.0">', (Path(__file__).parent / 'letter-header.xml').read_text(),
                 '<text xml:lang="eng">', '<body>', '<div type="letter">', *bl, '</div>', '</body>', '</text>', '</TEI>'])
# Words the reader ran together where the print's gap was narrow (a capital or a comma follows with
# no space, e.g. "highProfession", "inGrace,and"), and a few slips of the reader's draft (long s read as f).
def _fix(t):
    t = re.sub(r'([a-z])([A-Z][a-z])', r'\1 \2', t)
    t = re.sub(r'([a-z])(GOD|CHRIST)\b', r'\1 \2', t)
    t = re.sub(r'(?<![&\w])([a-z]{2,}),([A-Za-z])', r'\1, \2', t)
    t = re.sub(r'(?<=[a-z]),([a-z])', r', \1', t)
    t = re.sub(r'(\d),([A-Za-z])', r'\1, \2', t)
    t = re.sub(r'&amp;(?=[A-Za-z])', '&amp; ', t)
    t = re.sub(r'ourselves in-Sloth|our selves in-Sloth', lambda m: m.group(0).replace('-', ' '), t)
    return t
xml = re.sub(r'<head type="sub">(.*?)</head>', r'<p rend="center">\1</p>', xml)   # the covenant's printed title, mid-letter
xml = re.sub(r'(<[^>]*>)|([^<]+)', lambda m: m.group(1) or _fix(m.group(2)), xml)
for a, b in [('and<hi>Self', 'and <hi>Self'), ('and<hi>Perse', 'and <hi>Perse'), ("LORD's<hi>Supper", "LORD's <hi>Supper"), ('Af- fections', 'Af<g ref="char:EOLhyphen"/>fections'), ('’tll', '’till'), ('ceafe', 'cease'), ('Comparifon', 'Comparison'),
             ('Serioufnefs', 'Seriousness'), (' ef  their', ' of their'), ('Lord’ssupper', 'Lord’s Supper'), ('Lord'+"'"+'ssupper', 'Lord’s Supper')]:
    xml = xml.replace(a, b)
# the dateline the print breaks over two lines is joined in emitlib (one <dateline>); a comma set tight to an italic close
xml = re.sub(r'(</hi>),([a-z])', r'\1, \2', xml)
# ---- editor readings after the Modern drafting (2026-12-05), each checked on the Christian History page image; notes in
# source/transcription/editor-notes.md. As-printed layer keeps the print, the reading text gets the correction.
# Word before/after in one choice: a bare word inside a choice gets the build's own spelling choice wrapped around it ("Andand").
def _ed(orig, reg, kind): return f'<choice><orig>{orig}</orig><reg resp="#editor" type="{kind}">{reg}</reg></choice>'
def _sub(old, new):
    global xml
    assert xml.count(old) == 1, old
    xml = xml.replace(old, new)
_sub('Interposition in many In<g ref="char:EOLhyphen"/>stances soon become very', 'Interposition in many In<g ref="char:EOLhyphen"/>stances ' + _ed('soon become', 'soon became', 'grammar') + ' very')
_sub('Possessions, Priviledges. Rights or Properties', 'Possessions, ' + _ed('Priviledges. Rights', 'privileges, rights', 'printing-error') + ' or Properties')
_sub('abuse an Hope. or Opi<g', 'abuse an ' + _ed('Hope. or', 'hope, or', 'printing-error') + ' Opi<g')
_sub('in the former Part of it. in the-Years 1740', 'in the former Part ' + _ed('of it. in the-Years', 'of it, in the years', 'printing-error') + ' 1740')
_sub('afraid least there', 'afraid ' + _ed('least there', 'lest there', 'spelling'))
_sub('and loose our Resolutions', 'and ' + _ed('loose our Resolutions', 'lose our resolutions', 'spelling'))
_sub('motion then here,', 'motion ' + _ed('then here', 'than here', 'spelling') + ',')
Path(sys.argv[1]).write_text(xml.replace('<hi>Party<g ref="char:EOLhyphen"/>Spirit</hi>','<hi>Party-Spirit</hi>'))
print('written', len(xml), 'errors', errors[:8], 'notes', len(notes))
