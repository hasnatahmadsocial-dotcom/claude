# Drifire Defense, Jan 1 2027: updated samples + all remaining product tabs, per Andrew's Jan 1 answers.
# Content in pd2_content.py (PRODUCTS list). This file = data + variant engine + page builder + checks.
# Data (LOCAL ONLY, never commit): newbrand/drive/pl2027_skus.json (Excel price list, no cost kept),
#   newbrand/sheet_jan1.json (worksheet, has Cost), drifire/ws/ (mpn_changes, live.json, site.json).
# Rules (Andrew Jan 1): Color / Size / Availability ("Stock" or "MTO"); sizes written out, length with size;
#   all new colors on the Excel list added, same SKU pattern; new sizes added only in the lengths we sell now
#   (other lengths = question); colors/sizes not on the Excel list removed (MultiCam V2 combat, PBB Tall);
#   Crye pads as variants; no GSA; no USMC cert line; 4-8 weeks; opening has no size/color list (his strike).
# Run: python3 -I drifire/pd2.py            -> checks
#      python3 -I drifire/pd2.py build <i> <tabId> -> drifire/req2/req_<i>.json
#      python3 -I drifire/pd2.py show <i>
import json,re,sys,os,collections
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(HERE,'..')
sys.path.insert(0,HERE)
import pd
A,C,BASE,SHP,OUT,N,HDR,MTO_TERMS,ABOUT=pd.A,pd.C,pd.BASE,pd.SHP,pd.OUT,pd.N,pd.HDR,pd.MTO_TERMS,pd.ABOUT
CUR_MD=pd.CUR_MD
PL=json.load(open(R+'/newbrand/drive/pl2027_skus.json'))
LIVE=json.load(open(HERE+'/ws/live.json')); SITE=json.load(open(HERE+'/ws/site.json'))
_v=json.load(open(R+'/newbrand/sheet_jan1.json'))['values']
_ch={x['row']:x['new'] for x in json.load(open(HERE+'/ws/mpn_changes.json'))}
WS=[_ch.get(i+4,(r+['']*12)[11].strip()) for i,r in enumerate(_v[1:])]
WS=[m for m in WS if m]
def style(par):
    par=re.sub(r'-_ _.*$','',str(par).strip()); return re.sub(r'-[A-Z0-9]+$','',par)
CMAP={'Multi-Cam\u00ae':'MultiCam','Marine Olive':'Marine Olive Drab','Brown':'Dark Brown'}
def cname(c): return CMAP.get(c,c)
SZ={'XS':'XS','SM':'Small','MD':'Medium','LG':'Large','XL':'XL','2X':'2XL','3X':'3XL'}
SORD=['XS','SM','MD','LG','XL','2X','3X']
LORD=['Short','Regular','Long','Tall']
def skey(s):
    if s is None: return (0,0)
    s=str(s); return (0,SORD.index(s)) if s in SORD else (1,int(re.sub(r'\D','',s) or 0))
def szname(s): s=str(s); return SZ.get(s,s.replace('"',''))
def ccode(k,st): return k[len(st)+1:].split('-')[0]
FITS={'W':'Women\u2019s'}
def fit_of(st): return 'Women\u2019s' if st.endswith('W') else 'Men\u2019s'

