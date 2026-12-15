import json,re,sys
exec(open('../scripts/doc-builder/build3.py').read())
__file__='pfc3.py'; exec(open('pfc3.py').read().rsplit('\nif __name__',1)[0])
doc=json.load(open(sys.argv[1]))['content']
tabs={t['tabProperties']['tabId']:t for t in doc['tabs']}
ids=[l.split()[0] for l in open('ids_fc3.txt') if l.strip()][1:]
only=sys.argv[2:] 
sty={'h1':'HEADING_1','h2':'HEADING_2','h3':'HEADING_3'}
for n,(tid,(d,want)) in enumerate(zip(ids,PAGES3)):
    if only and str(n) not in only: continue
    paras=[e['paragraph'] for e in tabs[tid]['documentTab']['body']['content'] if 'paragraph' in e]
    got=[]
    for p in paras:
        txt=''.join(x.get('textRun',{}).get('content','') for x in p['elements']).rstrip('\n')
        bold=''.join('**'+x['textRun']['content'].rstrip('\n')+'**' if x.get('textRun',{}).get('textStyle',{}).get('bold') else x.get('textRun',{}).get('content','') for x in p['elements']).rstrip('\n').replace('****','')
        links=[x['textRun']['textStyle']['link']['url'] for x in p['elements'] if 'link' in x.get('textRun',{}).get('textStyle',{})]
        lvl=p['bullet'].get('nestingLevel',0) if 'bullet' in p else None
        got.append((p['paragraphStyle'].get('namedStyleType'),lvl,txt,bold,links))
    while got and got[-1][2]=='': got.pop()
    errs=[]
    if len(got)!=len(want): errs.append(f'COUNT {len(got)} vs {len(want)}')
    for (k,md),(st,lvl,txt,bold,links) in zip(want,got):
        plain,b,l=parse(md)
        if txt!=plain: errs.append('TEXT:'+plain[:50]+' || '+txt[:50])
        if st!=sty.get(k,'NORMAL_TEXT'): errs.append('STYLE:'+plain[:40])
        exp={'b1':0,'n1':0,'b2':1}.get(k)
        if lvl!=exp: errs.append(f'BULLET {lvl} vs {exp}:'+plain[:40])
        if bold!=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',md): errs.append('BOLD:'+plain[:40])
        if sorted(set(links))!=sorted(set(re.findall(r'\]\(([^)]+)\)',md))): errs.append('LINK:'+plain[:40])
    print(tabs[tid]['tabProperties']['title'],'|',len(got),'paras |','OK' if not errs else errs[:6])
