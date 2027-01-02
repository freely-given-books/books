# Nisbet's wording against Carter's: single-word differences, loose alignment -> printed list (used once, for SOURCES.md)
from common import *; import foundation as F
from collections import Counter
from difflib import SequenceMatcher
c=Counter(); pg={}; F.pos=0; miss=0; eq=0
for p,f in F.PAGES:
    T=[t for t,_ in json.load(open(W/f'out/found/{p:03d}.json'))['toks']]
    N=F.nis_page([F.key(t) for t in T]); a=[t.replace('\xad','').lower() for t in T]; n=[t.replace('\xad','').lower() for t in N]
    for tag,i,j,x,y in SequenceMatcher(None,a,n,autojunk=False).get_opcodes():
        if tag=='equal': eq+=j-i
        elif tag=='replace' and j-i==1==y-x and re.fullmatch('[a-z]{2,}',a[i]) and re.fullmatch('[a-z]{2,}',n[x]): c[(a[i],n[x])]+=1; pg[(a[i],n[x])]=p
V=Counter(t.replace('\xad','').lower() for p,_ in F.PAGES for t,_ in json.load(open(W/f'out/found/{p:03d}.json'))['toks'])
print(eq); print([(x,k) for x,k in c.most_common(45)])
print('both known words:',[(x,k,pg[x]) for x,k in c.items() if V[x[1]]>2 and x[0]!=x[1]][:90])
