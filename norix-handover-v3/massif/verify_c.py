import re, json, html, sys, urllib.parse
D='/home/user/claude/norix-handover-v3/massif/'
h=open(D+'doc/copy_dec23_comp.html').read()
# css classes for bold
css=re.search(r'<style[^>]*>(.*?)</style>',h,re.S).group(1)
boldcls=set(re.findall(r'\.(c\d+)\{[^}]*font-weight:700',css))
body=h[h.index('<body'):]
# element stream
els=[]
for m in re.finditer(r'<(ol|ul)\b[^>]*>|</(ol|ul)>|<(p|h1|h2|h3|li)\b([^>]*)>(.*?)</\3>',body,re.S):
    if m.group(1): els.append(('open',m.group(1))); continue
    if m.group(2): els.append(('close',m.group(2))); continue
    tag,inner=m.group(3),m.group(5)
    # bold runs
    bolds=[]
    for s in re.finditer(r'<span class="([^"]*)">(.*?)</span>',inner,re.S):
        if set(s.group(1).split())&boldcls:
            t=html.unescape(re.sub('<[^>]+>','',s.group(2))).replace('\xa0',' ')
            if t.strip(): bolds.append(t)
    links=[]
    for a in re.finditer(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>',inner,re.S):
        u=html.unescape(a.group(1))
        if 'google.com/url' in u: u=urllib.parse.parse_qs(urllib.parse.urlparse(u).query)['q'][0]
        links.append((html.unescape(re.sub('<[^>]+>','',a.group(2))),u))
    txt=html.unescape(re.sub('<[^>]+>','',inner)).replace('\xa0',' ')
    els.append((tag,txt,bolds,links))
# attach list type
stack=[];seq=[]
for e in els:
    if e[0]=='open': stack.append(e[1])
    elif e[0]=='close': stack and stack.pop()
    else:
        lt=stack[-1] if (e[0]=='li' and stack) else None
        seq.append((e[0],e[1],e[2],e[3],lt))
# split by h1
secs=[];cur=None
for s in seq:
    if s[0]=='h1': cur=[s];secs.append(cur)
    elif cur is not None: cur.append(s)
JOBS=[('req_m0.json',0),('req_c0.json',1),('req_c1.json',2),('req_m1.json',3),('req_m2.json',4),('req_m3.json',5),('req_m4.json',6)]
allok=True; total=0
for i,(rf,si) in enumerate(JOBS):
    tid=rf
    req=json.load(open(D+rf))
    text=req[0]['insertText']['text']
    paras=text.split('\n')[:-1]
    # paragraph start offsets (doc index from 1)
    starts=[];pos=1
    for p in paras: starts.append(pos); pos+=len(p)+1
    exp_style=['p']*len(paras); exp_list=[None]*len(paras)
    def idx(a,b):
        return [k for k,s in enumerate(starts) if s<b and s+len(paras[k])+1>a]
    expbold=[];explinks=[]
    for r in req[1:]:
        if 'updateParagraphStyle' in r:
            rg=r['updateParagraphStyle']['range'];st=r['updateParagraphStyle']['paragraphStyle']['namedStyleType']
            for k in idx(rg['startIndex'],rg['endIndex']): exp_style[k]={'HEADING_1':'h1','HEADING_2':'h2','HEADING_3':'h3'}[st]
        elif 'createParagraphBullets' in r:
            rg=r['createParagraphBullets']['range']
            lt='ol' if r['createParagraphBullets']['bulletPreset'].startswith('NUMBERED') else 'ul'
            for k in idx(rg['startIndex'],rg['endIndex']): exp_list[k]=lt
        elif 'updateTextStyle' in r:
            ts=r['updateTextStyle']['textStyle'];rg=r['updateTextStyle']['range']
            seg=text[rg['startIndex']-1:rg['endIndex']-1]
            if ts.get('bold'): expbold.append(seg)
            if 'link' in ts: explinks.append((seg,ts['link']['url']))
    sec=secs[si]
    # drop trailing empty paragraphs in doc
    while sec and sec[-1][1].strip()=='' : sec.pop()
    errs=[]
    if len(sec)!=len(paras): errs.append(f'count {len(sec)} vs {len(paras)}')
    for k,(p,s) in enumerate(zip(paras,sec)):
        tag=s[0]; want='li' if exp_list[k] else exp_style[k]
        if s[1]!=p: errs.append(f'text#{k}: {s[1][:60]!r} vs {p[:60]!r}')
        if tag!=want: errs.append(f'style#{k} {tag} vs {want}: {p[:40]}')
        if exp_list[k] and s[4]!=exp_list[k]: errs.append(f'list#{k} {s[4]} vs {exp_list[k]}')
    gotbold=[b for s in sec for b in s[2]]
    gotlinks=[l for s in sec for l in s[3]]
    jb=''.join(gotbold).replace(' ',''); je=''.join(expbold).replace(' ','')
    # bold may also include headings bold by style? compare multiset of expected in got
    if je!=jb: errs.append(f'bold mismatch: got {len(gotbold)} runs exp {len(expbold)}')
    if sorted(gotlinks)!=sorted(explinks): errs.append(f'links {gotlinks} vs {explinks}')
    total+=len(paras)
    print(f'{i:2} {tid:16} paras {len(sec)}/{len(paras)} bold {len(expbold)} links {len(explinks)} ->', 'OK' if not errs else 'ERR')
    for e in errs[:8]: print('    ',e)
    allok&=not errs
print('TOTAL paras',total,'ALL OK' if allok else 'ERRORS')
