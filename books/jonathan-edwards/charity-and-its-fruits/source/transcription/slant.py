# slant of every Kraken word box -> out/slant.json {page: [[line words: [word,slant,gain,x0,y0,x1,y1]]]}; the page's own lean taken off
import xml.etree.ElementTree as ET, numpy as np
from common import *
from PIL import Image
NS='{http://www.loc.gov/standards/alto/ns-v4#}'
SH=np.round(np.arange(-8,24)*0.02,3)
def box(e):
    x,y,w,h=(int(float(e.get(k))) for k in("HPOS","VPOS","WIDTH","HEIGHT")); return x,y,x+w,y+h
def words(f):
    out=[]
    for tl in ET.parse(SC/f'kraken/pages/{f:06d}.xml').iter():
        if not tl.tag.endswith('}TextLine'): continue
        L=[]
        for s in tl:
            if s.tag.endswith('}String'): L.append((s.get('CONTENT'),box(s)))
        bl=[float(v) for v in re.split(r'[ ,]+',tl.get('BASELINE'))] if tl.get('BASELINE') else None
        if L: out.append((L,bl))
    return out
def slant(ink):
    h,w=ink.shape; ys,xs=np.nonzero(ink)
    if len(xs)<40: return None
    sc=[]
    for s in SH:
        x2=np.round(xs+s*(ys-h)).astype(int); x2-=x2.min(); sc.append(float((np.bincount(x2).astype(float)**2).sum()))
    i=int(np.argmax(sc)); return float(SH[i]),round(sc[i]/sc[8],3),round(max(sc[18:23])/sc[8],3)   # best slant, gain, gain at 0.20-0.28
out={}
from foundation import PAGES
for p,f in PAGES:
    im=np.asarray(Image.open(SC/f'pages/{f:06d}.png').convert('L')); thr=np.median(im)*0.72
    res=[]
    for L,bl in words(f):
        r=[]
        LL=[]
        for w,(x0,y0,x1,y1) in L:
            m=re.match(r"(.*?[A-Za-z]{1,}[.,;:!?'\"”’)]*)([—–-])([“\"]?[A-Za-z].*)$",norm(w))
            if m and (m[2]=='—' or re.search(r'[.,;:!?”"]$',m[1])):      # two words glued by a dash: cut the box at the widest ink run of the dash
                wid=sum({'—':2.2,'i':.5,'l':.5,'.':.5,',':.5,'m':1.5,'w':1.4,'t':.7,'f':.7,'r':.8}.get(c,1) for c in w) or 1
                c1=sum({'i':.5,'l':.5,'.':.5,',':.5,'m':1.5,'w':1.4,'t':.7,'f':.7,'r':.8}.get(c,1) for c in m[1])/wid
                c2=1-sum({'i':.5,'l':.5,'.':.5,',':.5,'m':1.5,'w':1.4,'t':.7,'f':.7,'r':.8}.get(c,1) for c in m[3])/wid
                LL+=[(m[1],(x0,y0,int(x0+(x1-x0)*c1),y1)),(m[3],(int(x0+(x1-x0)*c2),y0,x1,y1))]
            else: LL.append((w,(x0,y0,x1,y1)))
        for w,(x0,y0,x1,y1) in LL:
            if bl:   # the x-height band above the baseline
                yb=np.interp((x0+x1)/2,bl[0::2],bl[1::2]); a,b=int(yb-40),int(yb+1)
            else: a,b=y0+(y1-y0)//5,y1-(y1-y0)//5
            s=slant(im[max(a,0):b,max(x0-2,0):x1+2]<thr)
            r.append([w,*(s or (None,None,None)),x0,a,x1,b])
        res.append(r)
    out[p]=res
json.dump(out,open(W/'out/slant.json','w'))
v=[w[1] for P in out.values() for l in P for w in l if w[1] is not None and len(w[0])>3]
print(len(v),np.histogram(v,bins=np.arange(-.17,.5,.04)))
g=[w[3] for P in out.values() for l in P for w in l if w[1] is not None and len(w[0])>3]
print(np.histogram(g,bins=np.arange(.5,2,.1)))
