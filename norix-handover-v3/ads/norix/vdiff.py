# Variant + image facts: ADS vs ANC for the 59 (from ads/norix/live_dec8). usage: python3 -I ads/norix/vdiff.py [SKU ...]
import json,sys,os
P=json.load(open('ads/norix/pairs59.json'))
only=sys.argv[1:]
def lb(g): return round(g/453.592,2)
for s,(ah,dh) in P.items():
    if only and s not in only: continue
    A=json.load(open(f'ads/norix/live_dec8/anc/{s}.json')); D=json.load(open(f'ads/norix/live_dec8/ads/{s}.json'))
    av={v['sku']:v for v in A['variants']}; dv={v['sku'][4:]:v for v in D['variants']}
    iss=[]
    if [o['name'] for o in A['options']]!=[o['name'] for o in D['options']]: iss.append(f"options {[o['name'] for o in D['options']]} -> ANC {[o['name'] for o in A['options']]}")
    for k,x in av.items():
        y=dv.get(k)
        if not y: iss.append(f'ANC SKU {k} ({x["title"]}) not on ADS'); continue
        if abs(x['grams']-y['grams'])>30: iss.append(f"weight {k} ADS {lb(y['grams'])} -> ANC {lb(x['grams'])}")
        if x['title']!=y['title']: iss.append(f"name {k} ADS '{y['title']}' | ANC '{x['title']}'")
        if (x['price'],x['compare_at_price'])!=(y['price'],y['compare_at_price']): iss.append(f"price {k} ADS {y['price']}/{y['compare_at_price']} -> ANC {x['price']}/{x['compare_at_price']}")
    for k in dv:
        if k not in av: iss.append(f'ADS SKU {k} ({dv[k]["title"]}) not on ANC')
    if [v['sku'] for v in A['variants']]!=[v['sku'][4:] for v in D['variants']] and set(av)==set(dv): iss.append('variant ORDER differs')
    ai=[os.path.basename(i['src'].split('?')[0]) for i in A['images']]; di=[os.path.basename(i['src'].split('?')[0]) for i in D['images']]
    strip=lambda n: n.rsplit('.',1)[0].split('_')[0] if False else n
    if len(ai)!=len(di): iss.append(f'images ADS {len(di)} vs ANC {len(ai)}')
    print(('✅' if not iss else '⚠️'),s,dh); [print('    ',i) for i in iss]
