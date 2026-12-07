# Live check for the ADS Cortech final update.
# usage (from norix-handover-v3): python3 -I ads/cortech/final/chk.py <CODE e.g. CT-86484> [weights lb comma list] [prices 'i:price/compare,...']
# Weights default to the before-copy weights (unchanged). Also checks image alt texts and saves <handle>.after.json in ads/cortech/final/.
import json, sys, subprocess, random, time
code = sys.argv[1]
rows = json.load(open('ads/cortech/final/rows.json'))
r = [x for x in rows if x[2] == code][0]; h = r[3]
A = json.load(open(f'ads/cortech/final/{h}.before.json'))['product']
W = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else ','.join(str(round(v['grams'] / 453.592, 2)) for v in A['variants'])
P = sys.argv[3] if len(sys.argv) > 3 else ''
print(f'=== #{r[0] - 2} {r[1]} | {h}')
print('planned:', '; '.join(r[5]) or 'NO CHANGE')
# Wait for the save to reach the store: if the live description still equals the before copy, re-fetch (up to ~60 s).
def live():
    for i in range(5):
        o = subprocess.run(['curl', '-s', f'https://www.americandetentionsupplies.com/products/{h}.json?x={random.randint(1, 99999)}'], capture_output=True, text=True).stdout
        if o.startswith('{'): return json.loads(o)['product']
        time.sleep(4)
if any(x.startswith(('BH', 'text')) for x in r[5]):   # only when the description should change
    for i in range(12):
        L = live()
        if L and L['body_html'] != A['body_html']: break
        print('ℹ️ live description still the old one, waiting 5 s...'); time.sleep(5)
    else: print('⚠️ after 60 s the live description is still the OLD one (save not reached the store)')
subprocess.run(['python3', '-I', 'ads/check.py', h, f'ads/cortech/final/{h}.before.json', f'ads/html/{code}.html', W, P])
for i in range(5):
    o = subprocess.run(['curl', '-s', f'https://www.americandetentionsupplies.com/products/{h}.json?x={random.randint(1, 99999)}'], capture_output=True, text=True).stdout
    if o.startswith('{'): break
    time.sleep(4)
B = json.loads(o)['product']
alts = lambda P: [(x['src'].split('/')[-1].split('?')[0], x.get('alt')) for x in P['images']]
if alts(A) == alts(B): print('✅ image alt texts unchanged')
else:
    for a, b in zip(alts(A), alts(B)):
        if a != b: print('ℹ️ image', a, '->', b)
open(f'ads/cortech/final/{h}.after.json', 'w').write(o)
