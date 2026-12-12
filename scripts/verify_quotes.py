#!/usr/bin/env python3
"""verify_quotes.py — Augustine likeness, Phase 2A.
No args: check every «…» in verified-quotes.md against its named file.
With book files as args: every «…» span in those files (split at …) must occur verbatim
in at least one corpus file (all files named in verified-quotes.md + THINKERS below)."""
import re,html,sys
R='/workspace/augustine-plato-response/'
THINKERS=['/workspace/cicero-plato-response/essay-en.md','/workspace/nietzsche-plato-course/course-en.md',
 '/workspace/heidegger-prh-technik/treatise-en.md','/workspace/godel-likeness/responses/2026-12-11-plato-prh-dialogue.md',
 '/workspace/godel-likeness/lectures-prh-einstein/LECTURES.md','/workspace/aristotle-likeness/responses/2026-12-11-plato-prh-metaphysics.md',
 '/workspace/plato-likeness/prh-dialogue/COMPLETE_DIALOGUE.md','/workspace/plato-likeness/prh-dialogue/refs/huh-clean.txt']
cache={}
def load(p):
    if p not in cache:
        t=open(p,errors='ignore').read()
        if p.endswith('.html'): t=html.unescape(re.sub(r'<[^>]+>',' ',t))
        t=re.sub(r'[*_]','',t) if p.endswith('.md') else t
        t=re.sub(r'\s+',' ',t)
        t=re.sub(r' \d{1,3}(?=[ ,;:.?!])','',t)
        cache[p]=t
    return cache[p]
def norm(s): return re.sub(r' \d{1,3}(?=[ ,;:.?!])','',re.sub(r'\s+',' ',s)).strip()
md=open(R+'verified-quotes.md').read()
blocks=md.split('\n### ')[1:]
files=[]
for b in blocks:
    fm=re.search(r'\*\*File:\*\* \x60([^\x60]+)\x60',b); files.append(fm.group(1).split(' ')[0].rstrip(';'))
n=bad=0
if len(sys.argv)==1:
    for b,path in zip(blocks,files):
        la=re.search(r'\*\*(?:Latin|Text) \(verbatim\):\*\* «(.*)»\n',b).group(1)
        for piece in [p.strip(' ,;') for p in la.split('…')]:
            if len(piece)<8: continue
            n+=1
            if norm(piece) not in load(path): bad+=1; print('MISS',b.split('\n')[0][:50],'|',piece[:90])
else:
    corpus=list(dict.fromkeys(files+THINKERS))
    for f in sys.argv[1:]:
        t=open(f).read()
        for q in re.findall(r'«([^«»]+)»',t):
            for piece in [p.strip(' ,;:') for p in q.split('…')]:
                if len(piece)<8: continue
                n+=1
                if not any(norm(piece) in load(c) for c in corpus):
                    bad+=1; print('MISS',f.split('/')[-1],'|',piece[:100])
print('checked',n,'pieces; missing',bad)
