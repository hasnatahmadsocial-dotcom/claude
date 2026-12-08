# Prepare next page: confirm live = saved copy, show diff, print self-check facts + HTML.
# usage (from anc_add): python3 -I nxt.py <CODE>
import json,sys,re,difflib,subprocess,random
sys.path.insert(0,'.')
from lib import *
code=sys.argv[1]
L=json.load(open('out/log.json')); t,v=[(t,v) for t,v in L.items() if v['code']==code][0]
h=v['handle']
o=subprocess.run(['curl','-s',f'https://www.americandetentionsupplies.com/products/{h}.json?x={random.randint(1,99999)}'],capture_output=True,text=True).stdout
now=json.loads(o)['product']; bef=json.load(open(f'ads/{h}.json'))['product']; out=open(f'out/{code}.html').read()
print('TAB',t,'| id',v['id'],'| title',now['title'])
print('live same as saved copy:',now['body_html']==bef['body_html'])
for x in v['log']: print('LOG',x)
for l in difflib.unified_diff(bef['body_html'].split('\n'),out.split('\n'),lineterm='',n=0):
    if not l.startswith(('---','+++','@@')): print('DIFF',l[:200])
f=feat_ul(out); ul=out[f[0]:f[1]]; tl=top_lis(ul)
print('first list bullets:',len(tl),'| last:',T(ul[tl[-1][0]:tl[-1][1]])[:70])
for k in ('Available Models and Options','Installation and Options'):
    i=out.find(k)
    if i>=0: print(k,'bullets:',out[i:out.find('</ul>',i)].count('<li>'))
print('FIRST:',T(out)[:70]); print('LAST:',T(out)[-60:])
