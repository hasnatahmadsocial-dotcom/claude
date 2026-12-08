# Fetch live ADS + ANC JSON for the 59 rewritten ADS Norix products (matched by SKU) -> ads/norix/live_dec8/
import json,subprocess,random,time,glob,sys
S='/tmp/claude-0/s/627619715857/scratchpad/'
anc=[]
for f in sorted(glob.glob(S+'anc/p*.json')): anc+=json.load(open(f))['products']
sk=json.load(open('ads/norix_sku2adshandle.json'))
L=[l.split('|')[1].strip() for l in open('ads/norix_anc_status_dec8.md') if l.startswith('- ')][32:]
only=sys.argv[1:]
def get(u):
    for i in range(5):
        o=subprocess.run(['curl','-s',u+f'?x={random.randint(1,99999)}'],capture_output=True,text=True).stdout
        try: return json.loads(o)['product']
        except: time.sleep(3)
pairs={}
for s in L:
    if only and s not in only: continue
    ah=[p['handle'] for p in anc if any((v['sku'] or '').split('-')[0]==s for v in p['variants'])]
    assert len(ah)==1,(s,ah)
    dh=sk[s][0]
    A=get(f'https://www.anchortex.com/products/{ah[0]}.json'); D=get(f'https://www.americandetentionsupplies.com/products/{dh}.json')
    json.dump(A,open(f'ads/norix/live_dec8/anc/{s}.json','w')); json.dump(D,open(f'ads/norix/live_dec8/ads/{s}.json','w'))
    pairs[s]=(ah[0],dh); print(s,ah[0],dh,flush=True)
if not only: json.dump(pairs,open('ads/norix/pairs59.json','w'),indent=0)
