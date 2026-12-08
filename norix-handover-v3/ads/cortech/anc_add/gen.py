"""Item 4 option 2: build new ADS body = live ADS body + ANC models/install blocks (before <h2>Applications</h2>),
remove ADS bullets that repeat the model list, add missing warranty / 7201 ligature bullet, hardware rule."""
import json,re,sys
sys.path.insert(0,'.')
from lib import *
ROWS={r[3]:r[2] for r in json.load(open('../final/rows.json'))}
CMP=json.load(open('cmp.json'))
NOTE={}
# rm: top-level feature-li indices to remove (a directly following sibling <ul> goes with it)
# add: plain ADS-style bullets appended to the feature list; repl: {idx:[new li texts]}
# tw: (old,new) text fixes inside the ANC block (hardware rule / keep ADS facts)
S={
'96484 ':dict(rm=[9]),'106484':dict(rm=[9]),'116484':dict(rm=[9]),'146484':dict(rm=[8]),
'6484 -':dict(rm=[7]),'7484 -':dict(rm=[9]),'Structured':dict(rm=[5]),
'X-Series':dict(rm=[3]),
'Steel Leg':dict(rm=[6],ftw=[('30" x 72" rectangle</li>','30" x 72" or 30" x 96" rectangle</li>')]),  # Dec 8 Zeemal: add 30x96 as ANC
'484 -':dict(rm=[4],tw=[(' with hardware of your choice, sold separately',', sold separately. Hardware not included'),
    (' with the optional bolt-down kit and hardware of your choice',' with the optional bolt-down kit. Hardware not included'),
    ('Underside ballast doors for adding sandbags<','Underside ballast doors for adding sandbags; sandbags not included<')]),
'126484':dict(rm=[7],tw=[('Underside ballast doors for adding sandbags, 56 lbs<','Underside ballast doors for adding sandbags, 56 lbs; sandbags sold separately<')]),
'7701 ':dict(rm=[9],add=['Lifetime warranty against manufacturing defects']),
'7501 ':dict(rm=[8]),'7602 ':dict(rm=[9]),
'7201 ':dict(add=['Ligature resistant design'],tw=[(' through concealed pilot holes with hardware of your choice; drill floor holes at least 2” deep; see Cortech instructions',' through concealed pilot holes; drill floor holes at least 2” deep; see Cortech instructions. Hardware not included')]),
'7600 ':dict(rm=[3],add=['Lifetime warranty against manufacturing defects']),
'7300 ':dict(repl={12:['Door hinges with molded plastic interior hinging system. NO METAL HINGES','Integrated Master Lock grants predetermined combinations to each individual user for increased privacy; however, keys with the ability to override these combinations can be provided upon request']},
    add=['Lifetime warranty against manufacturing defects']),
'7607 ':dict(rm=[7]),
'7901 ':dict(tw=[('see Cortech instructions</li>\n<li>\n<strong>Hardware:</strong> Not included; use hardware of your choice</li>','see Cortech instructions. Hardware not included</li>')]),
'Barracuda Box -':dict(rm=[8]),'Barracuda Box Lid':dict(rm=[6]),
'Master Box -':dict(rm=[11]),'Master Box Lid':dict(rm=[2],add=['10-year warranty']),
'2000 -':dict(rm=[5]),'2000F':dict(rm=[6]),'2000CL ':dict(rm=[2]),'2000CLF':dict(rm=[2]),
'3000 ':dict(rm=[7],add=['5-year factory warranty']),'3000L':dict(rm=[2]),
'BMX5':dict(rm=[12],add=['3-year factory warranty']),'HM / HMP':dict(rm=[4]),
'C1716':dict(rm=[3],add=['3-year factory warranty']),'C1717':dict(rm=[3],add=['3-year factory warranty']),
'C1720':dict(rm=[3],add=['3-year factory warranty']),
'Meal Tray':dict(add=['5-year warranty against workmanship and material defects']),
'710 ':dict(rm=[2],add=['Lifetime warranty against manufacturing defects']),
'Kangaroo Cart Lid':dict(rm=[1]),'Kangaroo Cart':dict(rm=[14]),
'VM1115':dict(rm=[7],add=['Lifetime warranty']),'TP ':dict(rm=[7],add=['10-year factory warranty']),
'CG ':dict(add=['10-year factory warranty']),
# Dec 8: Zeemal "copy as is as in ANC" for the 2 held pages (Cobra full ANC color list; C1719 warranty in a new list as on ANC)
'Cobra Can':dict(repl={9:['Optional Cobra Can dolly, sold separately']},add=['10-year factory warranty']),
'C1719':dict(newul=['3-year factory warranty']),
}
HOLD={}
def spec(tab):
    ks=sorted([k for k in S if tab.startswith(k)],key=len,reverse=True)
    return S[ks[0]] if ks else {}
