# Norix batch 12/7/2026 builder (Flux x8, Goby x3, Coupe CP10), keyword workflow (Ricky's "KW research" tab, Dec 7).
# = norix-nov30/nf30.py content() + "Keywords (Ricky's sheet)" line + FAQ section + keyword counts in the checks.
# Run from norix-dec7/:  python3 -I nf7.py
# Rules: MT 50-65 ending " at Anchortex"; MD 140-195, "Norix <product> is ... Shop Anchortex." (Andrew Dec 1, inch marks not "inch");
# H1 = brand + product + description + MPN after an en dash; primary keyword in H1 or first sentence, one heading, an FAQ, MT, MD.
import json,re
exec(open('../scripts/doc-builder/build3.py').read())
exec(open('../scripts/doc-builder/p3.py').read().split('P=[]')[0])
NXF=NXF.replace('psychiatric hospitals, correctional','psychiatric hospitals, police stations, correctional')   # Andrew added "police stations"
A_='https://www.anchortex.com/products/'
SEAT_SERIES=[
('h3','[H2] About Norix Seating'),
('p','Norix makes seating for behavioral healthcare, correctional, and other high-use facilities, from lightweight stackable chairs for staff areas to heavy, ballastable lounge seating for patient and inmate areas.'),
('p','The Norix seating range includes:'),
('b1','**Stackable Chairs:** Integra, Progress, and Affinity'),
('b1','**Guest and Lounge Seating:** Flux, Forté, Vesta, Hondo Nuevo, Ripple, Wink, and Toro'),
('b1','**Indoor and Outdoor Seating:** Coupe, Flux, Pax, Kube, Goby, and Riptide'),
('b1','**Upholstered Seating:** Forma, Element, Harmony, and Respite'),
('b1','**Rockers and Stools:** Flux, Rocksmart, Mix-Up, and B-Side'),
('b1','**Metal Seating:** VersaFrame, Boulder, and Terra'),
]
P=[]
def add(**k): P.append(k)
CUR=json.load(open('cur.json'))
exec(open('pn7.py').read())
def content(d):
    sp=', '.join(f'[{n}]({u})' for n,u in d['specs'])
    URL=A_+d['handle']
    p=[('h1',d['short']),('p',f"**Product URL:** [{URL}]({URL})"),
       ('p',f"**Manufacturer page:** [{d['src']}]({d['src']})"),('p',f"**Spec sheet{'s' if len(d['specs'])>1 else ''}:** {sp}"),
       ('p','**Keywords (Ricky\'s sheet):** '+d['kw']),
       ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {d['h1']}"),('p',f"**Current H1:** {d['cur_h1']}"),
       ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle:** {d['cur_sub']}"),
       ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    if d['models']: p.append(('p','**Available Models and Options**')); p+=[('b1',x) for x in d['models']]
    p.append(('p','**Installation and Options**')); p+=[('b1',x) for x in d['install']]
    p+=d['apps']+[('h3','[H2] Frequently Asked Questions')]
    for q,a in d['faq']: p+=[('p',f'**{q}**'),('p',a)]
    p+=d['series']+[('h3','[H2] About Norix Furniture'),('p',NXF)]
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}")]
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in d['notes']]
    return p
if __name__=='__main__':
    prim={}
    for d in P:
        c=content(d); s=json.dumps(c,ensure_ascii=False); e=[]
        if '—' in s: e.append('EMDASH')
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith('Shop Anchortex.') or not d['mt'].endswith(' at Anchortex') or not d['md'].startswith('Norix '): e.append('ANCHORTEX/MD')
        if re.search(r'\binch',d['md']+d['mt']): e.append('INCH')
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        if d['h1'].count('–')!=1 or not d['h1'].startswith('Norix '): e.append('H1')
        if 'Model' in d['h1']: e.append('H1 Model')
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if '–' in t and not (t.startswith(('**H1:**','**Current')) or re.match(r'\*\*[A-Z0-9][^*]* – [^*]*:\*\*',t)): e.append('ENDASH:'+t[:50])
            if re.search(r'\d"',t) and not t.startswith('**Current') and k!='n1': e.append('STRAIGHTQ:'+t[:50])
            if t.rstrip().endswith('.') and k=='b1': e.append('BULLETDOT:'+t[:40])
        links=re.findall(r'\]\(([^)]+)\)',s)
        if any('anchortex.com/products/' in l and not l.endswith(d['handle']) for l in links): e.append('PRODUCTLINK')
        # keyword placement (primary must be in H1 or first sentence, a heading, an FAQ, MT, MD)
        k=d['primary'].lower(); first=re.sub(r'\*','',d['intro'][0]).split('. ')[0].lower()
        heads=' '.join(t for kk,t in c if kk in('h3',)).lower()
        faq=' '.join(q+' '+a for q,a in d['faq']).lower()
        pl={'H1':k in d['h1'].lower(),'first':k in first,'heading':k in heads,'FAQ':k in faq,'MT':k in d['mt'].lower(),'MD':k in d['md'].lower(),'sub':k in d['sub'].lower()}
        if not((pl['H1'] or pl['first']) and pl['heading'] and pl['FAQ'] and pl['MT'] and pl['MD']): e.append('KW-PLACEMENT')
        body=' '.join(t for kk,t in c if not t.startswith(('**Keywords','**Current','**Meta','**Product URL','**Manufacturer','**Spec')) and kk!='n1').lower()
        prim[d['tab']]=k
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok')
        print('   ',{x:y for x,y in pl.items()},{x:body.count(x.lower()) for x in d['kwlist']})
    # cannibalisation: another page's primary must not be used as an exact phrase
    for d in P:
        c=content(d); body=' '.join(t for kk,t in c if kk!='n1' and not t.startswith(('**Keywords','**Current'))).lower()+' '+d['mt'].lower()+' '+d['md'].lower()
        for t,k in prim.items():
            if t!=d['tab'] and k in body: print('  CANNIBAL?',d['tab'],'uses',repr(k))
        for k in RESERVED:
            if k in body: print('  RESERVED?',d['tab'],'uses',repr(k))
