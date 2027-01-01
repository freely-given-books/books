import re,json
from pathlib import Path
W=Path(__file__).resolve().parent.parent
SC=W/'scan-1852-carter'
HEADWORDS=re.compile(r"^[\W\d]*[A-ZÀÉ0-9 ,.'’\-;:]+[\W\d]*$")
DQ='"'; SQ="'"
WORD=r"[A-Za-zÀ-ÿ0-9]+(?:['&][A-Za-zÀ-ÿ0-9]+|-[A-Za-zÀ-ÿ0-9]+)*\xad?"
TOK=re.compile(r"[A-Za-zÀ-ÿ0-9]+(?:['&\-\xad][A-Za-zÀ-ÿ0-9]+)*|--|\S")
def norm(s):
    s=s.replace('\u00ac','-').replace('\u2019',SQ).replace('\u2018',SQ).replace('`',SQ).replace('\u00b4',SQ)
    s=re.sub("[\u201c\u201d\u201e\u201f\u2033]|''",DQ,s)
    s=s.replace('\u2013','-').replace('\u2014','—').replace('--','—').replace('ſ','s').replace('æ','ae') if False else s.replace('\u2013','-').replace('--','—').replace('ſ','s')
    return s
def body_frames():
    """printed page -> frame of the Library of Congress scan (302, 303 missing; 324, 325 doubled)"""
    m={}
    for p in range(1,531):
        if p<=301: m[p]=p+15
        elif p in (302,303): m[p]=None
        elif p<=325: m[p]=p+13
        else: m[p]=p+15
    return m
FR=body_frames()
def join_lines(lines):
    """[(text,lineno)] -> [(tok,lineno)], a line-end hyphen joined with \\xad and the word kept on its first line"""
    out=[]; carry=None
    for t,n in lines:
        toks=TOK.findall(norm(t))
        if not toks: continue
        if carry is not None:
            w,ln=carry
            if re.match(r'[A-Za-zÀ-ÿ0-9]',toks[0]): out.append((w+'\xad'+toks[0],ln)); toks=toks[1:]
            else: out.append((w,ln)); out.append(('-',ln))
            carry=None
        if len(toks)>=2 and toks[-1]=='-' and re.search(r'[A-Za-z]-$',norm(t).rstrip()):
            out+= [(x,n) for x in toks[:-2]]; carry=(toks[-2],n)
        else: out+=[(x,n) for x in toks]
    if carry: out.append((carry[0]+'\xad',carry[1]))
    return out
def key(t): return t.replace('\xad','').replace('-','') if len(t)>1 else t
