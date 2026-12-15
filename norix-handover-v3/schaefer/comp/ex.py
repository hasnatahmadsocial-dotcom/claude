import re,html,json,sys,glob
def ld(t):
    out=[]
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',t,re.S):
        try: j=json.loads(m.group(1).strip())
        except Exception: continue
        st=[j]
        while st:
            x=st.pop()
            if isinstance(x,list): st+=x
            elif isinstance(x,dict):
                if x.get('@type') in ('Product',['Product']): out.append(x)
                st+=[v for v in x.values() if isinstance(v,(dict,list))]
    return out
for f in sys.argv[1:]:
    t=open(f,errors='ignore').read()
    ti=re.search(r'<title[^>]*>(.*?)</title>',t,re.S)
    print('#####',f,'|',html.unescape(ti.group(1).strip()) if ti else None)
    h1=re.findall(r'<h1[^>]*>(.*?)</h1>',t,re.S); print('H1',[re.sub(r'<[^>]+>|\s+',' ',html.unescape(x)).strip() for x in h1][:2])
    for p in ld(t):
        o=p.get('offers'); o=o[0] if isinstance(o,list) else o
        print('LD',p.get('name'),'| sku',p.get('sku'),p.get('mpn'),'| price',(o or {}).get('price') or (o or {}).get('lowPrice'),'| weight',p.get('weight'),'| brand',p.get('brand'))
    pr=re.findall(r'(?:"price"\s*:\s*"?|itemprop="price"[^>]*content=")([\d.,]+)',t)
    print('PRICES',pr[:6])
    s=re.sub(r'<(script|style|nav|header|footer)[^>]*>.*?</\1>','',t,flags=re.S)
    s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(re.sub(r'\s+',' ',s))
    for kw in ['FAQ','Q&A','Question','Weight','Shipping','warranty','Warranty','OSHA','Made in']:
        i=s.find(kw)
        if i>=0: print('  ',kw,':',s[max(0,i-120):i+200])
