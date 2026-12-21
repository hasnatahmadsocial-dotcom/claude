# Shopify description HTML for Schaefer / Master pages (sources ps.py-ps4.py, = main doc after Andrew's marks).
# Usage: python3 -I gen_sch_html.py <key> <out.html>      keys: vk36 vkm36 vk8 vk12 vk20 vk24 vkc36 vkwo36 vkm24 vkm42 cfo
#        tw 363 swds24 swds30 hl pfr pvm waycool master 36df twprb
# Body = from "Headings marked [H2]..." to "Meta Title and Description" (same as gen_fc3_html.py).
# Spec sheets: the tab notes say the page keeps its working spec sheet links, so a last "Spec Sheet(s):" bullet is added
# to the first bullet list with the Shopify-hosted (cdn.shopify.com) sheets from the tab header.
import re,html,sys,os
OUT=os.path.abspath(sys.argv[2]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
g={'__file__':os.path.abspath('ps4.py'),'__name__':'gen'}; exec(open('ps4.py',encoding='utf-8').read().rsplit("\nif __name__",1)[0],g)
ALL=g['PAGES']+g['PAGES2']+g['PAGES3']+g['PAGES4']
hits=[(d,c) for d,c in ALL if d.get('key')==sys.argv[1]]
if not hits: raise SystemExit('no key '+sys.argv[1])
d,c=hits[-1]   # last definition wins (ps3/ps4 replace older ones)
def inl(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
    return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
specs=d.get('src') if isinstance(d.get('src',[None])[0],tuple) else d.get('specs',[])
specs=[(n,u) for n,u in (specs or []) if u and 'cdn.shopify.com' in u]
st=[k for k,(t,x) in enumerate(c) if x.startswith('Headings marked [H2]')][0]+1
en=[k for k,(t,x) in enumerate(c) if t=='h2' and x=='Meta Title and Description'][0]
body=c[st:en]; out=[]; j=0; first=True
while j<len(body):
    t,x=body[j]
    if t=='b1':
        out.append('<ul>')
        while j<len(body) and body[j][0]=='b1': out.append(f'  <li>{inl(body[j][1])}</li>'); j+=1
        if first and specs:
            lab='Spec Sheets' if len(specs)>1 else 'Spec Sheet'
            out.append(f'  <li><strong>{lab}:</strong> '+', '.join(f'<a href="{u}" target="_blank" rel="noopener">{html.escape(n,quote=False)}</a>' for n,u in specs)+'</li>')
        first=False
        out.append('</ul>'); continue
    if t=='h3': out.append(f'<h2>{inl(x.replace("[H2] ",""))}</h2>')
    else: out.append(f'<p>{inl(x)}</p>')
    j+=1
h='\n'.join(out)+'\n'
open(OUT,'w',encoding='utf-8').write(h)
print(h)
print('HANDLE:',d['handle']); print('H1:',d['h1']); print('SUB:',d.get('sub','')); print('MT:',len(d['mt']),d['mt']); print('MD:',len(d['md']),d['md'])
print('CHECK em dash:','—' in h,'| double space:','  ' in re.sub(r'\n *<','',h),'| links:',re.findall(r'href="([^"]+)"',h))
