# contact sheets of small crops: sheet.py OUTPREFIX items.json [cols rows width]   items: [{p,line,a,label}]
import sys
from common import *
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype(next(str(p) for p in Path('/usr/share/fonts').rglob('DejaVuSans.ttf')) if any(Path('/usr/share/fonts').rglob('DejaVuSans.ttf')) else next(str(p) for p in Path('/usr/share/fonts').rglob('*Sans*Regular.ttf')),17)
def crop(p,line,a=None,width=700,pad=6):
    d=json.load(open(W/f'out/found/{p:03d}.json')); b=d['boxes'][line]
    im=Image.open(SC/f'pages/{FR[p]:06d}.png').convert('L')
    if width and a is not None and b[2]-b[0]>width:
        ts=[(i,t) for i,(t,l) in enumerate(d['toks']) if l==line]
        n=sum(len(t)+1 for _,t in ts); c=0
        for i,t in ts:
            if i>=a: break
            c+=len(t)+1
        x=b[0]+(b[2]-b[0])*(c+2)/max(n,1); x0=int(min(max(b[0]-8,x-width/2),b[2]+8-width)); x1=x0+width
    else: x0,x1=b[0]-8,b[2]+8
    return im.crop((x0,b[1]-pad,x1,b[3]+pad))
def sheets(items,prefix,cols=2,rows=20,width=700):
    out=[]
    per=cols*rows
    for s in range(0,len(items),per):
        cs=[(crop(i['p'],i['line'],i['a'],width),i['label']) for i in items[s:s+per]]
        h=max(c.height for c,_ in cs)+22
        S=Image.new('L',(cols*(width+20),h*((len(cs)+cols-1)//cols)),255); dr=ImageDraw.Draw(S)
        for k,(c,l) in enumerate(cs):
            x=(k%cols)*(width+20); y=(k//cols)*h
            dr.text((x+4,y+1),l,font=F,fill=0); S.paste(c,(x,y+21)); 
            dr.line((x,y,x+width,y),fill=150)
        fn=f'{prefix}-{s//per:02d}.png'; S.save(fn); out.append(fn)
    return out
if __name__=='__main__':
    a=sys.argv; kw=list(map(int,a[3:]))
    print(sheets(json.load(open(a[2])),a[1],*kw))
