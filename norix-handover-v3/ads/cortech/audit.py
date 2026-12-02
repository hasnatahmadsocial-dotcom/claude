# ADS Cortech vs ANC (corrected) variants + images. python3 -I ads/cortech/audit.py > ads/cortech/audit.txt
import json
ads={p['handle']:p for p in json.load(open('ads/cortech/ads_all_dec2.json'))}
anc={p['handle']:p for p in json.load(open('ads/cortech/anc_all_dec2.json'))}
pairs=json.load(open('ads/cortech/pairs.json'))
w=lambda v:round(v['grams']/453.592,1)
for a,hs in pairs:
    A=ads[a]; print('=====',a,'|',A['title'])
    if not hs: print('  NO ANC PAIR'); continue
    N=anc[hs[0]]; print('  ANC',N['handle'],'|',N['title'])
    print(f"  variants ADS {len(A['variants'])} / ANC {len(N['variants'])}; images ADS {len(A['images'])} / ANC {len(N['images'])}")
    nb={v['sku']:v for v in N['variants']}
    for v in A['variants']:
        s=(v['sku'] or '').replace('ADS-','',1); n=nb.get(s)
        if not n: print('   ADS-only',v['title'],v['sku'],v['price'],w(v)); continue
        d=[]
        if v['title']!=n['title']: d.append(f"name '{v['title']}' -> '{n['title']}'")
        if v['price']!=n['price'] or (v['compare_at_price'] or '')!=(n['compare_at_price'] or ''): d.append(f"price {v['price']}/{v['compare_at_price']} vs ANC {n['price']}/{n['compare_at_price']}")
        if w(v)!=w(n): d.append(f"weight {w(v)} -> {w(n)}")
        if d: print('   ',s,'; '.join(d))
    sk={(v['sku'] or '').replace('ADS-','',1) for v in A['variants']}
    for v in N['variants']:
        if v['sku'] not in sk: print('   ANC-only',v['title'],v['sku'],v['price'],w(v))
    ai={i['src'].split('/')[-1].split('?')[0].rsplit('_',1)[0] for i in A['images']}
    ni=[i['src'].split('/')[-1].split('?')[0] for i in N['images']]
    miss=[x for x in ni if x.rsplit('_',1)[0] not in ai and x.split('.')[0] not in {y.split('.')[0] for y in ai}]
    if miss: print('   ANC images not on ADS:',miss)
