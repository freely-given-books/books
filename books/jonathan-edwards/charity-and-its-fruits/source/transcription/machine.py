# The machine text: three readings of the Library of Congress scan voted by rule, nothing read by a person or by Claude.
#   out/machine/<page>.txt and .json, out/machine/open.tsv. Front pages iii-vi are 9003-9006 here (files piii ...).
#   Needs witnesses.py, foundation.py, decide.py, slant.py run first (rebuild.sh). Marks in the .txt:
#   ¶ paragraph begins (indent); _word_ italic (slant measure); {a|b|c} unsettled: PaddleOCR | Kraken | PaddleOCR-VL;
#   {~word~} the three agree but archive.org's readings of both Carter copies share another reading; word-| the print's line-end hyphen
import numpy as np, subprocess
from collections import Counter
from difflib import SequenceMatcher
import common, witnesses, foundation as F, decide as D
from common import *
from apply_rules import best
OUTD=W/'out/machine'; OUTD.mkdir(exist_ok=True)
SL=json.load(open(W/'out/slant.json'))
def name(p): return {9003:'iii',9004:'iv',9005:'v',9006:'vi'}.get(p,f'{p:03d}')
def qdir(toks,f):
    """direction of each double quote from PaddleOCR-VL's curly marks, by alignment"""
    a=[];own=[]
    for i,(t,l) in enumerate(toks):
        for c in t.replace('\xad',''): a.append(c.lower()); own.append(i)
    v=[c for c in witnesses.vl(f) for c in c]; v=[c for c in v if not c.isspace()]
    b=[('"' if c in '“”"' else "'" if c in "‘’'" else c.lower()) for c in v]; res={}
    for x,y,n in SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for k in range(n):
            if v[y+k] in '“”‘’': res[own[x+k]]=v[y+k]
    return res
def main():
    diffs=json.load(open(W/'out/diffs.json')); ruled=json.load(open(W/'out/ruled.json')); op=json.load(open(W/'out/open.json'))
    from markup_rules import mark
    rows=[]; odd=[]; n=Counter(); ends={}
    for p,f in F.PAGES:
        d=json.load(open(W/f'out/found/{p:03d}.json')); B=[[t,l] for t,l in d['toks']]; tag=[None]*len(B); ed=[]
        for s in ruled:
            if s['p']==p and s['rule']=='A': ed.append((s['a'],s['b'],best(s).split(),None)); n['settled by the two-of-three rule']+=1
            elif s['p']==p: n['kept: only an outside reading differs']+=1
        for s in op:
            if s['p']!=p: continue
            r=s['r']; sq=lambda x:x.replace(' ','')
            if s['kind']=='diff' and r['V'].count('—')==1 and r['A'].count('—')==1 and '—' in r['G'] and all(sq(r[k]).replace('-','—') in (sq(r['V']),sq(r['V']).replace('—','')) for k in 'PK'):
                ed.append((s['a'],s['b'],r['V'].split(),None)); n['settled by the dash rule']+=1; continue
            if s['kind']=='diff' and sq(r['P']).upper()==sq(r['K']).upper()==sq(r['V']).upper() and len(re.sub('[^A-Za-z]','',r['P']))>1 and (r['P'].isupper() or r['K'].isupper()):
                ed.append((s['a'],s['b'],r['P' if r['P'].isupper() else 'K'].split(),None)); n['settled by the small-capitals rule']+=1; continue
            k='extra' if s['kind']=='extra' else 'open'; n['unsettled: '+('three agree, outside readings differ' if k=='extra' else 'three differ')]+=1
            rows.append((name(p),f,s['line']+1,k,*(r[x] for x in 'PKVAGN')))
            ed.append((s['a'],s['b'],r['P'].split() or ['∅'],('~',) if k=='extra' else (r['P'],r['K'],r['V'])))
        for a,b,new,t in sorted(ed,key=lambda e:e[:2],reverse=True):
            ln=B[min(a,len(B)-1)][1]
            B[a:b]=[[x,B[a+i][1] if len(new)==b-a else ln] for i,x in enumerate(new)]
            tag[a:b]=[(t,i==0,i==len(new)-1) if t else None for i in range(len(new))]
        it,starts,lean=mark(p,B,d['boxes'],SL[str(p)]); q=qdir(B,f)
        odd+=[(name(p),f,i+1,v,i in starts,' '.join(t for t,l in B if l==i)[:50]) for i,v in enumerate(lean) if p not in F.OPEN and p<9000 and (12<v<42 or v>62 or v<-25)]
        out=[]; line=None; L=[]; prev=''; carry=''
        for i,(t,l) in enumerate(B):
            if l!=line:
                if line is not None: out.append(L)
                L=['¶ '] if l in starts else ['']; 
                if carry: L[0]+=carry; prev=carry; carry=''
                else: prev=''
                line=l
            x=t
            if t in '"\'' : 
                x=q.get(i) or {'"':'"',"'":'’'}[t]
                if t=="'" and x=='’' and not prev: pass
            if '\xad' in t: x,carry=t.split('\xad',1); x+='-|'
            x=x.replace("'",'’')
            if it[i] and re.search(r'\w',t): x='_'+x+'_'
            if it[i] and carry: carry='_'+carry+'_'
            g=tag[i]
            if g:
                if g[0]==('~',): x=('{~' if g[1] else '')+x+('~}' if g[2] else '')
                elif g[1]: x='{'+'|'.join(y.replace('\xad','-') or '∅' for y in g[0])+'}'
                else: continue
            sp=' ' if prev and not (t in '.,;:!?)”—-*' and t!='*' or x in '”’' or prev[-1:] in '(“‘—-' ) else ''
            if t=='—' or (prev and prev[-1]=='—'): sp=''
            L.append(sp+x); prev=x
        out.append(L)
        if carry: out.append([carry])
        txt='\n'.join(''.join(L) for L in out).replace('_ _',' ').replace("'",'’')
        (OUTD/f'p{name(p)}.txt').write_text(txt+'\n')
        json.dump(dict(page=name(p),frame=f,tokens=[dict(t=t,line=l+1,italic=bool(i),**({'open':list(g[0])} if g else {})) for (t,l),i,g in zip(B,it,tag)],paragraph_lines=[s+1 for s in starts]),open(OUTD/f'p{name(p)}.json','w'),ensure_ascii=False)
        n['words']+=sum(bool(re.search(r'\w',t)) for t,_ in B); n['tokens']+=len(B); n['italic words']+=sum(1 for (t,_),i in zip(B,it) if i and re.search(r'\w',t)); n['paragraph starts']+=len(starts); n['pages']+=1
    (W/'out/machine/odd-indents.tsv').write_text('page\tframe\tline\toffset px\ttaken as paragraph\ttext\n'+'\n'.join('\t'.join(map(str,o)) for o in odd)+'\n')
    (W/'out/machine/open.tsv').write_text('page\tframe\tline\tkind\tPaddleOCR\tKraken\tPaddleOCR-VL\tarchive.org, same scan\tarchive.org, Google copy\tNisbet (alignment loose)\n'+'\n'.join('\t'.join(map(str,r)) for r in rows)+'\n')
    (W/'out/machine/counts.json').write_text(json.dumps(n,indent=1)); print(json.dumps(n,indent=1))
if __name__=='__main__': main()
