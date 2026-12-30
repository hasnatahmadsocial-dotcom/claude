# Massif variant changes (Andrew's marks in the main doc, Dec 30). One entry per page, in the order we do them.
# check: python3 -I massif/var_plan.py check <n>   (compares live with the expected result; baseline = before-var-dec30)
import json,sys,subprocess,random
M="Men's"; W="Women's"  # straight apostrophe, as on the 6 pages done Dec 24
REG=['XS Regular','S Regular','M Regular','L Regular','XL Regular','2XL Regular','3XL Regular']
SRL=[f'{s} {l}' for l in ('Short','Regular','Long') for s in ('XS','S','M','L','XL','2XL','3XL')]
OCP='OCP [restricted to US military]'
P=[
 dict(n=1,name='Cool Knit Crew',h='massif-msrt00010-flame-resistant-cool-knit-long-sleeve-t-shirt',fit=True,
      add=[dict(Color='Black',sizes=REG,sku='M304720',price='108.10',cmp='117.46',lb=2)]),
 dict(n=2,name='Cool Knit Bottom',h='massif-mpnt00009-flame-resistant-cool-knit-thermal-drawers',fit=True,
      add=[dict(Color='Black',sizes=REG,sku='M304722',price='96.10',cmp='104.48',lb=2)]),
 dict(n=3,name='HotJohns Crew',h='massif-msrt00003-flame-resistant-hotjohns-thermal-crew-shirt',fit=True,
      add=[dict(Color='Black',sizes=REG,sku='M304723',price='131.40',cmp='142.81',lb=2)]),
 dict(n=4,name='HotJohns Bottom',h='massif-mpnt00005-flame-resistant-hotjohns-thermal-drawers',fit=True,
      add=[dict(Color='Black',sizes=REG,sku='M304724',price='129.60',cmp='140.85',lb=2)]),
 dict(n=5,name='Flamestretch Pant',h='massif-mpnt00004-flame-resistant-flamestretch-pants',fit=True,weight=2,
      add=[dict(Color='Black',sizes=REG,sku='M304726',price='249.90',cmp='271.65',lb=2),
           dict(Color='Tan 499',sizes=REG,sku='M304726',price='249.90',cmp='271.65',lb=2)]),
 dict(n=6,name='Flight Jacket NAVAIR',h='massif-mjkt00062-2-piece-flight-suit-jacket-v2-navair-fr',fit=True,
      rename={'Color':{'Sage Green - MJKT00062S-SAGRNV2':'Sage Green','NV Tan - MJKT00062N-NVTANV2':'NAVAIR Tan'}},
      add=[dict(Color='Sage Green',sizes=SRL,sku='M304756',price='362.30',cmp='393.75',lb=2),
           dict(Color='NAVAIR Tan',sizes=SRL,sku='M304756',price='362.30',cmp='393.75',lb=2)]),
 dict(n=7,name='Flight Jacket Military',h='massif-mjkt00076-2-piece-flight-suit-jacket-v3-military-fr',fit=True,
      rename={'Color':{'OCP - MJKT00076O-OCPV3 (restricted to US Military)':OCP}},
      add=[dict(Color=OCP,sizes=SRL,sku='M304755',price='362.30',cmp='393.75',lb=2)]),
 dict(n=8,name='Elements Pant CWAS',h='massif-mpnt00078-flame-resistant-cwas-elements-pants',fit=True,
      add=[dict(Fit=M,Color='Tan',sizes=SRL,sku='M304714',price='674.20',cmp='732.85',lb=2),
           dict(Color=OCP,sizes=SRL,sku='M304714',price='674.20',cmp='732.85',lb=2),
           dict(Color='Sage Green',sizes=SRL,sku='M304714',price='674.20',cmp='732.85',lb=2)]),
 dict(n=9,name='Elements Jacket NAVAIR merge',h='massif-mjkt00005-flame-resistant-elements-jacket-navair-w-battleshield-x',newh='massif-elements-jacket-navair-fr',
      rename={'Color':{'Sage Green - MJKT00005S-BSXSG':'Sage Green'}},
      add=[dict(Fit=None,Color='Coyote Tan',sizes=REG,sku='M304030',price='641.40',cmp='697.18',lb=2)]),
 dict(n=10,name='Non-FR Combat Shirt',h='massif-mcms00078-non-fr-quarter-zip-combat-shirt',rename={'Color':{'OCP - MCMS00078O-OCP':OCP}}),
 dict(n=11,name='Elements Pant Tactical',h='massif-mpnt00001-flame-resistant-elements-tactical-pants',rename={'Color':{'Black - MPNT00001B-BLACK':'Black'}}),
 dict(n=12,name='Elements Pant NAVAIR',h='massif-mpnt00001-flame-resistant-navair-elements-tactical-pants',
      rename={'Color':{'Coyote Tan - MPNT00001A-ABAFBNAVAIR':'Coyote Tan','Sage Green - MPNT00001S-BSXSG':'Sage Green'}}),
 dict(n=13,name='Elements Lightweight Jacket',h='massif-mjkt00084-elements-lightweight-jacket-fr',rename={'Color':{'OCP MJKT00084O-OCP [restricted to US military]':OCP}}),
 dict(n=14,name='Elements Jacket First Responder',h='massif-mjkt00090-elements-jacket-first-responder-with-battleshield-x-softshell-fr',rename={'Color':{'Navy - MJKT00090NV-NAVY':'Navy'}}),
 dict(n=15,name='Elements Bib',h='massif-mopc00002-flame-resistant-elements-bib-overalls',rename={'Color':{'Black - MOPC00002B-BLACK':'Black'}}),
 dict(n=16,name='Elements Bib Military',h='massif-mopc00013-elements-bib-overalls-military-fr',rename={'Color':{'OCP (restricted to Military customers)':OCP}}),
 dict(n=17,name='PCU Level 2 Pullover',h='massif-msrt00025-pcu-level-2-quarter-zip-shirt-non-fr',weight=2,rename={'Color':{'Tan 499 - MSRT00025T-TN499':'Tan 499'}}),
 dict(n=18,name='PCU Level 2 Pant',h='massif-mpnt00030-pcu-level-2-pants-non-fr',weight=3),
 dict(n=19,name='Flamestretch Sock System',h='massif-msox00001-flame-resistant-flamestretch-sock-system',weight=1),
 dict(n=20,name='Breeze Boxer Briefs',h='massif-mund00001-flame-resistant-breeze-boxer-briefs',weight=1),
]
GR=453.59237
def live(h):
    for _ in range(4):
        out=subprocess.run(['curl','-s','-A','Mozilla/5.0',f'https://www.anchortex.com/products/{h}.json?x={random.random()}'],capture_output=True,text=True).stdout
        try: return json.loads(out)['product']
        except Exception: pass
    raise SystemExit('could not load '+h)
