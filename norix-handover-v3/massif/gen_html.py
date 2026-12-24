# Shopify HTML from a MAIN doc tab (Massif; nested lists for b2 bullets) (Andrew's struck text dropped; his highlight / our green reported and dropped).
# Usage: python3 -I gemtor/gen_html.py <doc.json> <tab title prefix> <out.html>
import sys,re,html,os
sys.path.insert(0,'scripts'); import docparas as dp
F,PRE,OUT=sys.argv[1:4]
tab=[t for t in dp.load(F) if t['title'].startswith(PRE)]; assert len(tab)==1,[t['title'] for t in tab]; tab=tab[0]
P=tab['paras']
def plain(p): return ''.join(r['t'] for r in p['runs'] if not r['strike']).strip()
def field(label):
    c=[p for p in P if plain(p).startswith(label) and not p['bullet']]; assert len(c)==1,(label,len(c))
    p=c[0]; assert not any(dp.mark(r) in ('H','G') for r in p['runs']),('MARK in',label)  # Andrew strikes allowed (dropped by plain)
    return re.sub(r'  +',' ',re.sub(r'^'+re.escape(label)+r'(\s*\(\d+ characters\))?:\s*','',plain(p)))
coll=tab['title'].startswith('Collection')
H1=field('H1 (collection title)' if coll else 'H1'); SUB='' if coll else field('Subtitle')
MT=field('Meta title'); MD=field('Meta description')
st=[i for i,p in enumerate(P) if plain(p).startswith('Headings marked [H2]')][0]+1
en=[i for i,p in enumerate(P) if plain(p)=='Meta Title and Description'][0]
def inl(p):
    out=''; flags=[]
    for r in p['runs']:
        m=dp.mark(r); t=r['t'].replace('\n','')
        if not t: continue
        if m=='S': continue
        if m in ('H','G'):
            if t.strip(): flags.append(f'[{m}:{t.strip()}]')
            continue
        s=html.escape(t,quote=False)
        if r['link']: s=f'<a href="{r["link"]}">{s}</a>'
        if r['bold']: s=f'<strong>{s}</strong>'
        out+=s
    out=out.replace('</strong><strong>','')
    out=re.sub(r'(<strong>[^<]*?) </strong>',r'\1</strong> ',out)
    return re.sub(r'\s+$','',re.sub(r'^\s+','',out)),flags
items=[];FL=[]
for p in P[st:en]:
    s,f=inl(p)
    if f: FL.append((plain(p)[:90],f))
    if not s: continue
    if p['bullet']: items.append(('li',p['bullet'].get('nestingLevel',0),s))
    elif (p['style'] or '').startswith('HEADING'): items.append(('h2',0,s.replace('[H2] ','').replace('<strong>','').replace('</strong>','')))
    else: items.append(('p',0,s))
out=[];i=0
while i<len(items):
    k,l,s=items[i]
    if k!='li': out.append(f'<{k}>{s}</{k}>'); i+=1; continue
    out.append('<ul>')
    while i<len(items) and items[i][0]=='li':
        s=items[i][2]; i+=1
        if i<len(items) and items[i][0]=='li' and items[i][1]>0:
            out.append(f'  <li>{s}'); out.append('    <ul>')
            while i<len(items) and items[i][0]=='li' and items[i][1]>0:
                out.append(f'      <li>{items[i][2]}</li>'); i+=1
            out.append('    </ul>'); out.append('  </li>')
        else: out.append(f'  <li>{s}</li>')
    out.append('</ul>')
h='\n'.join(out)+'\n'
h=re.sub(r'(?<=\S)  +(?=\S)',' ',h)  # Andrew strikes leave double spaces
open(OUT,'w').write(h)
print(h)
print('H1:',H1); print('SUB:',SUB); print('MT:',len(MT),MT); print('MD:',len(MD),MD)
txt=re.sub(r'\n *','\n',re.sub(r'<[^>]+>','',h))
print('CHECK em dash:','—' in h+H1+SUB+MT+MD,'| double space:','  ' in txt,'| nested bullets:',any(x[1] for x in items if x[0]=='li'),'| links:',re.findall(r'href="([^"]+)"',h))
for a,b in FL: print('FLAG (dropped):',a,'=>',b)
