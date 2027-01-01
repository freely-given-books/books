# printed page number and running head of every frame, from PaddleOCR + Kraken heads -> out/pagemap.json
import json,re
from pathlib import Path
W=Path(__file__).resolve().parent.parent; S=W/'scan-1852-carter'
out={}
for f in range(1,563):
    p=json.load(open(S/f'paddle/pages/{f:06d}.json'))
    L=sorted((x for x in p if x['text'].strip()),key=lambda x:x['box'][1]) if isinstance(p,list) else []
    top=[x for x in L if x['box'][1]<300]
    k=[l for l in (S/f'kraken/pages/{f:06d}.txt').read_text().splitlines() if l.strip()][:3]
    num=[x['text'] for x in top if re.fullmatch(r'[\divxlc]{1,4}\.?',x['text'].strip())]
    knum=[t for t in k if re.fullmatch(r'\d{1,3}\.?',t.strip())]
    out[f]=dict(num=num,knum=knum,head=' | '.join(x['text'] for x in top)[:90],lines=len(L),first=L[0]['box'] if L else None)
json.dump(out,open(W/'out/pagemap.json','w'),indent=0)
prev=None
for f,o in out.items():
    n=(o['num'] or o['knum'] or [None])[0]
    print(f,n,o['lines'],o['head'])
