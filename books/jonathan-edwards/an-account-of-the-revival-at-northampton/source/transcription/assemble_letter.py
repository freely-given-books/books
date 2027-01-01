import json, re, subprocess, sys
from pathlib import Path
from difflib import SequenceMatcher
W = Path('/home/courtney/Projects/fgbooks/work/surprising-work')
R = W / 'christian-history/read'
pages = [('ch46', 7), ('ch46', 8)] + [('ch47', i) for i in range(1, 9)] + [('ch48', i) for i in range(1, 6)]
toks = []; out = []
for c, n in pages:
    f = R / f'fix/{c}-{n:02d}.fix.txt'
    d = json.loads(subprocess.check_output([sys.executable, str(W / 'scripts/applyfix.py'), str(R / f'sheets/{c}-{n:02d}.sheet.txt'), str(f)]))
    out.append(f"[[pb {d['pb']} | {c} p{n}]]")
    for L in d['lines']:
        if L['other']: continue
        out.append(('¶ ' if L['p'] else '') + L['t'])
        for w in L['t'].replace('*', '').split(): toks.append((w, c, n, L['n']))
(R / 'letter.assembled.txt').write_text('\n'.join(out) + '\n')
print(len(toks), 'words')