def expected(e):
    b=json.load(open(f"baselines/massif/{e['h']}.before-var-dec30.json"))['product']
    names=[o['name'] for o in b['options']]+(['Fit'] if e.get('fit') else [])
    ren=e.get('rename',{}); X=[]
    for v in b['variants']:
        o={n:v[f'option{i+1}'] for i,n in enumerate([o['name'] for o in b['options']])}
        for k,m in ren.items(): o[k]=m.get(o[k],o[k])
        if e.get('fit'): o['Fit']=M
        lb=e.get('weight') or round(v['grams']/GR,2)
        X.append(dict(opt=o,sku=v['sku'],price=v['price'],cmp=v['compare_at_price'],lb=lb,id=v['id']))
    for a in e.get('add',[]):
        for s in a['sizes']:
            o={'Size':s,'Color':a['Color']}
            if e.get('fit'): o['Fit']=a.get('Fit') or W
            X.append(dict(opt=o,sku=a['sku'],price=a['price'],cmp=a['cmp'],lb=a['lb'],id=None))
    return names,X
def check(n):
    e=[x for x in P if x['n']==n][0]; names,X=expected(e)
    p=live(e.get('newh') or e['h']); bad=[]
    ln=[o['name'] for o in p['options']]
    if ln!=names: bad.append(f'options {ln} (want {names})')
    L={}
    for v in p['variants']:
        o=tuple(sorted({nm:v[f'option{i+1}'] for i,nm in enumerate(ln)}.items())); L[o]=v
    want={tuple(sorted(x['opt'].items())):x for x in X}
    for k,x in want.items():
        v=L.get(k)
        if not v: bad.append('MISSING '+' / '.join(dict(k).values())); continue
        lb=round(v['grams']/GR,2)
        for f,a,b in (('sku',v['sku'],x['sku']),('price',v['price'],x['price']),('compare-at',v['compare_at_price'],x['cmp'])):
            if a!=b: bad.append(f"{' / '.join(dict(k).values())}: {f} {a} (want {b})")
        if abs(lb-x['lb'])>0.02: bad.append(f"{' / '.join(dict(k).values())}: weight {lb} (want {x['lb']})")
        if x['id'] and v['id']!=x['id']: bad.append(f"{' / '.join(dict(k).values())}: variant id changed (re-created?)")
    for k in L:
        if k not in want: bad.append('EXTRA '+' / '.join(dict(k).values()))
    b=json.load(open(f"baselines/massif/{e['h']}.before-var-dec30.json"))['product']
    for k in ('title','body_html','tags','vendor','product_type'):
        if b[k]!=p[k]: bad.append(f'{k} changed (should not)')
    if p['handle']!=(e.get('newh') or e['h']): bad.append('handle '+p['handle'])
    if [i['src'].split('?')[0] for i in b['images']]!=[i['src'].split('?')[0] for i in p['images']]: bad.append(f"images changed ({len(b['images'])} -> {len(p['images'])})")
    if not bad: json.dump({'product':p},open(f"baselines/massif/{p['handle']}.after-var-dec30.json",'w'),ensure_ascii=False)
    print(f"{e['name']}: {len(p['variants'])} variants live, {len(X)} expected; options {[(o['name'],len(o['values'])) for o in p['options']]}")
    print('ISSUES:',len(bad)); [print('  ⚠️',b) for b in bad[:40]]
    return p
if __name__=='__main__':
    if sys.argv[1]=='check': check(int(sys.argv[2]))
    if sys.argv[1]=='selftest':
        for e in P:
            names,X=expected(e); print(e['n'],e['name'],names,len(X),'variants expected')
