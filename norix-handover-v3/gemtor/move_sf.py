# Dec 24: Andrew (975 tab) "For all products - move Standard Features section up, between product features and Applications".
# Moves the [H2] Standard Features block (heading + intro + bullets) to just before [H2] Applications, in place (main doc).
import json,sys,os
sys.path.insert(0,'scripts'); import docparas as dp
exec(open('scripts/doc-builder/build3.py').read().split('def build(')[0])
CLEAR='bold,italic,underline,strikethrough,link,foregroundColor,backgroundColor'
src=sys.argv[1]; T=dp.load(src); R=[]
for t in T:
    P=t['paras']; tt=[p['t'] for p in P]
    sf=[j for j,s in enumerate(tt) if s.startswith('[H2] Standard Features')]
    if not sf: continue
    sf=sf[0]; ap=[j for j,s in enumerate(tt) if s.startswith('[H2] Applications')][0]
    j=sf+1; block=[P[sf]]
    while j<len(P) and P[j]['t'].strip() and not P[j]['t'].startswith('[H2]'): block.append(P[j]); j+=1
    for p in block:
        for r in p['runs']: assert dp.mark(r)=='',(t['title'],p['t'])
    bl=[bool(p['bullet']) for p in block]; assert bl[0]==False and bl[1]==False and all(bl[2:]),(t['title'],bl)
    tid=t['id']
    # 1) delete old block (higher index first)
    R.append({'deleteContentRange':{'range':{'startIndex':block[0]['s'],'endIndex':block[-1]['e'],'tabId':tid}}})
    # 2) insert before Applications heading
    pos=P[ap]['s']; parts=[]
    for p in block:
        md=''.join(('**'+r['t'].rstrip('\n')+'**' if r['bold'] and r['t'].strip() else r['t'].rstrip('\n')) for r in p['runs'])
        parts.append(md)
    txt=''; bolds=[]; starts=[]
    for md in parts:
        t2,b,l=parse(md); starts.append(U16(txt)); bolds+=[(U16(txt)+a,U16(txt)+c) for a,c in b]; txt+=t2+'\n'
    R.append({'insertText':{'text':txt,'location':{'index':pos,'tabId':tid}}})
    n=U16(txt)
    R.append({'updateTextStyle':{'range':{'startIndex':pos,'endIndex':pos+n,'tabId':tid},'textStyle':{},'fields':CLEAR}})
    for a,c in bolds: R.append({'updateTextStyle':{'range':{'startIndex':pos+a,'endIndex':pos+c,'tabId':tid},'textStyle':{'bold':True},'fields':'bold'}})
    R.append({'updateParagraphStyle':{'range':{'startIndex':pos+starts[1],'endIndex':pos+n,'tabId':tid},'paragraphStyle':{'namedStyleType':'NORMAL_TEXT'},'fields':'namedStyleType'}})
    R.append({'createParagraphBullets':{'range':{'startIndex':pos+starts[2],'endIndex':pos+n-1,'tabId':tid},'bulletPreset':'BULLET_DISC_CIRCLE_SQUARE'}})
    print(t['title'][:30],'block',len(block),'paras, insert at',pos,'delete',block[0]['s'],block[-1]['e'])
json.dump(R,open('gemtor/req_sf24.json','w'),ensure_ascii=False); print(len(R),'requests')
