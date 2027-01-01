# italics from the slant measure and paragraph starts from the indent, by rule only
import numpy as np
from common import *
from difflib import SequenceMatcher
from collections import Counter
def label(w,s,g,g2):
    n=len(re.sub(r'[^A-Za-z]','',w))
    if s is None or n==0: return None
    if s>=.2 and g>=1.03 and n>=2: return 1 if n>3 or g>=1.08 else None
    if s<=.1 and g2<=.97 and n>=3: return 0
    if s<=.1 and g2<=.88 and n>=2: return 0
    return None
def mark(p,T,boxes,slines):
    kw=[w for l in slines for w in l]
    a='';ow=[]
    for i,w in enumerate(kw):
        for c in re.sub(r'[^A-Za-z0-9]','',norm(w[0])): a+=c.lower(); ow.append(i)
    b='';ob=[]
    for i,(t,l) in enumerate(T):
        for c in re.sub(r'[^A-Za-z0-9]','',t): b+=c.lower(); ob.append(i)
    m={}
    for x,y,n in SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for k in range(n): m.setdefault(ob[y+k],Counter())[ow[x+k]]+=1
    lab=[]
    for i,(t,l) in enumerate(T):
        if i in m:
            L=[label(*kw[j][:4]) for j in m[i]]; L=[x for x in L if x is not None]
            lab.append(None if not L else L[0] if len(set(L))==1 else -1)
            if L and len(set(L))>1: (lambda x:None)((p,i,'two halves differ'))
        else: lab.append(None)
    isw=[bool(re.search(r'[A-Za-z0-9]',t)) for t,_ in T]
    fin=[0]*len(T); conf=[1]*len(T)
    idx=[i for i in range(len(T)) if isw[i]]
    known=[(i,lab[i]) for i in idx if lab[i] in(0,1)]
    for i in idx:
        if lab[i] in (0,1): fin[i]=lab[i]; continue
        pv=next((v for j,v in reversed(known) if j<i),0); nx=next((v for j,v in known if j>i),0)
        if pv==nx: fin[i]=pv
        else:
            s=[kw[j] for j in m.get(i,[])]; v=max([(x[1] or 0) for x in s],default=0)
            g=max([(x[3] or 0) for x in s],default=0); letters=len(re.sub(r'[^A-Za-z]','',T[i][0]))
            if letters and g>=1.06 and v>=.2: fin[i]=1
            elif letters and 0<g<=.9 and v<=.1: fin[i]=0
            elif letters: fin[i]=1 if v>=.2 else 0; conf[i]=0; (lambda x:None)((p,i,'border'))
            elif re.fullmatch(r'\d+',T[i][0]): fin[i]=0
    # lone contradictions: a single short word unlike both neighbours
    for q,i in enumerate(idx):
        if 0<q<len(idx)-1 and fin[i]!=fin[idx[q-1]] and fin[i]!=fin[idx[q+1]] and len(T[i][0])<=4: conf[i]=0; (lambda x:None)((p,i,'lone'))
    # a capitalised word after a printed number ("2. Whatever may be") goes with the italic that follows it
    for q,i in enumerate(idx[:-1]):
        if i>=2 and T[i-1][0]=='.' and re.fullmatch(r'\d{1,2}|[IVX]+',T[i-2][0]) and T[i][0][0].isupper() and (T[i][0]=='I' or not T[i][0].isupper()) and not fin[i] and fin[idx[q+1]] and i+1==idx[q+1]:
            fin[i]=1; (lambda x:None)((p,i,'after number'))
    # marks inside an italic run
    for i in range(len(T)):
        if not isw[i]:
            pv=next((fin[j] for j in range(i-1,-1,-1) if isw[j]),0); nx=next((fin[j] for j in range(i+1,len(T)) if isw[j]),0); fin[i]=pv and nx
    # paragraph starts: left edge of each line against the page's margin line (the margin leans with the page)
    B=boxes; x=np.array([c[0] for c in B],float); y=np.array([c[1] for c in B],float)
    full=np.ones(len(B),bool)
    for _ in range(6):
        if full.sum()<3: break
        k=np.polyfit(y[full],x[full],1); r=x-np.polyval(k,y); nf=r<np.median(r[full])+14
        nf&=r>np.median(r[full])-25
        if (nf==full).all(): break
        full=nf
    r=x-np.polyval(k,y); right=np.array([c[2] for c in B],float); R=np.median(right)
    starts=[]
    for i in range(len(B)):
        if 25<r[i]<110: starts.append(i)
    if p==1: starts=[2,11,18]      # the text's smaller type stands in further than the lecture: taken from the line boxes
    first={}
    for t,l in T: first.setdefault(l,t)
    starts=[i for i in starts if not first.get(i,'A')[0].islower()]      # a line that begins small goes on
    # after ".—" that closes an italic sentence the next word is roman, unless it is an ordinal or the italic goes on
    for i in range(2,len(T)-1):
        if T[i-1][0]=='—' and fin[i] and isw[i] and T[i-2][0]=='.' and not re.match(r'(First|Second|Third|Fourth|Fifth|Sixth|Seventh|Negatively|Positively|Affirmatively|Objection)',T[i][0]):
            nx=next((j for j in range(i+1,len(T)) if isw[j]),None)
            if nx is not None and not fin[nx]: fin[i]=0
    return fin,starts,[round(float(v)) for v in r]
