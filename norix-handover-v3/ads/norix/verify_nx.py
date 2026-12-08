# Verify one ADS Norix copy-doc tab against its source items.
# usage: python3 -I ads/norix/verify_nx.py <docjson> <tabId> <python expr giving items, evaluated after exec of shared_nx.py (+ prod_nx.py if present)>
import json,sys,re,os
doc=json.load(open(sys.argv[1])); doc=doc.get('content',doc)
exec(open('ads/norix/shared_nx.py').read())
if os.path.exists('ads/norix/prod_nx.py'): exec(open('ads/norix/prod_nx.py').read())
items=eval(sys.argv[3])
def tabs(ts):
    for t in ts:
        yield t; yield from tabs(t.get('childTabs',[]))
T={t['tabProperties']['tabId']:t for t in tabs(doc['tabs'])}
body=T[sys.argv[2]]['documentTab']['body']['content']
paras=[]
for el in body:
    p=el.get('paragraph')
    if not p: continue
    txt=''.join(r.get('textRun',{}).get('content','') for r in p['elements']).rstrip('\n')
    bold=[r['textRun']['content'] for r in p['elements'] if r.get('textRun',{}).get('textStyle',{}).get('bold')]
    links=[(r['textRun']['content'],r['textRun']['textStyle']['link'].get('url')) for r in p['elements'] if r.get('textRun',{}).get('textStyle',{}).get('link')]
    paras.append((p['paragraphStyle'].get('namedStyleType'),'bullet' in p,txt,bold,links))
while paras and paras[-1][2]=='': paras.pop()
sty={'h1':'HEADING_1','h2':'HEADING_2','h3':'HEADING_3'}
errs=[]
if len(paras)!=len(items): errs.append(f'COUNT doc {len(paras)} vs src {len(items)}')
for i,((k,md),(st,bu,txt,bold,links)) in enumerate(zip(items,paras)):
    want=re.sub(r'\*\*(.+?)\*\*',r'\1',md); want=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1',want)
    wb=re.findall(r'\*\*(.+?)\*\*',md); wl=re.findall(r'\[([^\]]+)\]\(([^)]+)\)',md)
    if txt!=want: errs.append(f'{i} TEXT\n  doc {txt!r}\n  src {want!r}')
    if st!=sty.get(k,'NORMAL_TEXT'): errs.append(f'{i} STYLE {st} vs {k}: {want[:40]}')
    if bu!=(k in('b1','n1')): errs.append(f'{i} BULLET {bu} vs {k}: {want[:40]}')
    if ''.join(bold).replace('\n','')!=''.join(wb): errs.append(f'{i} BOLD {bold} vs {wb}')
    if [(a,u) for a,u in links]!=wl: errs.append(f'{i} LINK {links} vs {wl}')
print('title:',T[sys.argv[2]]['tabProperties']['title'],'| paras',len(paras),'src',len(items))
print('\n'.join(errs) if errs else 'ALL OK')
