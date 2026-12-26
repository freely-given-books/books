#!/usr/bin/env python3
"""align_check.py <folder> <chapter> [part file]: every phrase of align/<chapter>*.txt must stand in its paragraph, in both languages; shows the words left over."""
import re,json,sys,glob
D=sys.argv[1].rstrip('/')+'/'; ch=sys.argv[2]; fs=[D+'align/'+sys.argv[3]] if len(sys.argv)>3 else sorted(glob.glob(D+f'align/{ch}*.txt'))
S={s['id']:s['pairs'] for s in json.load(open(D+f'pairs/{ch}.json'))}
la=lambda t:re.sub(r'\s+',' ',re.sub(r'\{(?:he|grc):([^}]*)\}',r'\1',re.sub(r'\{[CV][^}]*\} ?|\{[a-z]\} ?|</?i>|</?sc>','',t)))
en=lambda t:re.sub(r'\s+',' ',re.sub(r'\{[^}]*\}','',t).replace('*',''))
bad=0; done=set()
for f in fs:
    k=None; A={}
    for n,l in enumerate(open(f),1):
        l=l.rstrip('\n')
        if l.startswith('@ '): _,a,b=l.split(); k=(a,int(b)); A[k]=[]
        elif l.strip() and not l.startswith('#'):
            if l.count(' = ')!=1: print('BAD LINE',f[-9:],n,l); bad+=1; continue
            a,b=l.split(' = '); A[k].append((a.split(' … '),b.split(' … '),n))
    for (sid,i),P in A.items():
        done.add((sid,i)); q=S[sid][i]
        for name,text,c in (('Latin',la(q['la']),0),('English',en(q['en']),1)):
            own=[False]*len(text)
            for p in P:
                at=0
                for w in p[c]:
                    r=re.compile(r'(?<!\w)'+re.escape(w).replace(r'\ ',r'\s+')+r'(?!\w)')
                    m=next((m for m in r.finditer(text,at) if not any(own[m.start():m.end()])),None)
                    if not m: print(f'NOT FOUND {name} {sid} {i} (line {p[2]}): {w!r}'); bad+=1; break
                    at=m.end()
                    for x in range(*m.span()): own[x]=True
            left=re.sub(r'\|+','|',''.join('|' if o else ch_ for o,ch_ in zip(own,text))); left=[w.strip(' ,.;:?!“”‘’') for w in left.split('|')]; left=[w for w in left if re.search(r'\w',w)]
            if left: print(f'  left over {sid} {i} {name}:',left)
miss=[(s,i) for s in S for i in range(len(S[s])) if (s,i) not in done]
print('problems:',bad,'| paragraphs without matches:',len(miss),miss[:12])
