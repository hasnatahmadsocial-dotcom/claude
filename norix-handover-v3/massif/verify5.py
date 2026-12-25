# verify batch-5 tabs (Massif batch 3) against req5_<i>.json (python3 -I verify5.py doc/<snap>.json)
import json,sys
D='/home/user/claude/norix-handover-v3/'
exec(open(D+'scripts/docparas.py').read())
tabs={t['id']:t for t in load(sys.argv[1])}
ids=[l.split()[0] for l in open(D+'massif/ids_m5.txt') if l.strip()]
allok=True
for i,tid in enumerate(ids):
    R=json.load(open(D+f'massif/req5_{i}.json'))
    txt=R[0]['insertText']['text']
    # paragraphs with original index ranges
    paras=[];pos=1
    for line in txt.split('\n')[:-1]:
        paras.append([pos,pos+len(line)+1,line]);pos+=len(line)+1
    def P(ix):
        for k,p in enumerate(paras):
            if p[0]<=ix<p[1]: return k
    style=['NORMAL_TEXT']*len(paras); bul=[None]*len(paras); bold=[set() for _ in paras]; link=[{} for _ in paras]
    for r in R[1:]:
        k=list(r)[0]; v=r[k]; rg=v.get('range')
        if k=='updateParagraphStyle' and rg['endIndex']-rg['startIndex']<200:
            for j in range(P(rg['startIndex']),P(rg['endIndex']-1)+1): style[j]=v['paragraphStyle']['namedStyleType']
        if k=='updateTextStyle' and v['textStyle'].get('bold'):
            j=P(rg['startIndex']); bold[j].add(txt[rg['startIndex']-1:rg['endIndex']-1])
        if k=='updateTextStyle' and 'link' in v['textStyle']:
            j=P(rg['startIndex']); link[j][txt[rg['startIndex']-1:rg['endIndex']-1]]=v['textStyle']['link']['url']
        if k=='createParagraphBullets':
            for j in range(P(rg['startIndex']),P(rg['endIndex']-1)+1): bul[j]=v['bulletPreset']
    got=[p for p in tabs[tid]['paras']]
    while got and got[-1]['t']=='' : got.pop()
    errs=[]
    if len(got)!=len(paras): errs.append(f'para count {len(got)} vs {len(paras)}')
    for j,(p,g) in enumerate(zip(paras,got)):
        et=p[2].lstrip('\t'); lvl=len(p[2])-len(et)
        if g['t']!=et: errs.append(f'{j} text: {g["t"][:60]!r} vs {et[:60]!r}')
        if g['style']!=style[j]: errs.append(f'{j} style {g["style"]} vs {style[j]}')
        if bool(g['bullet'])!=bool(bul[j]): errs.append(f'{j} bullet {bool(g["bullet"])} vs {bul[j]}')
        if g['bullet'] and g['bullet'].get('nestingLevel',0)!=lvl: errs.append(f'{j} nesting {g["bullet"].get("nestingLevel",0)} vs {lvl}')
        gb=set(r['t'].rstrip('\n') for r in g['runs'] if r['bold'] and r['t'].strip())
        if gb!=bold[j]: errs.append(f'{j} bold {gb} vs {bold[j]}')
        gl={r['t']:r['link'] for r in g['runs'] if r['link']}
        if gl!=link[j]: errs.append(f'{j} links {gl} vs {link[j]}')
        if any(r['bg'] or r['strike'] for r in g['runs']): errs.append(f'{j} highlight/strike')
    print(tabs[tid]['title'], 'OK' if not errs else 'ERR', len(got),'paras')
    for e in errs[:10]: print('   ',e)
    allok&=not errs
# older tabs unchanged vs pre-batch snapshot
old={t['id']:t for t in load(D+'massif/doc/copy_dec25_b4.json')}
for tid,t in old.items():
    if tid in ids: continue
    n=tabs.get(tid)
    same=n and [(p['t'],p['style'],bool(p['bullet']),[(r['t'],r['bold'],r['link'],bool(r['bg']),r['strike']) for r in p['runs']]) for p in n['paras']]==[(p['t'],p['style'],bool(p['bullet']),[(r['t'],r['bold'],r['link'],bool(r['bg']),r['strike']) for r in p['runs']]) for p in t['paras']]
    print('old', t['title'], 'unchanged' if same else 'CHANGED'); allok&=bool(same)
print('ALL OK' if allok else 'PROBLEMS', '| tabs now:', len(tabs))
