# pp. 302-303, lacking in the Library of Congress scan: Tesseract (CPU) on the Google copy, against archive.org's OCR of the same copy
from common import *; import witnesses as w
from difflib import SequenceMatcher
for p in (302,303):
    a=[l for l in (W/f'scan-1852-carter-google/pages/g-{p+18}.txt').read_text().splitlines() if l.strip()][1:]
    a=[l for l in a if len(l.strip())>2]
    H='THESPIRITOFCHARITY' if p==302 else 'THEOPPOSITEOFACENSORIOUSSPIRIT'
    g=[t for t,_ in w.strip([(t,None) for t in w.djvu('scan-1852-carter-google/charityanditsfr01edwagoog_djvu.xml')[p+17]],False,H)]
    a=[re.sub(r'\s*[|°]+\s*$|^[_\s]+','',l) for l in a]; g=[l for l in g if not re.search(r'OFPOS|SPIRIT\. ?8',l)]
    A=join_lines([(l,i) for i,l in enumerate(a)]); G=join_lines([(l,i) for i,l in enumerate(g)])
    out={}; n=0
    for tag,a1,a2,b1,b2 in SequenceMatcher(None,[t for t,_ in A],[t for t,_ in G],autojunk=False).get_opcodes():
        x=' '.join(t for t,_ in A[a1:a2]); ln=A[min(a1,len(A)-1)][1]
        if tag=='equal':
            for t,l in A[a1:a2]: out.setdefault(l,[]).append(t)
        else: n+=1; out.setdefault(ln,[]).append('{'+(x or '∅')+'|'+(' '.join(t for t,_ in G[b1:b2]) or '∅')+'}')
    txt='\n'.join(re.sub(r' ([,.;:?!)])',r'\1',' '.join(v)).replace('\xad','-|') for _,v in sorted(out.items()))
    (W/f'out/machine/p{p}.txt').write_text('# two readings only (Tesseract | archive.org), Google copy; no italics, no paragraph marks, a word divided at the line end stands whole on its first line\n'+txt+'\n'); print(p,n,'unsettled')
