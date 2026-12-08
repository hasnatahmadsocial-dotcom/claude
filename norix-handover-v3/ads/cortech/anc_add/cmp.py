import json,re,html
M=json.load(open('map.json'))
def P(f): return json.load(open(f))['product']
def txt(s): return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s))).strip()
def blocks(b):
    """split body into (heading, html) blocks; headings = h2/h3 or standalone bold <p><strong>X</strong></p>"""
    parts=re.split(r'(<h[23][^>]*>.*?</h[23]>|<p>\s*<strong>[^<]*</strong>\s*</p>)',b,flags=re.S)
    out=[('(top)','')]
    for x in parts:
        if re.match(r'<h[23]|<p>\s*<strong>',x or ''): out.append((txt(x),''))
        else: out[-1]=(out[-1][0],out[-1][1]+x)
    return out
def lis(h): return [txt(x) for x in re.findall(r'<li[^>]*>(.*?)</li>',h,re.S)]
R=[]
for n,tab,ah,nh in M:
    a=P('ads/'+ah+'.json'); c=P('anc/'+nh+'.json')
    A=a['body_html']; C=c['body_html']; At=txt(A).lower(); Ct=txt(C).lower()
    cb=dict(blocks(C)); ab=dict(blocks(A))
    r={'n':n,'tab':tab,'ads':ah,'anc':nh,'ads_id':a['id']}
    # warranty
    cw=[l for l in lis(C) if re.search(r'warrant',l,re.I)] or re.findall(r'[^.]*warrant[^.]*\.',txt(C),re.I)
    aw=[l for l in lis(A) if re.search(r'warrant',l,re.I)] or re.findall(r'[^.]*warrant[^.]*\.',txt(A),re.I)
    r['warr_anc']=cw; r['warr_ads']=aw
    # ligature
    r['lig_anc']=[l for l in lis(C) if 'ligature' in l.lower()]; r['lig_ads']=[l for l in lis(A) if 'ligature' in l.lower()]
    # models / install / cleaning blocks
    for key,pat in (('models',r'available models|models and options|^models'),('install',r'installation|install'),('clean',r'clean|care')):
        ck=[k for k in cb if re.search(pat,k,re.I) and k!='(top)']
        ak=[k for k in ab if re.search(pat,k,re.I) and k!='(top)']
        r[key+'_anc']=[(k,lis(cb[k]) or [txt(cb[k])]) for k in ck]; r[key+'_ads']=[(k,lis(ab[k]) or [txt(ab[k])]) for k in ak]
    r['anc_heads']=[k for k,_ in blocks(C)][1:]; r['ads_heads']=[k for k,_ in blocks(A)][1:]
    R.append(r)
json.dump(R,open('cmp.json','w'),indent=1,ensure_ascii=False)
from collections import Counter
print(Counter(h for r in R for h in r['anc_heads']).most_common(40))
print(Counter(h for r in R for h in r['ads_heads']).most_common(20))
