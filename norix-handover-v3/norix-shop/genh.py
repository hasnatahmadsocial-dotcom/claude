# Shopify HTML for Norix Hondo Nuevo (11/25 batch) from pna.py (= norix-nov25/pn25.py + Andrew Dec 1 marks).
# Run from norix-handover-v3/:  python3 -I norix-shop/genh.py "<tab prefix>" "$PWD/shopify-html/X.html" "$PWD/norix-shop/doc/<tab>.txt"   (absolute paths: the script chdirs)
# The optional doc text (scripts/tabtext_html.py output) is compared paragraph by paragraph (struck text removed, highlights kept).
import sys,html,re,json
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","norix-nov25"))
src=open("nf25.py").read().split("if __name__")[0]
src=src.replace("exec(open(\"pn25.py\").read())","exec(open(\"../norix-shop/pna.py\").read())")
exec(src)
def md2html(md):
    out='';i=0
    tok=re.compile(r'\*\*(.+?)\*\*|\[([^\]]+)\]\(([^)]+)\)')
    for m in tok.finditer(md):
        out+=html.escape(md[i:m.start()],quote=False)
        if m.group(1) is not None: out+='<strong>'+html.escape(m.group(1),quote=False)+'</strong>'
        else: out+=f'<a href="{m.group(3)}">'+html.escape(m.group(2),quote=False)+'</a>'
        i=m.end()
    return out+html.escape(md[i:],quote=False)
def body(d):
    c=content(d); items=[]; on=False
    for k,md in c:
        t=parse(md)[0]
        if t.startswith('Headings marked'): on=True; continue
        if t.startswith('Meta Title and Description'): break
        if on: items.append((k,md,t))
    return items
def gen(d):
    items=[]
    for k,md,t in body(d):
        if k=='b1': items.append(('li',md2html(md)))
        elif k in('h2','h3'): items.append(('h2',html.escape(t.replace('[H2] ',''),quote=False)))
        else: items.append(('p',md2html(md)))
    out=[];i=0
    while i<len(items):
        k,s=items[i]
        if k!='li': out.append(f'<{k}>{s}</{k}>'); i+=1; continue
        out.append('<ul>')
        while i<len(items) and items[i][0]=='li': out.append(f'  <li>{items[i][1]}</li>'); i+=1
        out.append('</ul>')
    return '\n'.join(out)+'\n'
def doctext(path):
    L=[];on=False
    for line in open(path,encoding='utf-8'):
        line=line.rstrip('\n')
        if line.startswith(('## Revised Product Description','## Product Description')): on=True; continue
        if 'Headings marked [H2]' in line: continue
        if line.startswith('## Meta Title'): break
        if not on: continue
        x=re.sub(r'\[STRIKE [^\]]*\]','',line); x=re.sub(r'\[HL ([^\]]*)\]',r'\1',x)
        x=re.sub(r'^(#+ |  - |  1\. )','',x).replace('**','').replace('[H2] ','').strip()
        x=re.sub(r'\s+',' ',x)
        if x: L.append(x)
    return L
if __name__=='__main__':
    key=sys.argv[1]; d=[x for x in P if x['tab'].startswith(key)][0]
    h=gen(d); open(sys.argv[2],'w',encoding='utf-8').write(h)
    print(h)
    print('CHECK em:',h.count('—'),'en:',h.count('–'),'[:',h.count('['),'dblspace:',len(re.findall(r'\S  +\S',h)),'emptyli:',h.count('<li></li>'))
    print('LINKS',re.findall(r'href="([^"]+)"',h)); print('H2',re.findall(r'<h2>([^<]+)',h))
    print('H1',d['h1']); print('SUB',d['sub']); print('MT',len(d['mt']),d['mt']); print('MD',len(d['md']),d['md'])
    if len(sys.argv)>3:
        ours=[re.sub(r'\s+',' ',re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',md).replace('**','').replace('[H2] ','')).strip() for k,md,t in body(d)]
        doc=doctext(sys.argv[3])
        import difflib
        diff=[l for l in difflib.unified_diff(doc,ours,'doc (Andrew applied)','ours',lineterm='',n=0) if not l.startswith('@@')]
        print('DOC DIFF:' if diff else 'DOC DIFF: none'); print('\n'.join(diff))