def plan(d):
    st=d['styles']
    ex={k:v for k,v in PL.items() if style(v['parent']) in st and (not d.get('only') or re.search(d['only'],k))}
    if 'cur' in d: cur=[k for k in ex if d['cur'](k,ex[k])]
    else: cur=[m for m in WS if any(m.startswith(s+'-') for s in st) and (not d.get('only') or re.search(d['only'],m))]
    curlen=set(PL[m]['length'] for m in cur if m in PL and PL[m]['size'])
    prop=[k for k in ex if ex[k]['size'] is None or ex[k]['length'] in curlen]
    if not d.get('pads') and not d.get('onesize'): prop=[k for k in prop if ex[k]['size'] is not None]
    excl=[k for k in ex if k not in prop and ex[k]['size'] is not None]
    gone=[m for m in cur if m not in ex]
    new=[k for k in prop if k not in cur]
    lens=sorted(set(ex[k]['length'] for k in prop if ex[k]['size']),key=LORD.index)
    fits=len(st)>1 and d.get('fit',False)
    rows=[]
    for k in prop:
        x=ex[k]; s0=[s for s in st if k.startswith(s+'-')][0]
        if x['size'] is None and not d.get('onesize'):
            rows.append(dict(mpn=k,color=d['pads'],size='One Size',av='Stock' if x['stock']=='STOCK' else 'MTO',new=k in new,st=s0)); continue
        lab='One Size' if x['size'] is None else szname(x['size'])+(' '+x['length'] if len(lens)>1 else '')
        if fits: lab=fit_of(s0)+' '+lab
        rows.append(dict(mpn=k,color=cname(x['color']),size=lab,av='Stock' if x['stock']=='STOCK' else 'MTO',new=k in new,st=s0,raw=(x['size'],x['length']),code=ccode(k,s0)))
    curcol=[]
    for m in cur:
        if m in PL and cname(PL[m]['color']) not in curcol: curcol.append(cname(PL[m]['color']))
    return dict(ex=ex,cur=cur,prop=prop,excl=excl,gone=gone,new=new,lens=lens,rows=rows,curcol=curcol,fits=fits,curlen=curlen)

def rng(sizes):
    s=sorted(set(sizes),key=skey); return szname(s[0])+' to '+szname(s[-1]) if len(s)>1 else szname(s[0])
def andlist(L):
    L=list(L); return L[0] if len(L)==1 else (', '.join(L[:-1])+(',' if len(L)>2 else '')+' and '+L[-1])
def size_bullet(p,d):
    gr=[r for r in p['rows'] if 'raw' in r]
    lens=p['lens']; tail=(' in '+andlist(lens)) if len(lens)>1 else ''
    pre=d.get('sizeword','Sizes')+': '
    if p['fits']:
        parts=[]
        for s in d['styles']:
            ss=[r['raw'][0] for r in gr if r['st']==s]
            parts.append(fit_of(s).lower()+' '+rng(ss))
        return 'Sizes: '+andlist(parts)+tail
    ss=[r['raw'][0] for r in gr]
    if ss==[None] or not ss: return None
    if all(str(x)=='None' for x in ss): return None
    if len(set(ss))==1 and d.get('onesize'): return None
    return pre+rng(ss)+tail
def color_bullet(p,d):
    out=[]
    seen=collections.OrderedDict()
    for r in p['rows']:
        if 'code' not in r: continue
        seen.setdefault(r['color'],collections.OrderedDict())[r['st']+'-'+r['code']]=1
    order=[c for c in p['curcol'] if c in seen]+[c for c in seen if c not in p['curcol']]
    for c in order:
        pns=list(seen[c])
        if p['fits']: out.append(f"{c} ({', '.join(pns)})")
        else: out.append(f"{c} ({pns[0]})")
    return 'Colors: '+', '.join(out) if len(out)>1 else 'Color: '+out[0]
def avail_bullet(p,d):
    if d.get('avail'): return d['avail']
    av=set(r['av'] for r in p['rows'])
    if av=={'MTO'}: return 'All colors and sizes are made to order (MTO). '+MTO_TERMS
    if av=={'Stock'}: return 'All colors and sizes ship from stock'
    return 'Some sizes ship from stock and others are made to order (MTO); the Availability option shows which. '+MTO_TERMS
