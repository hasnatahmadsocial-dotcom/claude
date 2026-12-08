import json,re,html
R=json.load(open('cmp.json'))
def P(f): return json.load(open(f))['product']
def T(x): return html.unescape(re.sub(r'<[^>]+>','',x)).strip()
def codes(models):
    out=set()
    for x in models:
        lab,_,rest=x.partition(':')
        m=re.match(r'\s*([A-Z0-9][A-Z0-9/\-]*[0-9A-Z])\s+–',lab)
        if m: out.add(m.group(1))
        for c in re.findall(r'\b([A-Z]{0,4}\d{2,6}[A-Z]{0,6}|TP[A-Z]{2,4})\s+-\s',x): out.add(c)
    return out
D={}
for r in R:
    if not r['models_anc'] or r['models_ads']: continue
    ml=[x for k,l in r['models_anc'] for x in l]; cs=codes(ml)
    A=P('ads/'+r['ads']+'.json')['body_html'].split('<h2')[0]
    L=[T(x) for x in re.findall(r'<li[^>]*>(.*?)</li>',A,re.S)]
    hit=[]
    for i,l in enumerate(L):
        if any(re.search(r'(?<![A-Za-z0-9])'+re.escape(c)+r'(?![A-Za-z0-9])',l) for c in cs): hit.append(i)
    # header bullets ending with ':' right before a hit
    for i in list(hit):
        if i>0 and L[i-1].rstrip().endswith(':') and i-1 not in hit: hit.append(i-1)
    if hit: D[r['tab']]={'codes':sorted(cs),'remove':[L[i] for i in sorted(set(hit))]}
json.dump(D,open('dups.json','w'),indent=1,ensure_ascii=False)
for t,v in D.items():
    print('==',t,v['codes']); [print('   -',x[:140].replace('\n',' / ')) for x in v['remove']]
print(len(D))
