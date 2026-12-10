# Shopify description HTML from pfc.py (Andrew's marks applied). Usage: python3 -I gen_fc_html.py <0|1|2|3> <out.html>
import re,html,sys,os
OUT=os.path.abspath(sys.argv[2]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
g={'__file__':os.path.abspath('pfc.py')}; exec(open('pfc.py',encoding='utf-8').read().split("def norm(")[0],g)
i=int(sys.argv[1]); d,c=g['PAGES'][i]
def inl(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
    return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
# description part only: from after the "Headings marked" line to "Meta Title and Description"
st=[k for k,(t,x) in enumerate(c) if x.startswith('Headings marked [H2]')][0]+1
en=[k for k,(t,x) in enumerate(c) if t=='h2' and x=='Meta Title and Description'][0]
body=c[st:en]; out=[]; j=0
while j<len(body):
    t,x=body[j]
    if t in('b1',):
        out.append('<ul>')
        while j<len(body) and body[j][0]=='b1': out.append(f'  <li>{inl(body[j][1])}</li>'); j+=1
        out.append('</ul>'); continue
    if t=='h3': out.append(f'<h2>{inl(x.replace("[H2] ",""))}</h2>')
    else: out.append(f'<p>{inl(x)}</p>')
    j+=1
h='\n'.join(out)+'\n'
open(OUT,"w",encoding="utf-8").write(h)
print(h)
print('H1:',d['h1']); print('SUB:',d.get('sub','')); print('MT:',len(d['mt']),d['mt']); print('MD:',len(d['md']),d['md'])
print('CHECK em dash:','—' in h,'| double space:','  ' in re.sub(r'\n  <li>','',h),'| links:',re.findall(r'href="([^"]+)"',h))
