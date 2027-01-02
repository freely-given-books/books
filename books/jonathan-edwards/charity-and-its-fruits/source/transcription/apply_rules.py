# spacing of a ruled reading: the witness with the same letters whose words are all known
from common import *
from collections import Counter
vocab=Counter()
for f in sorted((W/'out/found').glob('*.json')):
    for t,l in json.load(open(f))['toks']: vocab[t.replace('\xad','').lower()]+=1
def best(s):
    sq=lambda x:x.replace('\xad','').replace('&quot;','"').replace('& quot ;','"').replace(' ','').replace('\u0301','')
    r=s['r']; c=sq(r[s['pick']]); cand=[r[k] for k in 'KPVAGN' if sq(r[k])==c]
    def bad(x): 
        t=x.replace('\xad','').lower().split(); return (sum(vocab[w]<2 and len(w)>1 for w in t),len(t))
    return sorted(cand,key=bad)[0]
