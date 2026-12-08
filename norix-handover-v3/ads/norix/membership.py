# ADS collection membership for every product (Dec 8). Output ads/norix/ads_membership.json {handle: [collection handles]}
import json, subprocess, random
cols = json.load(open('ads/cortech/ads_collections.json'))
mem = {}
for c in cols:
    h = c['handle']
    if h in ('all',): continue
    for p in range(1, 10):
        o = subprocess.run(['curl', '-s', f'https://www.americandetentionsupplies.com/collections/{h}/products.json?limit=250&page={p}&x={random.randint(1,99999)}'], capture_output=True, text=True).stdout
        if not o.startswith('{'): print('bad', h, p); break
        ps = json.loads(o)['products']
        for x in ps: mem.setdefault(x['handle'], []).append(h)
        if len(ps) < 250: break
json.dump(mem, open('ads/norix/ads_membership.json', 'w'), indent=0)
print(len(mem), 'products with collections')
