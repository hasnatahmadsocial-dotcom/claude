# In-place edit engine for Andrew's main docs: keeps his highlights/strikes, adds green " Answer:" notes.
# ops: ('R',tab,match,old,new_md) replace text; ('D',tab,match) delete paragraph;
#      ('I',tab,match_after,new_md[,opts]) insert paragraph after (inherits style/bullet; opts: nobullet, style);
#      ('A',tab,match,answer_md) green answer at paragraph end; ('T',tab,title) rename tab.
import re,sys,os
sys.path.insert(0,os.path.dirname(__file__))
import docparas as dp
exec(open(os.path.join(os.path.dirname(__file__),'doc-builder/build3.py')).read().split('def build(')[0])
GREEN={'color':{'rgbColor':{'red':0.85098039,'green':0.91764706,'blue':0.82745098}}}
CLEAR='bold,italic,underline,strikethrough,link,foregroundColor,backgroundColor'
def find(tab,match):
    c=[p for p in tab['paras'] if match in p['t']]
    assert len(c)==1,(tab['title'],match,len(c)); return c[0]
def styled(tid,s,md,base=None):
    t,b,l=parse(md); R=[]
    if not t: return R,t
    R.append({'insertText':{'text':t,'location':{'index':s,'tabId':tid}}})
    R.append({'updateTextStyle':{'range':{'startIndex':s,'endIndex':s+U16(t),'tabId':tid},'textStyle':base or {},'fields':CLEAR}})
    for a,c in b: R.append({'updateTextStyle':{'range':{'startIndex':s+a,'endIndex':s+c,'tabId':tid},'textStyle':{'bold':True},'fields':'bold'}})
    for a,c,u in l: R.append({'updateTextStyle':{'range':{'startIndex':s+a,'endIndex':s+c,'tabId':tid},'textStyle':{'link':{'url':u},'underline':True,'foregroundColor':LINKC},'fields':'link,underline,foregroundColor'}})
    return R,t
def plan(docjson,ops):
    T={t['id']:t for t in dp.load(docjson)}; groups=[]; tail=[]
    for op in ops:
        k,tid=op[0],op[1]; tab=T[tid]
        if k=='T': tail.append({'updateDocumentTabProperties':{'tabProperties':{'tabId':tid,'title':op[2]},'fields':'title'}}); continue
        p=find(tab,op[2])
        if k=='R':
            old,new=op[3],op[4]; assert p['t'].count(old)==1,(op[2][:30],old)
            s=p['s']+U16(p['t'][:p['t'].index(old)]); e=s+U16(old)
            for r in p['runs']:
                if r['s']<e and r['e']>s: assert dp.mark(r)=='',('touches Andrew mark',old)
            R=[{'deleteContentRange':{'range':{'startIndex':s,'endIndex':e,'tabId':tid}}}]
            R+=styled(tid,s,new)[0]; groups.append(((tid,s),R))
        elif k=='D':
            groups.append(((tid,p['s']),[{'deleteContentRange':{'range':{'startIndex':p['s'],'endIndex':p['e'],'tabId':tid}}}]))
        elif k=='I':
            opts=op[4] if len(op)>4 else {}
            pos=p['e']-1; R=[{'insertText':{'text':'\n','location':{'index':pos,'tabId':tid}}}]
            r2,t=styled(tid,pos+1,op[3]); R+=r2
            if opts.get('nobullet'): R.append({'deleteParagraphBullets':{'range':{'startIndex':pos+1,'endIndex':pos+1+U16(t),'tabId':tid}}})
            if opts.get('style'): R.append({'updateParagraphStyle':{'range':{'startIndex':pos+1,'endIndex':pos+1+U16(t),'tabId':tid},'paragraphStyle':{'namedStyleType':opts['style']},'fields':'namedStyleType'}})
            groups.append(((tid,pos+0.5),R))
        elif k=='A':
            pos=p['e']-1; groups.append(((tid,pos+0.25),styled(tid,pos,' **Answer:** '+op[3],{'backgroundColor':GREEN})[0]))
    groups.sort(key=lambda g:(g[0][0],-g[0][1]))
    poss=[g[0] for g in groups]; assert len(poss)==len(set(poss)),'two ops at one position'
    return [r for _,R in groups for r in R]+tail
