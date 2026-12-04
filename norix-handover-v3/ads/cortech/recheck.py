# Re-check every published ADS Cortech page: live vs ads/html/CT-*.html and vs the after-publish snapshot ads/cortech/live/<h>.after.json
# usage: python3 -I ads/cortech/recheck.py   (run from norix-handover-v3)
import json,re,glob,subprocess,time,random,os
exec(open('ads/check.py').read().split("e=open(exp)")[0].split("B=json.loads")[0].split("import time")[1].replace("h,before,exp","#"))  # get()
n=lambda s: re.sub(r'\s+(?=<)','',re.sub(r'\s+',' ',re.sub(r'</?span>|<span></span>','',re.sub(r' data-mce-[a-z-]+="[^"]*"','',s)).replace('<span></span>',''))).strip()
htmls={f:n(open(f).read()) for f in glob.glob('ads/html/CT-*.html')}
EXP255={'cortech-270-endurance-sync-chair','cortech-272-endurance-sync-slim-chair','cortech-274-endurance-sync-wedge-chair','cortech-276-endurance-sync-cube','cortech-endurance-x-series-laminate-table-w-steel-legs'}
links={}; out=[]; allsku={}
for af in sorted(glob.glob('ads/cortech/live/*.after.json')):
    h=os.path.basename(af)[:-11]; A=json.load(open(af)); A=A.get('product',A)
    hf=[f for f,t in htmls.items() if t==n(A['body_html'])]
    B=json.loads(get(f'https://www.americandetentionsupplies.com/products/{h}.json?x={random.randint(1,99999)}'))['product']
    iss=[]
    if not hf: iss.append('no HTML file matches the after-snapshot')
    elif n(B['body_html'])!=htmls[hf[0]]: iss.append('DESCRIPTION CHANGED since publish')
    for k in ['title','handle','vendor','product_type','tags']:
        if A[k]!=B[k]: iss.append(f'{k} changed')
    fv=lambda P:[(v['title'],v['sku'],v['price'],v['compare_at_price'],v['grams']) for v in P['variants']]
    if fv(A)!=fv(B): iss.append(f'VARIANTS changed: {set(fv(B))^set(fv(A))}')
    fi=lambda P:[(x['src'].split('/')[-1].split('?')[0],x.get('alt')) for x in P['images']]
    if fi(A)!=fi(B): iss.append('IMAGES changed since publish')
    body=B['body_html']
    if '—' in body: iss.append('em dash')
    h2=re.findall(r'<h2[^>]*>(.*?)</h2>',body)
    if not any('Applications' in x for x in h2) or not any('About Cortech' in x for x in h2): iss.append(f'H2s {h2}')
    for u in re.findall(r'href="([^"]+)"',body):
        if '/collections/' not in u: iss.append('non-collection link '+u)
        links.setdefault(u,[]).append(h)
    w=[round(v['grams']/453.592,2) for v in B['variants']]
    if any(abs(x-255)<.1 for x in w) and h not in EXP255: iss.append(f'255 lb {w}')
    if any(x==0 for x in w): iss.append('0 lb')
    for v in B['variants']:
        allsku.setdefault(v['sku'],[]).append(h)
        if float(v['price'])==0: iss.append('$0 price '+v['title'])
    imgs=fi(B); chart=[i for i,(f,a) in enumerate(imgs) if '18-Color-Chart' in f]
    if chart and chart[-1]!=len(imgs)-1: iss.append('18-color chart not last')
    out.append((h,hf[0].split('/')[-1] if hf else '?',len(B['variants']),w,len(imgs),B['updated_at'][:16],iss))
for u in links:
    c=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}',u],capture_output=True,text=True).stdout
    if c!='200':
        for r in out:
            if r[0] in links[u]: r[6].append(f'link {c} {u}')
for s,hs in allsku.items():
    if len(hs)>1:
        for r in out:
            if r[0] in hs: r[6].append(f'dup SKU {s}')
for h,f,nv,w,ni,up,iss in out:
    print(('⚠️ ' if iss else '✅ ')+f'{f} | {nv} var | {",".join(str(x) for x in w)} lb | {ni} img | upd {up}'+('' if not iss else ' | '+' ; '.join(iss)))
print('pages',len(out),'| issues',sum(1 for r in out if r[6]),'| links checked',len(links))
