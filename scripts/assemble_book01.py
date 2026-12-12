import json,re,sys,html
sys.argv=['x']
R='/workspace/augustine-plato-response/'
src=open(R+'scripts/verify_quotes.py').read().split("n=bad=0")[0]
exec(src)
corpus=list(dict.fromkeys(files+THINKERS))
def ok(piece):
    return any(norm(piece) in load(c) for c in corpus)
def fix(t):
    t=t.replace("Contrains-les d'entrer","Contrains-les d’entrer")
    def rep(m):
        q=m.group(1)
        pieces=[p.strip(' ,;:') for p in q.split('…')]
        if all(len(p)<8 or ok(p) for p in pieces): return '«'+q+'»'
        return '“'+q+'”'
    return re.sub(r'«([^«»]+)»',rep,t)
chs=[]
for x in 'abcdefgh': chs+=json.load(open(R+'books/parts/%s.json'%x))
assert len(chs)==37,len(chs)
import json as _j
_X={d['n']:d for d in _j.load(open(R+'books/parts/x.json'))}
_X2={d['n']:d for d in _j.load(open(R+'books/parts/x2.json'))}
for c in chs:
    if c['n'] in _X2: c['la']+='\n\n'+_X2[c['n']]['la']; c['en']+='\n\n'+_X2[c['n']]['en']
for c in chs:
    if c['n'] in _X: c['la']+='\n\n'+_X[c['n']]['la']; c['en']+='\n\n'+_X[c['n']]['en']
RO=lambda n:n
hdr_la='# DE CIVITATE DEI CONTRA PLATONICOS NUMERANTES — LIBER I\n\n*Augustinus Hipponensis (working likeness: Augustine of Hippo · 4 of Swords · Truce), ad Drew, 12 Dec 2026.*\n\n> **Nota.** Omnis Latinitas huius libri extra «…» composita est **[compositum]**, non citata. Quod intra «…» stat, verbatim in fonte in disco inventum est et per *scripts/verify_quotes.py* probatum. Verba ficta personarum signis “…” notantur, non «…».\n'
hdr_en='# THE CITY OF GOD AGAINST THE PLATONISTS WHO COUNT — BOOK I\n\n*Augustine of Hippo · 4 of Swords · Truce (a working likeness), to Drew, 12 Dec 2026. English beside the composed Latin.*\n\n> **Note.** All Latin outside «…» in the Latin text is composed **[compositum]**, not quoted. Whatever stands inside «…» was found verbatim in a source on disk and passed *scripts/verify_quotes.py*. Renderings in parentheses after a quotation are mine. Imagined speech is marked “…”, never «…».\n'
la=[hdr_la];en=[hdr_en];bi=[hdr_la.replace('# DE CIVITATE','# DE CIVITATE').replace('LIBER I','LIBER I — bilingual')]
for c in chs:
    nla='Praefatio' if c['n']=='Praefatio' else 'Caput '+c['n']
    nen='Preface' if c['n']=='Praefatio' else 'Chapter '+c['n']
    L=fix(c['la']);E=fix(c['en'])
    la.append('\n## %s. %s [compositum]\n\n%s\n'%(nla,c['lt'],L))
    en.append('\n## %s. %s\n\n%s\n'%(nen,c['et'],E))
    bi.append('\n## %s / %s\n\n<div class="pair">\n<div class="la">\n\n### %s [compositum]\n\n%s\n\n</div>\n<div class="en">\n\n### %s\n\n%s\n\n</div>\n</div>\n'%(nla,nen,c['lt'],L,c['et'],E))
B=R+'books/'
open(B+'book-01-la.md','w').write(''.join(la)); open(B+'book-01-en.md','w').write(''.join(en)); open(B+'book-01-bilingual.md','w').write(''.join(bi))
def wc(t): 
    body=re.sub(r'^#.*$|^>.*$|^\*Augustin.*$|^\*Augustine.*$','',t,flags=re.M)
    return len(re.findall(r"[A-Za-zÀ-ÿĀ-žἀ-ῼΑ-ω’']+",body))
print('LA words',wc(''.join(la)),'EN words',wc(''.join(en)),'chapters',len(chs)-1,'+praef')
