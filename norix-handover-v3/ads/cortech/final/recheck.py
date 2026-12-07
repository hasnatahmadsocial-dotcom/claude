# Full recheck of all ADS Cortech pages: live now vs the snapshot taken when each page passed
# (<handle>.after.json) or, for no-change pages, vs the before copy. Run from norix-handover-v3.
import json, subprocess, random, time, re
rows = json.load(open('ads/cortech/final/rows.json'))
n = lambda s: re.sub(r'\s+(?=<)', '', re.sub(r'\s+', ' ', s or '')).strip()
def live(h):
    for i in range(5):
        o = subprocess.run(['curl', '-s', f'https://www.americandetentionsupplies.com/products/{h}.json?x={random.randint(1,99999)}'], capture_output=True, text=True).stdout
        if o.startswith('{'): return json.loads(o)['product']
        time.sleep(4)
V = lambda p: [(v['title'], v['sku'], v['price'], v['compare_at_price'], v['grams']) for v in p['variants']]
I = lambda p: [(x['src'].split('/')[-1].split('?')[0], x.get('alt')) for x in p['images']]
bad = 0
for r in rows:
    h = r[3]; ref = 'after' if r[5] else 'before'
    try: R = json.load(open(f'ads/cortech/final/{h}.{ref}.json'))['product']
    except FileNotFoundError: print('⚠️', r[0]-2, h, 'no', ref, 'file'); bad += 1; continue
    L = live(h)
    if not L: print('⚠️', r[0]-2, h, 'not reachable'); bad += 1; continue
    errs = [k for k, a, b in [('description', n(R['body_html']), n(L['body_html'])), ('title', R['title'], L['title']),
            ('tags', R['tags'], L['tags']), ('variants', V(R), V(L)), ('images', I(R), I(L)), ('vendor', R['vendor'], L['vendor'])] if a != b]
    if r[5] and ('Mental health and suicide' in L['body_html']): errs.append('MH line still there')
    print(('✅' if not errs else '⚠️'), f'#{r[0]-2}', r[2], ref, ', '.join(errs)); bad += bool(errs)
print('TOTAL', len(rows), 'pages, problems:', bad)
