# Massif main doc, Andrew Dec 30: every meta description ends "GSA pricing available. Shop Anchortex." + 3 green answers.
import sys,json,re; sys.path.insert(0,'scripts'); import docedit as de, docparas as dp
NEW='GSA pricing available. Shop Anchortex.'
T=dp.load(sys.argv[1]); ops=[]; extra=[]
for t in T:
    ps=[p for p in t['paras'] if p['t'].startswith('Meta description:')]
    if not ps: continue
    p=ps[0]
    if any(dp.mark(r) for r in p['runs']):   # MSRT00010: Andrew struck the old ending -> add new text after his strike
        extra.append((t['id'],p)); continue
    m=re.search(r'Shop (it|them) at Anchortex[^.]*\.$',p['t']); assert m,(t['title'],p['t'][-60:])
    ops.append(('R',t['id'],'Meta description:',m.group(0),NEW))
    if 'Tactical' in t['title']: ops.append(('R',t['id'],'Meta description:','triple-layer ',''))
ops.append(('A','t.wt3xpkrarn7m','Change for all products','Done on all Massif tabs: every meta description now ends “GSA pricing available. Shop Anchortex.” On the Elements Jacket Tactical and Elements Pant Tactical I also took out “triple-layer” to stay under 195 characters. The 6 pages already live will get the new ending on Shopify too.'))
ops.append(('A','t.dduw3m7xl4mq','Why can’t you make the redirect?','I can now. I have had redirect access since Dec 28 (I added the Schaefer and Misc redirects), so I will add this one when the two NAVAIR jacket pages are merged.'))
ops.append(('A','t.u67um9ovnknw','Is there any reason to put Tan on a separate page?','No. Massif uses a separate page because the Tan pant has its own part number (MPNT00078TN). On our site, one page with Tan as a color is better: one URL, no duplicate text, and the same price. So I would add Tan to this page, as your price list says.'))
R=de.plan(sys.argv[1],ops)
for tid,p in extra:
    R=R+de.styled(tid,p['e']-1,' '+NEW)[0]   # after the later green answer in the same tab (higher index first)
json.dump(R,open('massif/req_gsa30.json','w'),ensure_ascii=False); print(len(ops),'ops',len(R),'requests',[t for t,_ in extra])