CARE={'tee':'Care: machine wash warm, tumble dry low. Do not use chlorine bleach or fabric softeners, and do not iron or starch.',
 'fortrex':'Care: remove patches and empty the pockets, then wash inside out with hook and loop closed, by hand or machine in cold water with a mild detergent, and line dry. Do not use chlorine bleach or fabric softeners, do not wring or twist, and do not iron, dry clean, starch, or press.',
 'short':'Care: remove patches and empty the pockets, then wash inside out with hook and loop closed, by hand or machine in cold water with a mild detergent, and line dry.',
 'prime':'Care: machine wash warm (max. 140\u00b0F) with a mild detergent and tumble dry on medium. Do not iron, and do not use chlorine bleach, hydrogen peroxide, fabric softener, or starch.'}
def care_of(d):
    if 'care' in d: return d['care']
    c=' '.join(SITE[d['site']]['care'])
    if 'Line dry' in c and 'DO NOT' not in c: return CARE['short']
    if 'Line dry' in c: return CARE['fortrex']
    if 'Tumble dry low' in c: return CARE['tee']
    if 'Tumble dry on medium' in c: return CARE['prime']
    return None
FIX=[('ASTM 1506','ASTM F1506'),('hear build up','heat build up'),('armour','armor'),('Double later','Double layer'),('snap hazards','snag hazards'),
     ('up to the three','up to three'),('\u2122',''),('Tag less','Tagless'),('Dropped Shoulder','Dropped shoulder'),('UPF 50+, Fabric blocks up to 99.5% of UV Radiation','UPF 50+; the fabric blocks up to 99.5% of UV radiation'),
     ('body armour','body armor'),('  ',' ')]
DROP=re.compile(r'MSRP|Twice the durability|^Unisize$|^Berry [Cc]ompliant$|^Made in the USA|FR Compliance per|^Safe to Fly$|Patent number',re.I)
def curly(s):
    s=re.sub(r'"([^"]+)"','\u201c\\1\u201d',s); return s.replace("'",'\u2019')
def feats(d,p):
    S=SITE.get(d['site'],{'features':[]}); out=[]
    fl=d.get('features') or S['features']
    for f in fl:
        if DROP.search(f) and f not in d.get('keep',[]): continue
        m=re.match(r'^([A-Z0-9-]+?)-?_ _ *is Safe to Fly',f)
        if m:
            k=m.group(1).rstrip('-'); cc=[r for r in p['rows'] if r.get('st','')+'-'+r.get('code','')==k]
            f=f"{cc[0]['color']} ({k}) is Safe to Fly" if cc else f; 
        for a,b in d.get('repl',[])+FIX: f=f.replace(a,b)
        if not f: continue
        f=f.strip().rstrip('.')
        if f.endswith('tear strength'): f+='s'
        out.append(curly(f))
    return out
def spec_bullets(d):
    if d['site'] not in SITE: return d.get('specb',[])
    S=SITE[d['site']];o=[]
    if S.get('layer rating') and not d.get('nolayer'): o.append('Layer rating: '+S['layer rating'])
    if S.get('arc rating'): o.append(f"Arc rating: {S['arc rating']} ({S['cat level']})" if S.get('cat level') else 'Arc rating: '+S['arc rating'])
    cw=S.get('compliant with','')
    if cw and not cw.startswith('Made in'): o.append('Compliant with '+andlist([x.strip().replace('\u00ae','') for x in cw.split(',')]))
    if any('FR Compliance per' in f for f in S['features']): o.append('FR compliance per ASTM F1506')
    if any(f.strip()=='Safe to Fly' for f in S['features']): o.append('Safe to Fly')
    if any('Patent number' in f for f in S['features']): o.append('Patent number: US 9745674')
    return o

def body(d,p):
    B=[('p',d['open'])]
    B+=[('b1',x) for x in d.get('pre',[])]
    B+=[('b1',x) for x in feats(d,p)]
    B+=[('b1',x) for x in d.get('add',[])]
    B+=[('b1',x) for x in spec_bullets(d)]
    sb=size_bullet(p,d)
    if sb: B.append(('b1',sb))
    if d.get('sizenote'): B.append(('b1',d['sizenote']))
    B.append(('b1',color_bullet(p,d)))
    if d.get('pads'): B.append(('b1',d['padbullet']))
    B.append(('b1',avail_bullet(p,d)))
    c=care_of(d)
    if c: B.append(('b1',c))
    B.append(('b1','Made in the USA, Berry Amendment compliant'))
    B+=[('h3','[H2] Applications'),('p',d['apps'])]
    return B+ABOUT

