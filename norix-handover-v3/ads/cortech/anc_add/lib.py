import json,re,html
def P(f): return json.load(open(f))['product']
def T(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip()
def top_lis(ul):
    """ul: string starting with <ul> ending </ul>. returns list of (start,end) spans of top-level <li>..</li> in ul."""
    out=[];depth=0;i=0;st=None
    for m in re.finditer(r'<(/?)(ul|li)\b[^>]*>',ul):
        close=m.group(1)=='/';tag=m.group(2)
        if tag=='ul': depth+= -1 if close else 1; continue
        if depth==1 and not close and st is None: st=m.start()
        if depth==1 and close and st is not None: out.append((st,m.end())); st=None
    return out
def feat_ul(body):
    """span of the first top-level <ul> before first <h2>"""
    pre=body.split('<h2')[0]
    s=pre.find('<ul>')
    if s<0: return None
    depth=0
    for m in re.finditer(r'<(/?)ul\b[^>]*>',pre[s:]):
        depth+= -1 if m.group(1) else 1
        if depth==0: return (s,s+m.end())
