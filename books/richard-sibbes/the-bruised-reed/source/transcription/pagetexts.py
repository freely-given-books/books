"""The transcription page by page (frame by frame), as plain text to read against the page image:
italics as _…_, margin notes as [note: …] where they stand, a line over a vowel kept."""
import re, json
from pathlib import Path
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
x = (Path.home() / "Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/source/bruised-reed-1635.tcp.xml").read_text()
x = x[x.find("<text"):]
parts = re.split(r'(<pb [^>]*facs="f1635:(\d+)"[^>]*/>)', x)
pages = {}
for i in range(1, len(parts), 3):
    f = int(parts[i + 1]); body = parts[i + 2]
    t = re.sub(r'<g ref="char:cmbAbbrStroke">̄</g>', '̄', body)
    t = re.sub(r'<note[^>]*>(.*?)</note>', r' [note: \1] ', t, flags=re.S)
    t = re.sub(r'<hi rend="sup">(.*?)</hi>', r'^\1', t)
    t = re.sub(r'<hi[^>]*>(.*?)</hi>', r'_\1_', t, flags=re.S)
    t = re.sub(r'</p>|<head>|</head>', '\n\n', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = "\n".join(" ".join(l.split()) for l in t.split("\n"))
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    pages[f] = t
(W / "fullread/pages.json").write_text(json.dumps({str(k): v for k, v in pages.items()}, ensure_ascii=False, indent=0))
print(len(pages), min(pages), max(pages))