def live_of(h): return LIVE[h]
def now_line(d):
    parts=[]
    for h in d['handles']:
        x=live_of(h)
        opts=' \u00d7 '.join(o[0] for o in x['opts'])
        pr=sorted(x['prices'],key=lambda z:float(z[0]))
        M=lambda v:f"${float(v):,.2f}"
        ps=f"price / compare-at {M(pr[0][0])} / {M(pr[0][1])}"+(f" to {M(pr[-1][0])} / {M(pr[-1][1])}" if len(pr)>1 else '')
        sk=x['sku_first'] if x['sku_first']==x['sku_last'] else x['sku_first']+' to -'+x['sku_last'].split('-')[-1]
        wt='/'.join(sorted(set(f"{w[0]:g} lb" for w in x['wt'])))
        lab=(' ('+d['fitlabel'][h]+')') if d.get('fitlabel') else ''
        parts.append(f"{x['nvar']} variants{lab}, {opts}, SKU {sk}, {ps}, {wt}")
    return 'Now: '+'; '.join(parts)+'. Proposed:'
def variants(d,p):
    rows=p['rows']; L=[]
    cols=list(collections.OrderedDict((r['color'],1) for r in rows if 'code' in r))
    cols=[c for c in p['curcol'] if c in cols]+[c for c in cols if c not in p['curcol']]
    newc=[c for c in cols if c not in p['curcol']]
    ren=d.get('rename',{})
    s='Color: '+', '.join(cols)
    if newc and len(newc)<len(cols): s+=f" ({andlist(newc)} new, from the 2027 price list)"
    if ren: s+='; '+'; '.join(f"\u201c{a}\u201d renamed \u201c{b}\u201d" for a,b in ren.items())
    if d.get('pads'): s+=f"; plus \u201c{d['pads']}\u201d as its own option value (new)"
    L.append(s)
    sv=list(collections.OrderedDict((r['size'],1) for r in sorted([r for r in rows if 'raw' in r],key=lambda r:(0 if r['st']==d['styles'][0] else 1,skey(r['raw'][0]),LORD.index(r['raw'][1]) if r['raw'][1] in LORD else 0))))
    if len(sv)<=8: L.append('Size: '+', '.join(sv)+(', One Size (pads)' if d.get('pads') else ''))
    else: L.append(f"Size: {len(sv)} values, "+('fit and size together' if p['fits'] else 'size and length together')+f": \u201c{sv[0]}\u201d, \u201c{sv[1]}\u201d \u2026 \u201c{sv[-1]}\u201d"+(', plus \u201cOne Size\u201d for the pads' if d.get('pads') else ''))
    st=[r for r in rows if r['av']=='Stock']
    if not st: L.append(f"Availability (new option): \u201cMTO\u201d on all {len(rows)} variants")
    elif len(st)==len(rows): L.append(f"Availability (new option): \u201cStock\u201d on all {len(rows)} variants")
    else:
        mto=[r for r in rows if r['av']=='MTO']; few,lab,oth=(st,'Stock','MTO') if len(st)<=len(mto) else (mto,'MTO','Stock')
        g=collections.OrderedDict()
        for r in sorted(few,key=lambda r:(skey(r['raw'][0]) if 'raw' in r else (9,9),LORD.index(r['raw'][1]) if 'raw' in r and r['raw'][1] in LORD else 0)): g.setdefault(r['color'],[]).append(r['size'])
        desc='; '.join(f"{c}: {', '.join(v)}" for c,v in g.items())
        L.append(f"Availability (new option): \u201c{lab}\u201d on {len(few)} ({desc}), \u201c{oth}\u201d on the other {len(rows)-len(few)}, from the Stock column on the Excel price list")
    gone=p['gone']
    tot=f"Total: {len(rows)} variants (now {sum(live_of(h)['nvar'] for h in d['handles'])})"
    if p['new']: tot+=f"; {len(p['new'])} new variants use the same SKU pattern as now, 2 lb, with prices from your import"
    L.append(tot)
    if gone: L.append(f"Removed: {len(gone)} variants that are not on the 2027 Excel price list ({d.get('gonewhy','see Notes')})")
    L+=d.get('varextra',[])
    return L

