# Check the 5 merged FC tabs in an HTML export of a doc (e.g. the read-only MAIN doc) against PAGES3.
# usage: python3 -I verify_fc3_html.py doc/<export>.html
import re,sys,html as H
from html.parser import HTMLParser
from urllib.parse import urlparse,parse_qs
exec(open('../scripts/doc-builder/build3.py').read())
__file__='pfc3.py'; exec(open('pfc3.py').read().rsplit('\nif __name__',1)[0])
src=open(sys.argv[1],encoding='utf-8').read()
css=re.search(r'<style[^>]*>(.*?)</style>',src,re.S).group(1)
rules=re.findall(r'\.(c\d+)\{([^}]*)\}',css)
BOLD={c for c,b in rules if 'font-weight:700' in b}
HL={c for c,b in rules if re.search(r'background-color:#(?!ffffff)[0-9a-f]{6}',b,re.I)}
ST={c for c,b in rules if 'line-through' in b}
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.cur=None; s.spans=[]; s.lvl=None; s.list=None; s.href=None
    def handle_starttag(s,t,a):
        a=dict(a); cl=(a.get('class') or '').split()
        if t in('ul','ol'):
            m=[c for c in cl if c.startswith('lst-kix_')]
            s.lvl=int(m[0].rsplit('-',1)[1]) if m else 0; s.list=t
        if t in('h1','h2','h3','p','li'):
            s.cur={'t':t,'runs':[],'lvl':s.lvl if t=='li' else None,'list':s.list if t=='li' else None,'links':[]}; s.spans=[]
        if t=='span' and s.cur is not None: s.spans.append(set(cl))
        if t=='a' and s.cur is not None and a.get('href'):
            u=a['href']
            if 'google.com/url' in u: u=parse_qs(urlparse(u).query).get('q',[u])[0]
            s.cur['links'].append(u)
    def handle_endtag(s,t):
        if t=='span' and s.spans: s.spans.pop()
        if t in('h1','h2','h3','p','li') and s.cur: s.out.append(s.cur); s.cur=None
    def handle_data(s,d):
        if s.cur is None: return
        c=set().union(*s.spans) if s.spans else set()
        s.cur['runs'].append((bool(c&BOLD),bool(c&HL),bool(c&ST),d.replace('\xa0',' ')))
p=P(); p.feed(src[src.find('<body'):])
paras=[x for x in p.out if not (x['t'] in('p',) and ''.join(r[3] for r in x['runs']).strip()=='' )]
# split into H1 sections
secs=[]
for x in paras:
    if x['t']=='h1': secs.append([x])
    elif secs: secs[-1].append(x)
def txt(x): return ''.join(r[3] for r in x['runs'])
def boldmd(x):
    o=''
    for b,_,_,d in x['runs']: o+=('**'+d+'**') if b and d else d
    return o.replace('****','')
sty={'h1':'h1','h2':'h2','h3':'h3'}
for d,want in PAGES3:
    wplain=parse(want[0][1])[0]
    sec=[s for s in secs if txt(s[0]).strip()==wplain.strip()]
    if not sec: print('MISSING tab:',wplain[:60]); continue
    got=sec[-1]; errs=[]
    if len(sec)>1: errs.append(f'H1 found {len(sec)} times')
    if len(got)!=len(want): errs.append(f'COUNT {len(got)} vs {len(want)}')
    marks=[txt(x)[:50] for x in got if any(r[1] or r[2] for r in x['runs'])]
    if marks: errs.append('ANDREW MARKS (HL/STRIKE): '+' | '.join(marks))
    for (k,md),x in zip(want,got):
        plain,b,l=parse(md)
        if txt(x)!=plain: errs.append('TEXT: '+plain[:60]+' || '+txt(x)[:60])
        et={'h1':'h1','h2':'h2','h3':'h3','b1':'li','b2':'li','n1':'li'}.get(k,'p')
        if x['t']!=et: errs.append(f'STYLE {x["t"]} vs {et}: '+plain[:40])
        if k in('b1','b2','n1'):
            el={'b1':0,'n1':0,'b2':1}[k]; lt='ol' if k=='n1' else 'ul'
            if x['lvl']!=el or x['list']!=lt: errs.append(f'BULLET {x["list"]}{x["lvl"]} vs {lt}{el}: '+plain[:40])
        if boldmd(x)!=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',md): errs.append('BOLD: '+plain[:40]+' || '+boldmd(x)[:60])
        if sorted(set(x['links']))!=sorted(set(re.findall(r'\]\(([^)]+)\)',md))): errs.append('LINK: '+plain[:40])
    print(wplain[:45],'|',len(got),'paras |','OK' if not errs else '\n   '+'\n   '.join(errs[:12]))
