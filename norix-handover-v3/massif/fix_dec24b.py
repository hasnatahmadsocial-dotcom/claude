# Batch 2: OCP FAQ on Pant Partial/Full, AQZ, CWAS, Gloves + 2 pant bullets after Andrew's options. Raw multi-paragraph inserts.
import sys,json; sys.path.insert(0,'scripts'); import docparas as dp
from docedit import U16,CLEAR
T={t['id']:t for t in dp.load(sys.argv[1])}
Q='How do I verify that I am active duty U.S. military?'
A='Use your military email address when you check out, or send us an email from your military email address. You can also email us a copy of your current military ID card.'
def find(tid,start,exact=False):
    c=[p for p in T[tid]['paras'] if (p['t'].strip()==start if exact else p['t'].startswith(start))]; assert len(c)==1,(tid,start,len(c)); return c[0]
def ins(tid,after,lines):  # lines: [(text, kind)] kind: h|q|a|b
    p=after; pos=p['e']-1; txt=''.join('\n'+t for t,_ in lines)
    R=[{'insertText':{'text':txt,'location':{'index':pos,'tabId':tid}}},
       {'updateTextStyle':{'range':{'startIndex':pos+1,'endIndex':pos+U16(txt),'tabId':tid},'textStyle':{},'fields':CLEAR}}]
    s=pos+1
    for t,k in lines:
        e=s+U16(t)
        if k=='h': R.append({'updateParagraphStyle':{'range':{'startIndex':s,'endIndex':e,'tabId':tid},'paragraphStyle':{'namedStyleType':'HEADING_3'},'fields':'namedStyleType'}})
        if k=='q': R.append({'updateTextStyle':{'range':{'startIndex':s,'endIndex':e,'tabId':tid},'textStyle':{'bold':True},'fields':'bold'}})
        s=e+1
    return (tid,pos),R
G=[]
FAQ=[('[H2] Frequently Asked Questions','h'),(Q,'q'),(A,'a')]
for tid in ['t.pzbfhp85pv86','t.6gl345gezis0','t.mj114h25lg05','t.4rr467w9qhkp']:
    ps=T[tid]['paras']; i=[k for k,p in enumerate(ps) if p['t'].strip()=='[H2] Applications']; assert len(i)==1; ap=ps[i[0]+1]
    assert ps[i[0]+2]['t'].strip()=='[H2] About Massif'; G.append(ins(tid,ap,FAQ))
G.append(ins('t.gtdnltgi0o2s',find('t.gtdnltgi0o2s','The U.S. Military restricts the OCP pattern to active duty U.S. military personnel.',True),[(Q,'q'),(A,'a')]))
G.append(ins('t.pzbfhp85pv86',find('t.pzbfhp85pv86','Men’s fit available in Version 3'),
   [('Available in men’s fit (Version 3: Sage Green, NAVAIR Tan; Version 2: OCP) and women’s fit (Version 2)','b'),
    ('Version 2 also has a bias-cut gusset for maximum range of motion and articulated knees','b')]))
G.sort(key=lambda g:(g[0][0],-g[0][1]))
R=[r for _,x in G for r in x]; json.dump(R,open('massif/req_fix24b.json','w'),ensure_ascii=False); print(len(R)); print(json.dumps(R,ensure_ascii=False))
