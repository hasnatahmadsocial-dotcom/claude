# Live check for item 4 (ANC additions on ADS Cortech pages).
# usage (from norix-handover-v3): python3 -I ads/cortech/anc_add/chk.py <CODE e.g. CT-86484>
# Before copy = ads/cortech/anc_add/ads/<handle>.json (live Dec 8). Planned HTML = ads/cortech/anc_add/out/<CODE>.html
import json, sys, subprocess, random, time
D = 'ads/cortech/anc_add/'
code = sys.argv[1]
L = json.load(open(D + 'out/log.json')); t, v = [(t, v) for t, v in L.items() if v['code'] == code][0]
h = v['handle']; before = D + f'ads/{h}.json'
print(f'=== {t} | {h}'); [print('planned:', x) for x in v['log'] or ['add models/install sections']]
A = json.load(open(before))['product']
def live():
    for i in range(5):
        o = subprocess.run(['curl', '-s', f'https://www.americandetentionsupplies.com/products/{h}.json?x={random.randint(1, 99999)}'], capture_output=True, text=True).stdout
        if o.startswith('{'): return o
        time.sleep(4)
for i in range(12):
    o = live(); B = json.loads(o)['product']
    if B['body_html'] != A['body_html']: break
    print('ℹ️ live description still the old one, waiting 5 s...'); time.sleep(5)
else: print('⚠️ after 60 s the live description is still the OLD one')
W = ','.join(str(round(x['grams'] / 453.592, 2)) for x in A['variants'])
subprocess.run(['python3', '-I', 'ads/check.py', h, before, D + f'out/{code}.html', W, ''])
alts = lambda P: [(x['src'].split('/')[-1].split('?')[0], x.get('alt')) for x in P['images']]
print('✅ image alt texts unchanged' if alts(A) == alts(B) else '⚠️ image alt texts changed')
open(D + f'after/{h}.json', 'w').write(o)
