# Apply v4 Applications wording to every product tab (Zeemal Dec 4: "update each doc with new strategy as Andrew flagged").
# python3 -I upd_v4.py <docjson> <out.json>
import json,sys
exec(open('shared_v3.py').read()); V3=APPS
exec(open('shared.py').read()); V4=APPS
d=json.load(open(sys.argv[1]))['content']; tabs=[]
def walk(ts):
    for t in ts: tabs.append(t); walk(t.get('childTabs',[]))
walk(d['tabs'])
SKIP=('Applications by Product Group',)
PAIRS=[(V3[k][1],V4[k][1]) for k in V3 if V3[k][1]!=V4[k][1]]
PAIRS.append((V3['cell'][1].replace('secure, and','secure,and'),V4['cell'][1]))  # main doc 7610 typo
PAIRS.append(('Keywords used: jails, prisons, detention centers, correctional facilities, and institutional furniture used in correctional and detention environments.','Keywords used: jails, prisons, detention centers, and correctional facilities.'))
dels=[]; rep={}
for t in tabs:
    ti=t['tabProperties']['title']; tid=t['tabProperties']['tabId']
    if ti.startswith(SKIP): continue
    full=''
    for e in t['documentTab']['body']['content']:
        if 'paragraph' not in e: continue
        p=e['paragraph']; s=''.join(r.get('textRun',{}).get('content','') for r in p['elements']); full+=s
        if s=='Intake, booking, and holding areas\n' and 'bullet' in p and not any(r.get('textRun',{}).get('textStyle',{}).get('strikethrough') for r in p['elements']):
            dels.append((tid,ti,e['startIndex'],e['endIndex']))
    for a,b in PAIRS:
        if a in full: rep.setdefault(a,[]).append(tid)
R=[{'deleteContentRange':{'range':{'startIndex':s,'endIndex':en,'tabId':tid}}} for tid,ti,s,en in dels]
for a,b in PAIRS:
    if a in rep: R.append({'replaceAllText':{'containsText':{'text':a,'matchCase':True},'replaceText':b,'tabsCriteria':{'tabIds':rep[a]}}})
json.dump(R,open(sys.argv[2],'w'),ensure_ascii=False)
print('deletes',len(dels),[x[1][:10] for x in dels]); print({a[:50]:len(v) for a,v in rep.items()}); print('req',len(R))
