# settle diffs by rule -> out/ruled.json ; the rest -> out/open.json
# rule A: two of the three readings agree (spacing and line-end hyphen ignored) and at least two of the three
#   outside witnesses (A, G: the same plates; N: Nisbet's own setting) read the same; letters, case and marks all alike.
# rule B: the three agree and only the outside witnesses differ -> kept, unless it is a word that two of them share: image.
from common import *
from collections import Counter
D=json.load(open(W/'out/diffs.json'))
def sq(s): return s.replace('\xad','').replace('&quot;','"').replace('& quot ;','"').replace(' ','').replace('\u0301','')
ruled,open_=[],[]
for s in D:
    r=s['r']; v=[sq(r[k]) for k in 'PKV']
    c,n=Counter(v).most_common(1)[0]
    ext=sum(sq(r[k])==c for k in 'AGN')
    if s['kind']=='extra':
        alt=Counter(sq(r[k]) for k in 'AGN').most_common(1)[0]
        (open_ if alt[1]>=2 and alt[0]!=c else ruled).append(dict(s,pick='P',rule='B')); continue
    if n>=2 and (ext>=2): ruled.append(dict(s,pick='PKV'[v.index(c)],rule='A'))
    else: open_.append(s)
# the picked text takes its spacing from a reading that has the same letters
json.dump(ruled,open(W/'out/ruled.json','w'),ensure_ascii=False,indent=0)
json.dump(open_,open(W/'out/open.json','w'),ensure_ascii=False,indent=0)
print(len(ruled),Counter(x['rule'] for x in ruled),len(open_),Counter(x['kind'] for x in open_))
if __name__=='__main__':
    for i,s in enumerate(open_):
        r=s['r']; print(i,s['p'],s['line'],s['kind'][0],' | '.join(f"{k}:{r[k][:60]}" for k in 'PKVAGN'))