def auto_notes(d,p):
    n=[]
    if p['excl']:
        g=collections.Counter(p['ex'][k]['length'] for k in p['excl'])
        n.append(f"Lengths: the Excel price list also has {andlist([f'{L} ({c} part numbers)' for L,c in sorted(g.items(),key=lambda z:LORD.index(z[0]))])} for this item, which we don\u2019t sell now. I didn\u2019t add them. Add them too?")
    bodies=' '.join(live_of(h)['body'] for h in d['handles'])
    if 'four times faster' in bodies: n.append('Our page says it dries four times faster than cotton; Drifire says up to three times. Fixed.')
    if 'Twice the durability' in bodies or 'durability of competitor' in bodies: n.append('Left out: \u201cTwice the durability of competitor\u2019s fabrics\u201d (your rule on comparisons with other brands).')
    if 'USMC Certification' in bodies and not any('USMC' in x for x in d.get('notes',[])): n.append('Removed the USMC certification number, as you decided on the DF4-505TS.')
    im=[i for h in d['handles'] for i in live_of(h)['imgs']]
    small=[f"{w}\u00d7{hh}" for w,hh,_ in im if min(w,hh)<500]
    s=f"Photos: {len(im)} now"+(' (both pages; the women\u2019s photos move to this page)' if len(d['handles'])>1 else '')
    if small: s+=f", {len(small)} smaller than 500\u00d7500 ({', '.join(small)})." + (" Drifire\u2019s page has larger photos we can use (at least 500\u00d7500, short alt text) if you want." if d.get('site') in SITE else " Drifire has no page for this item, so I have no larger photos to offer.")
    else: s+='. No change.'
    n.append(s)
    return n

def head(d):
    it=[('h1',d['tabh1'])]
    for h in d['handles']: it.append(('p',f"Product URL: [{A}{h}]({A}{h})"))
    for s in ([d['site']]+d.get('site2',[])):
        if s not in SITE: continue
        S=SITE[s]; it.append(('p',f"Manufacturer page: [{curly(S['name'].replace('\u2122',''))}]({S['url']})"))
    for sp in d.get('spec',[]): it.append(('p',f"Spec sheet: [{sp[0]}]({sp[1]})"))
    it+=[('p',f"Version: **{d.get('version','Partial rewrite')}**. {d.get('vnote',VNOTE)}"),
        ('h2','Recommended H1 and Subtitle'),('p','**H1:** '+d['h1']),('p','**Subtitle:** '+d['sub'])]
    for h in d['handles']:
        x=live_of(h); pre=(d['fitlabel'][h]+' page: ') if d.get('fitlabel') else ''
        it.append(('p',f"Current H1: {pre}{x['title']}")); it.append(('p',f"Current subtitle: {pre}{x['sub']}"))
    it+=[('h2','Revised Product Description'),HDR]
    return it
VNOTE='New H1, subtitle, metas, opening, Applications, and About Drifire Defense; Drifire\u2019s feature bullets kept and corrected; part number per color; Stock and MTO shown by the new Availability option.'
def tail(d,p):
    it=[('h2','Meta Title and Description'),('p','**Meta title:** '+d['mt']),('p','**Meta description:** '+d['md'])]
    for h in d['handles']:
        x=live_of(h); pre=(d['fitlabel'][h]+' page: ') if d.get('fitlabel') else ''
        it.append(('p',f"Current meta title: {pre}{x['seo_title']}"))
    it.append(('p','Current meta description: '+CUR_MD))
    it+=[('h2','Variants'),('p',now_line(d))]+[('b1',x) for x in variants(d,p)]
    it+=[('h2','Notes and Questions')]+[('n1',x) for x in d.get('notes',[])+auto_notes(d,p)+d.get('notes2',[])]
    return it
