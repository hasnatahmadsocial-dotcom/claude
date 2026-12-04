# Single grouped tab for the Cortech ADS copy doc (Andrew Dec 4: "in a single tab, list the products that will use the same Applications and About Cortech").
import json,sys
exec(open('../../scripts/doc-builder/build3.py').read())
exec(open('act1.py').read()); exec(open('act2.py').read())
exec(open('shared.py').read())
PUB=set(p['tab'] for p in P+P2[:20])
ALL=P+P2
NAMES={'seating':'Seating','dayroom':'Dayroom Tables and Cubes','cell':'Cell and Dormitory Furniture','storage':'Inmate Property Storage','food':'Food Service','janitorial':'Facility Maintenance','hardware':'Detention Hardware'}
CHG={
 'seating':'No change. This is your 86484 Razorback version, already live on all 12 pages.',
 'dayroom':'Rewritten in your 86484 style ("must withstand frequent use and demanding conditions" instead of "used all day and has to hold up to rough treatment"). "Intake, booking, and holding areas" removed (strategy doc R2: depends on whether freestanding furniture is permitted). No "freestanding" bullet, since the Anchor tables bolt to the floor.',
 'cell':'Second sentence rewritten (was "...where furniture has to be safe, secure, and hard to damage or hide contraband in."). Now one sentence in your 86484 style. Bullets unchanged.',
 'storage':'Changed to the same "is designed..." style. Bullets unchanged.',
 'food':'Changed to the same "is designed..." style. Bullets unchanged.',
 'janitorial':'Changed to the same "is designed..." style ("must withstand heavy daily use"). Bullets unchanged.',
 'hardware':'Changed to the same "is designed..." style. "hard to use as a weapon or ligature point" reworded to "reduce ligature and weapon risks". Bullets unchanged.'}
I=[('h1','ADS Cortech: Applications and About Cortech by Product Group'),
 ('p','December 4, 2026. This tab lists which products share each Applications section. Every product also gets the same About Cortech section. The wording follows the ADS Norix and Cortech rewrite strategy document (Tab 2: R1, R2, D4, D5). Products marked (live) were published on ADS on December 3; their pages will be updated to the new wording after your OK. The individual product tabs stay for the other per-product notes (weights, variants, images).'),
 ('h2','About Cortech (all products, no change)'),
 ('h3','[H2] About Cortech'),('p',ABOUT_CT)]
for n,k in enumerate(APPS,1):
    ps=[p for p in ALL if p['cat']==k]
    live=sum(p['tab'] in PUB for p in ps)
    I.append(('h2',f'Group {n}: {NAMES[k]} ({len(ps)} products, {live} live)'))
    I+=[('b1',p['tab']+(' (live)' if p['tab'] in PUB else '')) for p in ps]
    I.append(('p','**Applications for this group** (the product name goes in the first sentence):'))
    I+=apps_items(k,'[Product name]')
    I.append(('p','**What changed:** '+CHG[k]))
if __name__=='__main__':
    s=json.dumps(I,ensure_ascii=False)
    print('products',sum(1 for k,t in I if k=='b1' and not t.startswith(('Dayrooms','Visit','Dining','Inmate','Other','Single','Dorm','Mental','Juven','Intake','Cells','Kitch','Meal','Housing','Laundry'))))
    print('em dash' if '—' in s else 'no em dash')
    for k,t in I: print(k,t)
    if len(sys.argv)>1:
        R,txt=build(sys.argv[1],I); json.dump(R,open('req_grouped.json','w'),ensure_ascii=False); print('req',len(R))
