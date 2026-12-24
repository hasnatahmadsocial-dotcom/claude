# Verify Massif copy-doc tabs from the HTML export against the sources (pm.py approach, comp_m.py, pm2.py).
# Checks per paragraph: kind (h1/h2/h3/p/list), text, list nesting level (b2 = 1), numbered vs bullet, bold, links.
# Usage: python3 -I verify2.py doc/<export>.html
import re,html,sys,os,urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__))
sys.argv=[sys.argv[0]]+sys.argv[1:]
EXPORT=sys.argv[1]
g={'__file__':os.path.join(HERE,'pm2.py')}
exec(open(os.path.join(HERE,'pm2.py')).read().split("\nif __name__")[0],g)
c={'__file__':os.path.join(HERE,'comp_m.py')}
exec(open(os.path.join(HERE,'comp_m.py')).read().split("\nif __name__")[0],c)
EXPECT=[g['APPROACH'],c['COMP'],c['QUEST']]+[it for d,it in g['PAGES2']]
h=open(os.path.join(HERE,EXPORT) if not os.path.isabs(EXPORT) else EXPORT).read()
css=re.search(r'<style[^>]*>(.*?)</style>',h,re.S).group(1)
boldcls=set(re.findall(r'\.(c\d+)\{[^}]*font-weight:700',css))
body=h[h.index('<body'):]
seq=[];stack=[]
for m in re.finditer(r'<(ol|ul)\b([^>]*)>|</(ol|ul)>|<(p|h1|h2|h3|li)\b([^>]*)>(.*?)</\4>',body,re.S):
    if m.group(1):
        cls=re.search(r'class="([^"]*)"',m.group(2)); cls=cls.group(1) if cls else ''
        lv=re.search(r'lst-kix_\w+-(\d)',cls); stack.append((m.group(1),int(lv.group(1)) if lv else 0)); continue
    if m.group(3): stack and stack.pop(); continue
    tag,inner=m.group(4),m.group(6)
    bolds=''
    for s in re.finditer(r'<span(?: class="([^"]*)")?[^>]*>(.*?)</span>',inner,re.S):
        t=html.unescape(re.sub('<[^>]+>','',s.group(2))).replace('\xa0',' ')
        bolds+=('**'+t+'**') if (set((s.group(1) or '').split())&boldcls and t.strip()) else t
    bolds=bolds.replace('****','')
    if not any(set(x.split())&boldcls for x in re.findall(r'class="([^"]*)"',inner)): bolds=None
    links=[]
    for a in re.finditer(r'<a [^>]*href="([^"]*)"',inner):
        u=html.unescape(a.group(1))
        if 'google.com/url' in u: u=urllib.parse.parse_qs(urllib.parse.urlparse(u).query)['q'][0]
        links.append(u)
    txt=html.unescape(re.sub('<[^>]+>','',inner)).replace('\xa0',' ')
    lt,lv=(stack[-1] if (tag=='li' and stack) else (None,None))
    seq.append((tag,txt,txt if bolds is None else bolds,links,lt,lv))
secs=[];cur=None
for s in seq:
    if s[0]=='h1': cur=[s];secs.append(cur)
    elif cur is not None: cur.append(s)
# drop trailing empty paragraphs
for s in secs:
    while s and s[-1][0]=='p' and not s[-1][1].strip(): s.pop()
print('sections in doc',len(secs),'| expected',len(EXPECT))
parse=g['parse'] if 'parse' in g else None
exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read())
total=0;allok=True
for want in EXPECT:
    t0=parse(want[0][1])[0]
    got=next((s for s in secs if s[0][1]==t0),None)
    if got is None: print('MISSING',t0);allok=False;continue
    errs=[]
    if len(got)!=len(want): errs.append(f'COUNT {len(got)} vs {len(want)}')
    for (k,md),(tag,txt,bolds,links,lt,lv) in zip(want,got):
        plain,b,l=parse(md)
        if txt!=plain: errs.append('TEXT: '+plain[:50]+' || '+txt[:50])
        exp_tag={'h1':'h1','h2':'h2','h3':'h3','p':'p'}.get(k,'li')
        if tag!=exp_tag: errs.append(f'TAG {tag} vs {exp_tag}: '+plain[:40])
        if k in('b1','b2','n1'):
            if (lt=='ol')!=(k=='n1'): errs.append('LISTTYPE '+str(lt)+': '+plain[:40])
            if lv!=(1 if k=='b2' else 0): errs.append(f'LEVEL {lv}: '+plain[:40])
        if bolds!=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',md): errs.append('BOLD: '+plain[:40])
        if sorted(set(links))!=sorted(set(re.findall(r'\]\(([^)]+)\)',md))): errs.append('LINK: '+plain[:40])
    total+=len(got)
    print(f'{t0[:70]:72} {len(got):3}/{len(want):3}','OK' if not errs else errs[:5])
    allok&=not errs
print('TOTAL',total,'ALL OK' if allok else 'PROBLEMS')