def page(d):
    p=plan(d); return head(d)+body(d,p)+tail(d,p),p

from pd2_content import PRODUCTS, OVERVIEW
def pages():
    out=[(dict(tab='Jan 1 Updates and New Questions'),OVERVIEW)]
    for d in PRODUCTS: out.append((d,page(d)[0]))
    return out
def plain(s): return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('**','')
def checks():
    bad=0
    for d,items in pages():
        t=d['tab']
        if len(t)>50: print('TAB TITLE >50',t,len(t));bad+=1
        for k,m in items:
            p=plain(m)
            if p.startswith('Current '): continue
            if '\u2014' in p: print('EM DASH',t,p[:70]);bad+=1
            if '  ' in p or p!=p.strip(): print('SPACES',t,p[:70]);bad+=1
            if "'" in p or '"' in p: print('STRAIGHT QUOTE',t,p[:90]);bad+=1
            if 'placeholder' in p.lower() or 'GSA' in p: print('WORD',t,p[:60]);bad+=1
            if re.search(r'\d+\u2019',p): print('FEET MARK?',t,p[:60])
            for u in re.findall(r'\]\(([^)]+)\)',m):
                if u.startswith('https://www.anchortex.com/') and not (u.startswith(C) or u.startswith(A)): print('LINK',t,u);bad+=1
        if 'h1' in d:
            start=next(i for i,(k,m) in enumerate(items) if m.startswith('Headings marked'))
            end=next(i for i,(k,m) in enumerate(items) if m=='Meta Title and Description')
            for k,m in items[start:end]:
                if '\u2013' in plain(m): print('EN DASH in body',t,plain(m)[:60]);bad+=1
            if d['h1'].count('\u2013')!=1: print('H1 en dash',t);bad+=1
            if any('\u2013' in d[x] for x in ['mt','md','sub']): print('EN DASH in meta/sub',t);bad+=1
            if not 50<=len(d['mt'])<=65: print('  MT length!',t,len(d['mt']));bad+=1
            if not 140<=len(d['md'])<=195: print('  MD length!',t,len(d['md']));bad+=1
            if not d['md'].endswith('Shop it at Anchortex.'): print('  MD end',t);bad+=1
            apps=d['apps']; w=len(plain(apps).split())
            if not 50<=w<=90: print('  APPS length!',t,w);bad+=1
            op=plain(d['open'])
            if re.search(r'comes in|sizes? \d|Small to|colors? ',op): print('  OPEN lists sizes/colors?',t,op[:80]);bad+=1
            if '](' in apps and not re.search(r'\]\(https://www.anchortex.com/collections/',apps): print('  APPS link',t);bad+=1
    print('ISSUES',bad); return bad

if __name__=='__main__':
    sys.path.insert(0,os.path.join(R,'scripts','doc-builder'))
    P=pages()
    if len(sys.argv)>1 and sys.argv[1]=='build':
        from build3 import build
        i=int(sys.argv[2]);tab=sys.argv[3]
        Rq,text=build(tab,P[i][1])
        os.makedirs(HERE+'/req2',exist_ok=True)
        json.dump(Rq,open(HERE+f'/req2/req_{i}.json','w'),ensure_ascii=True)
        print('requests',len(Rq),'chars',len(text))
    elif len(sys.argv)>1 and sys.argv[1]=='show':
        for k,m in P[int(sys.argv[2])][1]: print(k.ljust(3),plain(m))
    elif len(sys.argv)>1 and sys.argv[1]=='list':
        for i,(d,it) in enumerate(P): print(i,d['tab'],len(it))
    else: checks()
