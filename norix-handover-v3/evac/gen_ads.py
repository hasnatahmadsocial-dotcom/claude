# pa.py content(d) -> ADS Shopify description HTML. Usage: python3 -I gen_ads.py <code: 300H|750H|Power 800|Power 900|DCS/CF> <out.html>
import sys,re,os
OUT=os.path.abspath(sys.argv[2]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('pa.py').read().split("if __name__=='__main__':")[0])
d=[x for x in P if x['code']==sys.argv[1]][0]
def il(t):
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',t)
c=content(d); i=[k for k,(a,t) in enumerate(c) if t.startswith('Headings marked')][0]+1
j=[k for k,(a,t) in enumerate(c) if a=='h2' and t=='Meta Title and Description'][0]
out=[];inl=False
for a,t in c[i:j]:
    if a=='b1':
        if not inl: out.append('<ul>'); inl=True
        out.append('  <li>'+il(t)+'</li>'); continue
    if inl: out.append('</ul>'); inl=False
    if a=='h3': out.append('<h2>'+il(t.replace('[H2] ',''))+'</h2>')
    else: out.append('<p>'+il(t)+'</p>')
if inl: out.append('</ul>')
open(OUT,'w').write('\n'.join(out)+'\n')
print('H1:',d['h1']);print('SUB:',d['sub']);print('MT',len(d['mt']),d['mt']);print('MD',len(d['md']),d['md']);print('ID',d['ads_id'],d['handle'])
