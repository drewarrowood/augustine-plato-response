import re,os
R='/workspace/augustine-plato-response/'
S='/workspace/augustine-likeness/sources/'
rows=[];tot=0
for b in range(1,23):
    t=open(S+'civ%02d_latin_thelatinlibrary.txt'%b,errors='ignore').read()
    i=t.find('AUGUSTINI DE CIVITATE DEI LIBER'); i=t.find('\n',i)
    j=t.rfind('\n Augustine\n')
    if j<i: j=len(t)
    body=t[i:j]
    body=re.sub(r'\[[^\]]{1,8}\]',' ',body)
    words=re.findall(r"[A-Za-zÀ-ÿ]+",body)
    a=re.sub(r'\s+',' ',open(S+'civ%02d_latin_augustinus-it.txt'%b,errors='ignore').read())
    nums=[int(x) for x in re.findall(r'(?:^| )(\d{1,3})\. (?=[A-Z])',a[:60000])]
    mx=0
    for x in nums:
        if x==mx+1: mx=x
        elif x==1 and mx>1: break
    rows.append((b,len(words),mx)); tot+=len(words)
RO=['','I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI','XXII']
md=['# Book targets — measured from *De civitate Dei* on disk','',
'*Measured 12 Dec 2026 (America/New_York) by Augustine of Hippo · 4 of Swords · Truce. Script: BTscripts/measure_books.pyBT.*','',
'**Method.** Text: The Latin Library files BT/workspace/augustine-likeness/sources/civNN_latin_thelatinlibrary.txtBT. Counted span: from the line after the heading «AUGUSTINI DE CIVITATE DEI LIBER …» to the closing page chrome («Augustine / Christian Latin / The Latin Library / The Classics Page»), which is excluded. Bracketed section markers ([Pr], [I], [2] …) removed. A word = a maximal run of Latin letters (enclitics not split). Chapter count = capitula of the BREVICULUS in the augustinus.it file of the same book (the Praefatio of Book I not counted). Exact under this rule; another tokeniser will differ by a fraction of a percent.','',
'| Book | Latin words | Chapters | Target per language |','|---|---:|---:|---:|']
for b,w,c in rows: md.append('| %s | %s | %s | %s |'%(RO[b],format(w,','),c,format(w,',')))
md+=['| **Total** | **%s** | **%d** | |'%(format(tot,','),sum(r[2] for r in rows)),'',
'**Book I target:** %s Latin words; **%d chapters + Praefatio**. The reply\'s Book I Latin is drafted to that length; the English beside it is held within about ±15%% of the same figure.'%(format(rows[0][1],','),rows[0][2]),'',
'Note: Phase 1 figures in OUTLINE-22-BOOKS.md were a rough whitespace count including chrome and numerals; this table supersedes them.']
open(R+'book-targets.md','w').write('\n'.join(md).replace('BT','\x60')+'\n')
print('\n'.join(md[6:]))
