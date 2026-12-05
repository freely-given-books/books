"""Apply a reader's fix file to a sheet.   applyfix.py SHEET FIX  ->  JSON on stdout
{"lines": [{"n": k, "t": text, "p": bool, "h": level|None, "sig": bool, "other": bool, "note": str|None}],
 "pb": str, "run": str, "catch": str, "sig_mark": str, "issues": [...]}
Line numbers in the fix file refer to the SHEET's numbering (before any insert/delete);
inserted lines are placed after their anchor (+NN)."""
import json, re, sys
from pathlib import Path

sheet = [re.match(r'(\d+) \| ?(.*)$', l) for l in Path(sys.argv[1]).read_text().splitlines() if l and not l.startswith('#')]
base = {int(m.group(1)): m.group(2) for m in sheet if m}
fix = Path(sys.argv[2]).read_text().splitlines() if len(sys.argv) > 2 and Path(sys.argv[2]).exists() else []
repl, dele, ins, paras, heads, sigl, notes, other = {}, set(), {}, set(), {}, set(), {}, []
meta = {'pb': '', 'run': '', 'catch': '', 'sig_mark': ''}; issues = []
for l in fix:
    l = l.rstrip()
    if not l.strip(): continue
    m = re.match(r'^\+(\d+) \| ?(.*)$', l)
    if m: ins.setdefault(int(m.group(1)), []).append(m.group(2)); continue
    m = re.match(r'^-(\d+)\s*$', l)
    if m: dele.add(int(m.group(1))); continue
    m = re.match(r'^(\d+) \| ?(.*)$', l)
    if m: repl[int(m.group(1))] = m.group(2); continue
    m = re.match(r'^@(\w+)\s*(.*)$', l)
    if not m: issues.append('unparsed: ' + l); continue
    k, v = m.groups()
    if k == 'pb': meta['pb'] = v.strip()
    elif k == 'run': meta['run'] = v
    elif k == 'catch': meta['catch'] = v
    elif k == 'sig': meta['sig_mark'] = v
    elif k == 'p': paras.update(int(x) for x in re.findall(r'\d+', v))
    elif k == 'h':
        a = re.match(r'(\d+)\s*\|\s*(\d)', v)
        if a: heads[int(a.group(1))] = int(a.group(2))
    elif k == 'sigline': sigl.update(int(x) for x in re.findall(r'\d+', v))
    elif k == 'note':
        a = re.match(r'(\d+)\s*\|\s*(.*)', v)
        if a: notes[int(a.group(1))] = a.group(2)
    elif k == 'other':
        a = re.match(r'(\d+)\s*-\s*(\d+)', v)
        if a: other.append((int(a.group(1)), int(a.group(2))))
    elif k == 'issue': issues.append(v)
    else: issues.append('unknown @' + k + ' ' + v)
out = []
def emit(n, text, extra=None):
    out.append({'n': n, 't': text, 'p': n in paras, 'h': heads.get(n), 'sig': n in sigl,
                'other': any(a <= n <= b for a, b in other), 'note': notes.get(n), 'new': extra})
for t in ins.get(0, []): emit(0, t, 'ins')
for n in sorted(base):
    if n not in dele: emit(n, repl.get(n, base[n]))
    for t in ins.get(n, []): emit(n, t, 'ins')
print(json.dumps({'lines': out, **meta, 'issues': issues}, ensure_ascii=False))
