# Live check of the 17 ADS pages after the v4 Applications update. python3 -I ads/cortech/check_v4.py (from norix-handover-v3)
import json,re,random,time,subprocess
exec(open('ads/check.py').read().split("e=open(exp)")[0].split("B=json.loads")[0].split("import time")[1].replace("h,before,exp","#"))
n=lambda s: re.sub(r'\s+(?=<)','',re.sub(r'\s+',' ',re.sub(r'</?span>|<span></span>','',re.sub(r' data-mce-[a-z-]+="[^"]*"','',s)).replace('<span></span>',''))).strip()
rows=json.load(open('ads/cortech/v4_pages.json')); ok=0
for f,h,i,t,_,_,_ in rows:
    raw=get(f'https://www.americandetentionsupplies.com/products/{h}.json?x={random.randint(1,99999)}')
    B=json.loads(raw)['product']; A=json.load(open(f'ads/cortech/live/{h}.before-v4.json'))['product']
    iss=[]
    exp=n(open('ads/html/'+f).read()); got=n(B['body_html'])
    if got!=exp:
        if got==n(open('ads/html/pre-v4/'+f).read()): iss.append('NOT SAVED (old text)')
        else:
            k=next((j for j in range(min(len(got),len(exp))) if got[j]!=exp[j]),min(len(got),len(exp)))
            iss.append(f'DESC differs @ {k}: LIVE ...{got[k-60:k+90]}... | EXP ...{exp[k-60:k+90]}...')
    for key in ['title','handle','vendor','product_type','tags']:
        if A[key]!=B[key]: iss.append(key+' changed')
    fv=lambda P:[(v['title'],v['sku'],v['price'],v['compare_at_price'],v['grams']) for v in P['variants']]
    if fv(A)!=fv(B): iss.append('VARIANTS changed')
    fi=lambda P:[(x['src'].split('/')[-1].split('?')[0],x.get('alt')) for x in P['images']]
    if fi(A)!=fi(B): iss.append('IMAGES changed')
    for bad in ['rough treatment','hide contraband in','Intake, booking, and holding','—']:
        if bad in B['body_html']: iss.append('has: '+bad)
    if not iss: ok+=1; open(f'ads/cortech/live/{h}.after-v4.json','w').write(raw)
    print('OK ' if not iss else 'BAD',f,B['updated_at'][:16],iss)
print('pass',ok,'of',len(rows))
