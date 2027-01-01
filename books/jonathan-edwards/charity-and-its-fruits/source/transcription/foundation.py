# collate P K V (voters) + A G N (extra witnesses) page by page -> out/found/NNN.json, out/diffs.json
from difflib import SequenceMatcher
from collections import Counter
from witnesses import *
import sys
(W/'out/found').mkdir(exist_ok=True)
# Nisbet: running text, heads and page numbers off, tokens in one list
def nisbet():
    L=[]
    for pg in (W/'out/nisbet.txt').read_text().split('\f'):
        ls=[l for l in pg.splitlines() if l.strip()]
        ls=[l for i,l in enumerate(ls) if not (i<4 and is_head(l))]
        L+=ls
    return [t for t,_ in join_lines([(l,0) for l in L])]
NT=nisbet(); NK=[key(t) for t in NT]
pos=0
def nis_page(keys):
    """the Nisbet tokens that stand beside this page"""
    global pos
    lo=max(0,pos-150); win=NK[lo:pos+len(keys)+450]
    sm=SequenceMatcher(None,keys,win,autojunk=False)
    mb=[m for m in sm.get_matching_blocks() if m.size>=3]
    if not mb: return []
    a,b=mb[0],mb[-1]
    s=lo+b0 if (b0:=max(0,a.b-a.a))>=0 else lo
    e=lo+b.b+b.size+(len(keys)-b.a-b.size)
    pos=lo+b.b+b.size
    return NT[s:e]
def amap(base,other):
    """for each base index the other's tokens: list of (i1,i2,other tokens) for the differing spans, and equal set"""
    bk=[key(t) for t in base]; ok=[key(t) for t in other]
    sm=SequenceMatcher(None,bk,ok,autojunk=False)
    return sm.get_opcodes()
def span_read(ops,other,i1,i2):
    """other's reading of base[i1:i2] (a span whose borders are equal in the voters)"""
    out=[]
    for tag,a1,a2,b1,b2 in ops:
        if tag=='equal':
            s=max(a1,i1); e=min(a2,i2)
            if s<e: out+=other[b1+s-a1:b1+e-a1]
        elif tag=='insert':
            if i1<=a1<=i2 and (i1<i2 or a1==i1): out+=other[b1:b2]
        elif a1<i2 and a2>i1 or (i1==i2 and a1<=i1<=a2): out+=other[b1:b2]
    return out
def main():
    diffs=[]; tot=0; sus=0
    for p,fr in PAGES:
        r=get(fr,fr+3 if p>9000 else p+18,p in OPEN or p==9003)
        T={k:join_lines([(x[0],i) for i,x in enumerate(r[k])]) for k in r}
        boxes=[x[1] for x in r['P']]
        base=T['P']; B=[t for t,_ in base]
        O={k:[t for t,_ in T[k]] for k in 'KVAG'}
        O['N']=nis_page([key(t) for t in B])
        ops={k:amap(B,O[k]) for k in O}
        # differing spans of the voters, merged
        bad=[]
        for k in 'KV':
            for tag,a1,a2,b1,b2 in ops[k]:
                if tag!='equal': bad.append([a1,a2])
        # hyphen differences the key hides (not the line-end ones)
        bad.sort(); m=[]
        for s in bad:
            if m and s[0]<=m[-1][1]: m[-1][1]=max(m[-1][1],s[1])
            else: m.append(list(s))
        for s in m: 
            if s[0]==s[1] and s[0]<len(B) : s[1]+=1    # an insertion: take the next token with it
        mm=[]
        for s in m:
            if mm and s[0]<mm[-1][1]: mm[-1][1]=max(mm[-1][1],s[1])
            else: mm.append(s)
        spans=[]
        for a,b in mm:
            rd={'P':B[a:b]}; rd.update({k:span_read(ops[k],O[k],a,b) for k in O})
            spans.append(dict(p=p,a=a,b=b,line=base[a][1] if a<len(base) else base[-1][1],r={k:' '.join(v) for k,v in rd.items()},kind='diff'))
        # agreed by the three, but the extra witnesses say otherwise
        cov=set(i for s in mm for i in range(*s))
        votes=[Counter() for _ in B]
        for k in 'AGN':
            for tag,a1,a2,b1,b2 in ops[k]:
                if tag=='equal': continue
                x=' '.join(O[k][b1:b2])
                for i in range(a1,max(a2,a1+1)):
                    if i<len(B): votes[i][(a1,a2,x)]+=1
        seen=set()
        for i,v in enumerate(votes):
            for (a1,a2,x),n in v.items():
                if n>=2 and not any(j in cov for j in range(a1,max(a2,a1+1))) and (a1,a2) not in seen:
                    seen.add((a1,a2)); b=max(a2,a1+1)
                    rd={'P':B[a1:b]}; rd.update({k:span_read(ops[k],O[k],a1,b) for k in O})
                    spans.append(dict(p=p,a=a1,b=b,line=base[min(a1,len(base)-1)][1],r={k:' '.join(z) for k,z in rd.items()},kind='extra'))
        spans.sort(key=lambda s:s['a'])
        json.dump(dict(p=p,toks=base,boxes=boxes,kv=T['V']),open(W/f'out/found/{p:03d}.json','w'),ensure_ascii=False)
        diffs+=spans; tot+=len(B)
    json.dump(diffs,open(W/'out/diffs.json','w'),ensure_ascii=False,indent=0)
    print('tokens',tot,'spans',Counter(d['kind'] for d in diffs))
pm=json.load(open(W/'out/pagemap.json'))
OPEN={p for p,f in FR.items() if f and (pm[str(f)]['first'] and pm[str(f)]['first'][1]>300)}
PAGES=[(9003,8),(9004,9),(9005,10),(9006,11)]+[(p,f) for p,f in FR.items() if f]
if __name__=='__main__':
    print('opening pages',sorted(OPEN))
    main()