def anc_block(c):
    i=c.find('<p><strong>Available Models and Options</strong></p>')
    j=c.find('<p><strong>Installation and Options</strong></p>')
    s=min(x for x in (i,j) if x>=0); e=c.find('<h2',s)
    blk=c[s:e]
    blk=re.sub(r'\n[ \t]+<','\n<',blk)
    # only models + install sections (no cleaning)
    parts=re.split(r'(?=<p><strong>)',blk)
    keep=[p for p in parts if p.startswith('<p><strong>Available Models and Options') or p.startswith('<p><strong>Installation and Options')]
    return ''.join(keep)
def build(r):
    sp=spec(r['tab']); a=P('ads/'+r['ads']+'.json')['body_html']; c=P('anc/'+r['anc']+'.json')['body_html']
    log=[]; b=a
    f=feat_ul(b)
    if f and (sp.get('rm') or sp.get('repl') or sp.get('add')):
        ul=b[f[0]:f[1]]; L=top_lis(ul); cut=[]
        for idx in sp.get('rm',[]):
            s,e=L[idx]; m=re.match(r'\s*<ul>.*?</ul>',ul[e:],re.S)
            if m: e+=m.end()
            log.append('REMOVED: '+T(ul[s:e])); cut.append((s,e,''))
        for idx,new in sp.get('repl',{}).items():
            s,e=L[idx]; log.append('REPLACED: '+T(ul[s:e])+'  ->  '+' | '.join(new)); cut.append((s,e,'\n'.join('<li>%s</li>'%x for x in new)))
        for s,e,new in sorted(cut,reverse=True):
            ul=ul[:s]+new+ul[e:]
        ul=re.sub(r'\n{2,}','\n',ul)
        if sp.get('add'):
            ul=ul[:-5].rstrip('\n')+'\n'+''.join('<li>%s</li>\n'%x for x in sp['add'])+'</ul>'
            log+=['ADDED BULLET: '+x for x in sp['add']]
        b=b[:f[0]]+ul+b[f[1]:]
    for o,n in sp.get('ftw',[]):
        assert b.count(o)==1,(r['tab'],o); b=b.replace(o,n); log.append('TEXT FIX: '+T(o)+'  ->  '+T(n))
    blk=anc_block(c)
    if sp.get('newul'):
        assert not f,r['tab']
        blk='<ul>\n'+''.join('<li>%s</li>\n'%x for x in sp['newul'])+'</ul>\n'+blk
        log+=['NEW LIST BULLET: '+x for x in sp['newul']]
    for o,n in sp.get('tw',[]):
        assert blk.count(o)==1,(r['tab'],o); blk=blk.replace(o,n); log.append('TEXT FIX: '+T(o)+'  ->  '+(T(n) or '(removed)'))
    if 'hardware of your choice' in blk: log.append('!! hardware of your choice still in block')
    k=b.find('<h2>Applications</h2>'); assert b.count('<h2>Applications</h2>')==1,r['tab']
    b=b[:k]+blk+b[k:]
    return b,log
OUT={}
for r in CMP:
    if not (r['models_anc'] and not r['models_ads']): continue
    code=ROWS[r['ads']] if r['ads'] in ROWS else None
    if any(r['tab'].startswith(h) for h in HOLD): OUT[r['tab']]={'code':code,'hold':[v for h,v in HOLD.items() if r['tab'].startswith(h)][0]}; continue
    b,log=build(r)
    open('out/%s.html'%code,'w').write(b)
    OUT[r['tab']]={'code':code,'handle':P('ads/'+r['ads']+'.json')['handle'],'id':r['ads_id'],'log':log}  # real handle (Cobra file name differs)
json.dump(OUT,open('out/log.json','w'),indent=1,ensure_ascii=False)
for t,v in OUT.items(): print(v['code'],'|',t[:38],'|',v.get('hold') or ('; '.join(v['log']) or 'add sections only')[:260])
print(len(OUT))
