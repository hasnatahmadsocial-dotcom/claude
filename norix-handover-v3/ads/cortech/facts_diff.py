# What actually changed on each published ADS Cortech page on Dec 3 (before = live/<h>.json, after = after-dec3 or after).
import json,glob,os,re,html
exec(open('act1.py').read()); exec(open('act2.py').read())
pub=P+P2[:20]
def units(b):
    b=re.sub(r'<br\s*/?>',' ',b)
    out=[]
    for tag,inner in re.findall(r'<(p|li|h[1-6])[^>]*>(.*?)</\1>',b,flags=re.S):
        t=html.unescape(re.sub(r'<[^>]+>','',inner)); t=re.sub(r'\s+',' ',t).strip()
        if t: out.append(t)
    return out
def cut(us):
    # drop bottom sections: from first 'About Cortech' heading-ish / 'Applications' unit onward
    for i,u in enumerate(us):
        if u in ('Applications','About Cortech') or u.startswith('About Cortech USA') or u.startswith('About Cortech Endurance'): return us[:i]
    return us
R={}
for af in sorted(glob.glob('live/*.after.json')):
    h=os.path.basename(af)[:-11]
    a=f'live/{h}.after-dec3.json' if os.path.exists(f'live/{h}.after-dec3.json') else af
    A=json.load(open(a)); A=A.get('product',A); B=json.load(open(f'live/{h}.json')); B=B.get('product',B)
    p=[x for x in pub if f"The {x['name']} is" in A['body_html']]
    num=h.split('-')[1].upper()
    q=[x for x in p if x['tab'].upper().startswith(num)]
    tab=(q or p)[0]['tab'] if p else '?'
    ub,ua=cut(units(B['body_html'])),cut(units(A['body_html']))
    rem=[u for u in ub if u not in ua]; add=[u for u in ua if u not in ub]
    vb={v['id']:v for v in B['variants']}; va={v['id']:v for v in A['variants']}
    vch=[]
    for i,v in va.items():
        o=vb.get(i)
        if not o: vch.append(f"NEW variant {v['title']} {v['sku']}"); continue
        for k,lab in [('title','name'),('sku','SKU'),('price','price'),('compare_at_price','compare-at')]:
            if o[k]!=v[k]: vch.append(f"{o['title']}: {lab} {o[k]} -> {v[k]}")
        if o['grams']!=v['grams']: vch.append(f"{v['title']}: weight {round(o['grams']/453.592,2)} -> {round(v['grams']/453.592,2)} lb")
    for i,o in vb.items():
        if i not in va: vch.append(f"REMOVED variant {o['title']} {o['sku']}")
    ib=[x['src'].split('/')[-1].split('?')[0] for x in B['images']]; ia=[x['src'].split('/')[-1].split('?')[0] for x in A['images']]
    R[h]={'tab':tab,'rem':rem,'add':add,'var':vch,'img_add':[x for x in ia if x not in ib],'img_rem':[x for x in ib if x not in ia],'title_ch':B['title']!=A['title']}
json.dump(R,open('facts_dec3.json','w'),ensure_ascii=False,indent=1)
for h,r in R.items():
    print('=====',r['tab'],'|',h)
    for x in r['rem']: print('  - OLD:',x[:200])
    for x in r['add']: print('  + NEW:',x[:200])
    for x in r['var']: print('  V',x)
    if r['img_add'] or r['img_rem']: print('  IMG +',len(r['img_add']),'-',len(r['img_rem']),r['img_rem'])
    if r['title_ch']: print('  TITLE CHANGED')
