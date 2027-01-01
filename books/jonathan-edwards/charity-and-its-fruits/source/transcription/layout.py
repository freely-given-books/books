# layout facts for a page reader -> out/layout.tsv (every scan image), out/headings.tsv
from common import *; from collections import Counter
import foundation as F
from witnesses import paddle
OP=sorted(F.OPEN); pg={f:p for p,f in FR.items() if f}
kinds={1:'colour card (scanner)',2:'blank',3:'blank (library number in pencil)',4:'blank',5:'blank (scrawl)',6:'title page',7:'copyright page, library stamp, printers',8:'introduction iii',9:'introduction iv',10:'introduction v',11:'introduction vi',12:'contents vii',13:'contents viii',14:'contents ix',15:'blank',556:'blank',557:'blank',558:'blank',559:'paper-treatment label',560:'blank',561:'library label',562:'colour card (scanner)'}
heads={}
def raw(f):
    r=paddle(f,False); return r[0][0] if r and r[0][1][1]<300 else ''
H=Counter()
for f,p in pg.items():
    if p in F.OPEN: continue
    lec=sum(o<=p for o in OP); t=re.sub(r"^\W*\d+\W*|\W*\d+\W*$",'',raw(f)).strip(); heads[f]=(lec,p%2,t); H[(lec,p%2,t)]+=1
best={}
for (l,o,t),n in H.most_common(): best.setdefault((l,o),t)
rows=[]
for f in range(1,563):
    p=pg.get(f)
    if f in kinds: rows.append((f,'','',kinds[f],''))
    elif f in (339,340): rows.append((f,f-15,'','second shot of an opening already taken (images 337, 338); not used',''))
    elif 546<=f<=555: rows.append((f,'' if f==546 else f-545,'','publisher\'s advertisements',''))
    else:
        l=sum(o<=p for o in OP); d=json.load(open(W/f'out/found/{p:03d}.json'))
        rows.append((f,p,l,'text'+(', lecture opens (no running head)' if p in F.OPEN else ''),'' if p in F.OPEN else best[(l,p%2)]))
(W/'out/layout.tsv').write_text('scan image\tprinted page\tlecture\twhat\trunning head\n'+'\n'.join('\t'.join(map(str,r)) for r in rows)+'\n')
hd=[]
for p in range(1,531):
    fn=W/f'out/machine/p{p:03d}.json'
    if not fn.exists(): continue
    d=json.load(open(fn)); T=d['tokens']; st=set(d['paragraph_lines'])
    for i,t in enumerate(T):
        if t['line'] in st and (i==0 or T[i-1]['line']!=t['line']):
            x=' '.join(u['t'] for u in T[i:i+14]).replace('\xad','')
            m=re.match(r'([IVX]+|\d{1,2}) \. |(First|Second|Third|Fourth|Fifth|Sixth|Seventh|Secondly|Thirdly|Fourthly|Fifthly|Objection \d?) ',x)
            if m: hd.append((p,t['line'],m[0].strip().replace(' .','.'),x))
(W/'out/headings.tsv').write_text('page\tline\tmark\topening words\n'+'\n'.join('\t'.join(map(str,r)) for r in hd)+'\n')
(W/'out/layout.tsv').write_text((W/'out/layout.tsv').read_text().replace('\n317\t','\n(none)\t302-303\t10\tnot in this scan: PDF pages 320, 321 of the Google copy\t\n317\t'))
print(Counter(r[3].split(' ')[0] for r in rows),len(hd)); print(OP)
for k in sorted(best): print(k,best[k],'|',[(t,n) for (l,o,t),n in H.items() if (l,o)==k and t!=best[k]][:5])
