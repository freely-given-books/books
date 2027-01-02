# the same line in both copies, enlarged: two.py OUT p:line:wordfrac ...   (left Library of Congress, right Google)
import sys,html,subprocess
from common import *
from PIL import Image,ImageDraw
from sheet import F
from difflib import SequenceMatcher
T=re.split(r'<OBJECT ',(W/'scan-1852-carter-google/charityanditsfr01edwagoog_djvu.xml').read_text())[1:]
def gpage(p):
    n=p+18; fn=W/f'out/img/g{n}.png'
    if not fn.exists():
        subprocess.run(['pdftoppm','-r','300','-f',str(n),'-l',str(n),'-gray','-singlefile','-png',str(W/'scan-1852-carter-google/charityanditsfr01edwagoog.pdf'),str(fn)[:-4]],check=True)
    return Image.open(fn).convert('L')
def gline(p,text):
    o=T[p+18-1]; m=re.search(r'width="(\d+)" height="(\d+)"',o); gw,gh=int(m[1]),int(m[2])
    best=(0,None)
    for l in re.split(r'<LINE',o)[1:]:
        ws=re.findall(r'<WORD[^>]*coords="([\d,]+)"[^>]*>([^<]*)',l)
        if not ws: continue
        t=' '.join(html.unescape(w) for _,w in ws); r=SequenceMatcher(None,t,text,autojunk=False).ratio()
        if r>best[0]:
            c=[list(map(int,x.split(',')))[:4] for x,_ in ws]
            best=(r,(min(x[0] for x in c),min(x[3] for x in c),max(x[2] for x in c),max(x[1] for x in c)))
    im=gpage(p); ox,oy=(im.width-gw/2)/2,(im.height-gh/2)/2; b=best[1]
    return im,[int(b[0]/2+ox),int(b[1]/2+oy),int(b[2]/2+ox),int(b[3]/2+oy)]
def pair(p,line,a,w=330):
    d=json.load(open(W/f'out/found/{p:03d}.json')); ts=[(i,t) for i,(t,l) in enumerate(d['toks']) if l==line]
    n=sum(len(t)+1 for _,t in ts); c=sum(len(t)+1 for i,t in ts if i<a); fr=(c+1)/n; text=' '.join(t for _,t in ts)
    b=d['boxes'][line]; A=Image.open(SC/f'pages/{FR[p]:06d}.png').convert('L')
    out=[]
    for im,bx in ((A,b),gline(p,text)):
        x=bx[0]+(bx[2]-bx[0])*fr
        out.append(im.crop((int(x-w/2),bx[1]-8,int(x+w/2),bx[3]+8)).resize((w*2,(bx[3]-bx[1]+16)*2),Image.LANCZOS))
    return out
def main(out,items):
    rows=[(pair(*i[:3]),i[3]) for i in items]
    h=[max(c.height for c in r)+22 for r,_ in rows]
    S=Image.new('L',(1340,sum(h)),255); d=ImageDraw.Draw(S); y=0
    for (r,l),hh in zip(rows,h):
        d.text((3,y),l,font=F,fill=0); S.paste(r[0],(0,y+20)); S.paste(r[1],(675,y+20)); y+=hh
    S.save(out)
if __name__=='__main__':
    O=json.load(open(W/'out/open.json')); ids=list(map(int,sys.argv[2:]))
    main(sys.argv[1],[(O[i]['p'],O[i]['line'],O[i]['a'],f"{i} p{O[i]['p']} {O[i]['r']['P'][:20]}") for i in ids])
