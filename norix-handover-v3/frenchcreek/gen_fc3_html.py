# Shopify description HTML for the 5 MERGED French Creek pages (pfc3.py = main FC doc text, verified Dec 16).
# Usage: python3 -I gen_fc3_html.py <0 MW|1 R50|2 S50-7|3 R50-TP7|4 S50-M7|tp9|wl> <out.html>  (tp9/wl = single pages from pfc2.py)
# b1 followed by b2 -> nested <ul> inside the b1 <li>.
import re,html,sys,os
OUT=os.path.abspath(sys.argv[2]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
g={'__file__':os.path.abspath('pfc3.py'),'__name__':'gen'}; exec(open('pfc3.py',encoding='utf-8').read(),g)
a=sys.argv[1]
d,c=g['PAGES3'][int(a)] if a.isdigit() else [x for x in g['PAGES2'] if x[0]['key']==a][0]
def inl(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
    return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
st=[k for k,(t,x) in enumerate(c) if x.startswith('Headings marked [H2]')][0]+1
en=[k for k,(t,x) in enumerate(c) if t=='h2' and x=='Meta Title and Description'][0]
body=c[st:en]; out=[]; j=0
while j<len(body):
    t,x=body[j]
    if t=='b1':
        out.append('<ul>')
        while j<len(body) and body[j][0]=='b1':
            li=f'  <li>{inl(body[j][1])}'; j+=1
            if j<len(body) and body[j][0]=='b2':
                out.append(li); out.append('    <ul>')
                while j<len(body) and body[j][0]=='b2': out.append(f'      <li>{inl(body[j][1])}</li>'); j+=1
                out.append('    </ul>'); out.append('  </li>')
            else: out.append(li+'</li>')
        out.append('</ul>'); continue
    if t=='b2': raise SystemExit('b2 without b1')
    if t=='h3': out.append(f'<h2>{inl(x.replace("[H2] ",""))}</h2>')
    else: out.append(f'<p>{inl(x)}</p>')
    j+=1
h='\n'.join(out)+'\n'
open(OUT,'w',encoding='utf-8').write(h)
print(h)
print('H1:',d['h1']); print('SUB:',d.get('sub','')); print('MT:',len(d['mt']),d['mt']); print('MD:',len(d['md']),d['md'])
print('CHECK em dash:','—' in h,'| double space:','  ' in re.sub(r'\n *<','',h),'| links:',re.findall(r'href="([^"]+)"',h))
