# Sync tab -> Shopify description HTML. usage: python3 -I gen_s.py <270|272|274|276> <out.html>
import sys,html,re
exec(open('ps.py').read().split('def checks')[0])
def md2html(md):
    out='';i=0
    for m in re.finditer(r'\*\*(.+?)\*\*|\[([^\]]+)\]\(([^)]+)\)',md):
        out+=html.escape(md[i:m.start()],quote=False)
        out+=('<strong>'+html.escape(m.group(1),quote=False)+'</strong>') if m.group(1) is not None else (f'<a href="{m.group(3)}">'+html.escape(m.group(2),quote=False)+'</a>')
        i=m.end()
    return out+html.escape(md[i:],quote=False)
def gen(d):
    items=[];on=False
    for k,md in content(d):
        if md.startswith('Headings marked'): on=True; continue
        if k=='h2' and md.startswith('Meta Title'): break
        if not on: continue
        if k=='b1': items.append(('li',md2html(md)))
        elif k in('h2','h3'): items.append(('h2',html.escape(md.replace('[H2] ',''),quote=False)))
        else: items.append(('p',md2html(md)))
    out=[];i=0
    while i<len(items):
        k,s=items[i]
        if k!='li': out.append(f'<{k}>{s}</{k}>'); i+=1; continue
        out.append('<ul>')
        while i<len(items) and items[i][0]=='li': out.append(f'  <li>{items[i][1]}</li>'); i+=1
        out.append('</ul>')
    return '\n'.join(out)+'\n'
d=[x for x in P if x['tab'].startswith(sys.argv[1])][0]; h=gen(d); open(sys.argv[2],'w').write(h)
print(h); print('CHECK em:',h.count('—'),'en:',h.count('–'),'dbl:',len(re.findall(r'\S  +\S',h)),'emptyli:',h.count('<li></li>'))
print('LINKS',re.findall(r'href="([^"]+)"',h)); print('H2',re.findall(r'<h2>([^<]+)',h))
print('H1',d['h1']); print('SUB',d['sub']); print('MT',len(d['mt']),d['mt']); print('MD',len(d['md']),d['md'])
