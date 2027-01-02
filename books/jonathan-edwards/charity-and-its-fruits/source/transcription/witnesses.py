# all witnesses of one printed page as token lists, heads and signatures taken off
import html
from common import *
def is_head(t):
    s=t.strip()
    if re.fullmatch(r'[\d\W]{1,5}|[ivxl]{1,5}\.?',s): return True
    L=re.sub(r'[^A-Za-z]','',s)
    return len(L)>=8 and sum(c.isupper() for c in L)/len(L)>.8
def letters(t): return re.sub(r'[^A-Z]','',t.upper())
def headlike(t,H):
    """the line is the page number or (part of) this page's running head H, read from the first row"""
    if re.fullmatch(r'[\d\W]{1,6}|[ivxl]{1,5}\.?',t.strip()): return True
    from difflib import SequenceMatcher
    x=letters(t)
    if not x or not is_head(t) and len(x)>6: return False
    m=sum(k.size for k in SequenceMatcher(None,x,H,autojunk=False).get_matching_blocks() if k.size>1)
    return m/len(x)>.55
def strip(lines,opening,H=''):
    """lines [(text,box)] top to bottom"""
    L=[x for x in lines if x[0].strip()]
    if not opening:
        k=0
        while L and k<3 and headlike(L[0][0],H): L=L[1:]; k+=1
    while L and re.fullmatch(r"\W*\d{0,2}\s*[*†]?\W*",L[-1][0].strip()) : L=L[:-1]
    return L
def paddle(f,opening):
    d=json.load(open(SC/f'paddle/pages/{f:06d}.json'))
    d=[x for x in d if x['text'].strip()]
    d.sort(key=lambda x:(x['box'][1]+x['box'][3])/2)
    rows=[]
    for x in d:
        c=(x['box'][1]+x['box'][3])/2
        if rows and abs(rows[-1][0]-c)<22: rows[-1][1].append(x)
        else: rows.append([c,[x]])
    out=[]
    for c,xs in rows:
        xs.sort(key=lambda x:x['box'][0])
        b=[min(x['box'][0] for x in xs),min(x['box'][1] for x in xs),max(x['box'][2] for x in xs),max(x['box'][3] for x in xs)]
        out.append((' '.join(x['text'] for x in xs),b))
    return out
def kraken(f):
    return (SC/f'kraken/pages/{f:06d}.txt').read_text().splitlines()
def vl(f):
    t=(SC/f'paddlevl/pages/{f:06d}.txt').read_text()
    t=re.sub(r'<div.*?</div>|</?[a-z]+[^>]*>','',t,flags=re.S); t=re.sub(r'^#+ ','',t,flags=re.M)
    t=re.sub(r'\$\s*\^?\{?([^$}]*)\}?\s*\$',r'\1',t)
    return t.splitlines()
_dj={}
def djvu(path):
    if path not in _dj:
        t=(W/path).read_text()
        pages=[]
        for o in re.split(r'<OBJECT ',t)[1:]:
            pages.append([' '.join(html.unescape(w) for w in re.findall(r'<WORD[^>]*>([^<]*)',l)) for l in re.split(r'<LINE',o)[1:]])
        _dj[path]=pages
    return _dj[path]
def get(f,gp,opening):
    r={}
    P=paddle(f,opening); H=letters(P[0][0]) if P and P[0][1][1]<300 else ''
    if P and P[0][1][1]<300: P=P[1:]
    r['P']=strip([(t,b) for t,b in P],True)
    for k,ls in (('K',kraken(f)),('V',vl(f)),('A',djvu('scan-1852-carter/charityitsfruits00edw_djvu.xml')[f-2]),
                 ('G',djvu('scan-1852-carter-google/charityanditsfr01edwagoog_djvu.xml')[gp-1])):
        r[k]=strip([(t,None) for t in ls],opening,H)
    return r
