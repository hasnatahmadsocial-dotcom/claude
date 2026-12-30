# Massif NEW PRODUCTS (Dec 30, 2026): Andrew's Massif_Worksheet Sheet2 "add products 12/30/2026" (9 rows),
# COPY doc 13YRu3vn4Y__qxT8uU2GYYAM_3sx3wMqTX9hR8uwD2Ns, after "MOPC00013 - Elements Bib Military". None of these is on Anchortex yet.
# Sources: site6 (Massif pages Dec 30, _summary.txt), spec6 (tech sheets), pricelist/rows.json (2027 MSRP), site/pg_military-approvals.txt,
# images/massif-new (Massif photos). Andrew's Dec 30 rules: MD ends "GSA pricing available. Shop Anchortex."; OCP variant
# "OCP [restricted to US military]"; plain color names; sizes with "Regular"; base SKU without -01; approvals one per line.
# Run: python3 -I pm6.py | build <i> <tabId> -> req6_<i>.json | show <i>
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'pm5.py')).read().split('\n# ---------------- 1. Non-FR')[0])

GSA_END='GSA pricing available. Shop Anchortex.'
SHP_TAG='Military Clothing - Shirts and Pants'
def head6(d):
    sh=d['sheet']
    it=[('h1',d['tabh1']),
        ('p',f"Suggested URL (new page): {A}{d['handle']}"),
        ('p',"Manufacturer pages: "+', '.join(f'[{t}]({u})' for t,u in d['mfr'])),
        ('p',('Tech sheet: '+f'[{sh[0]}]({sh[1]})') if sh else 'Tech sheet: none on Massif\u2019s tech sheet page'),
        ('p',f"Worksheet (Sheet2): our SKU {d['our']}, Massif part {d['part']}, \u201c{d['wsname']}\u201d"),
        ('p',f"Version: **New product**. {d['vnote']}"),
        ('h2','Recommended H1 and Subtitle'),
        ('p','**H1:** '+d['h1']),
        ('p','**Subtitle:** '+d['sub']),
        ('h2','Product Description'),HDR]
    return it
def tail6(d):
    it=[('h2','Meta Title and Description'),
        ('p','**Meta title:** '+d['mt']),
        ('p','**Meta description:** '+d['md']),
        ('h2','Variants')]
    it+=[('p',x) for x in d['var_intro']]
    it+=[('b1',x) for x in d['variants']]
    it+=[('h2','Notes and Questions')]+[('n1',x) for x in d['notes']]
    return it
def content6(d,body): return head6(d)+body+tail6(d)
def price92(m): return f'{round(m*0.92+1e-9,2):,.2f}'
def money(m): return f'{m:,.2f}'
def md_len(d): return f'Meta description is {len(d["md"])} characters and ends with \u201c{GSA_END}\u201d (your Dec 30 rule).'
def prices(m): return f'Prices: compare-at ${money(m)} (2027 price list MSRP) and price ${price92(m)} (92%, like our other Massif pages). You can change them in your import. OK?'
def sku_note(s,n): return f'SKU: {s} on all {n} variants (base SKU without -01, -02, as you said for new variants).'
W2='Weight: 2 lb on every variant, like our other Massif shirts, pants, and jackets.'
def tag_note(extra=''): return f'Collections: vendor Massif (Massif collection) and the tag \u201c{SHP_TAG}\u201d.'+extra
VN6='Written new from Massif\u2019s product page and tech sheet: opening, H1, subtitle, metas, Applications, and About Massif; Massif\u2019s feature bullets kept; approvals one per line.'
CARE_FRS='Care: turn inside out, machine wash cold, tumble dry low heat; no chlorine bleach, fabric softener, or starch; do not dry clean'
CARE_UU='Care: wash inside out, machine wash warm with mild detergent, tumble dry low; no chlorine bleach, fabric softener, or starch; do not dry clean'
ARC='Meets or exceeds an 8 cal/cm\u00b2 arc rating for NFPA 70E PPE Category 2'
F1506='Meets the requirements of performance specification ASTM F1506'
STF_H='Safe-to-Fly (StF) approved by the Human Systems Division (HSD), AFLCMC/WNU, for all USAF fixed-wing (non-ejection) and rotary-wing aircraft (OCP)'
NAV_H='Approved by NAVAIR State of the Art Survival Items (SOASI) for helicopter, fixed-wing (non-ejection seat) aircrew as well as flight deck personnel/maintainers (Sage Green and NAVAIR Tan)'
SZ_SRL='Sizes: XS-3XL in Short, Regular, and Long'
SZ_WAIST='Waist sizes: 26-50 Regular, 30-40 Short, and 30-40 Long (even sizes)'
MSRP=dict(CW=375.22,CC=296.93,FJ=473.53,FP=513.42,FS=284.87,FPN=286.74,UB=427.50,UP=456.02,HP=540.76)
def pdesc(lst,extra=''): return 'Photos from Massif (1080\u00d71350 unless noted): '+'; '.join(lst)+'.'+(' '+extra if extra else '')+' Short alt text on each (name, color, view). OK?'

# ---------------- 1. Caldera Wind Shirt ----------------
CW=dict(handle='massif-caldera-wind-shirt-fr',our='M300280',part='MCMS00034S-SAGRNV2',wsname='Caldera Wind Shirt',
 mfr=[('Caldera Wind Shirt',P('caldera-wind-shirt')),AP],
 sheet=('Caldera Wind Shirt',U+'Caldera-Wind-Shirt-Tech-Sheet.pdf'),
 h1='Massif Caldera FR Wind Shirt, Sage Green \u2013 MCMS00034',
 sub='Lightweight Flame-Resistant Combat Shirt with Water-Repellent SABA\u00ae Fabric, NAVAIR and Coast Guard Approved, Made in the USA',
 mt='Massif Caldera FR Wind Shirt, Sage Green - Anchortex',
 md='Massif Caldera Wind Shirt: a lightweight flame-resistant quarter-zip combat shirt in Sage Green, approved by NAVAIR and the Coast Guard. '+GSA_END)
CW_BODY=[
 ('p','The **Massif Caldera\u00ae Wind Shirt** is a flame-resistant (FR) quarter-zip combat shirt made in the USA. Massif built it from its combat shirt design and SABA\u00ae fabric, a lightweight two-layer laminate with a Durable Water Repellent (DWR) treatment that stays highly breathable under armor and in layering systems. The knitted nylon face is smooth next to skin and quiet, and the Battleskin\u00ae torso adds breathability. Massif\u2019s FR fabrics with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae give 4-way stretch, wick sweat, and dry fast.'),
 ('b1','Quarter-zip combat shirt with inner storm fly and chin guard'),
 ('b1','High collar provides enhanced protection with knit lining'),
 ('b1','Offset shoulder seams to help alleviate chafing'),
 ('b1','Dual-shoulder Velcro\u00ae loop for MOS needs'),
 ('b1','Zipper closure low-profile upper sleeve pockets with mesh pocket bags'),
 ('b1','Internal elbow pad pockets for customizable function and ease of washing'),
 ('b1','Dual-compartment pen pocket on left forearm'),
 ('b1','Velcro\u00ae closure cuff tabs'),
 ('b1','Honeycomb print on the fabric face (latest version; same features and fit)'),
 ('b1',ASTM),
]+appr(NAV,USCG)+[
 ('b1',SZR),('b1','Color: Sage Green (MCMS00034S-SAGRNV2)'),('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'The Caldera Wind Shirt is a combat shirt for aircrew who want a light, breathable FR layer with a water-repellent finish, worn under body armor or a jacket. Internal elbow pad pockets, sleeve pockets, and a forearm pen pocket cover daily work. It is approved by NAVAIR SOASI for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel, and by the U.S. Coast Guard. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+ABOUT
CW_D=dict(CW,tab='MCMS00034 - Caldera Wind Shirt (New)',tabh1='MCMS00034: Massif Caldera Wind Shirt (New Product)',vnote=VN6,
 var_intro=[f'New page with options Size and Color: 7 variants, SKU M300280 on all, compare-at ${money(MSRP["CW"])} / price ${price92(MSRP["CW"])}, 2 lb.'],
 variants=['Sage Green: XS to 3XL Regular (7 variants)'],
 notes=[
 'Approvals: NAVAIR SOASI and the U.S. Coast Guard, from Massif\u2019s Caldera page and its approvals page (both list the Caldera Wind Shirt). The tech sheet lists only the flame-resistance spec.',
 'Sizes: XS-3XL, one length, written with \u201cRegular\u201d (your rule). Your price list marks the XS row \u201cnew - maybe add\u201d and the other 6 \u201cnew\u201d. I included XS because Massif sells it. OK?',
 'Honeycomb print: Massif\u2019s page says the latest version has a honeycomb print on the fabric face and the same features and fit. Massif still shows the older Caldera Windshirt (V1) on its site; this page is for the current version (MCMS00034).',
 sku_note('M300280',7),prices(MSRP['CW']),W2,tag_note(),md_len(CW),
 pdesc(['front, collar down (Caldera-Wind-Shirt-Collar-Down-1.png) as Massif-Caldera-Wind-Shirt-Sage-Green-Front-View.jpg'],'Massif has only this one photo of the current shirt (the other image on its page is an Altitude jacket fabric close-up).'),
 ])

# ---------------- 2. Cascade Combat Shirt ----------------
CC6=dict(handle='massif-cascade-combat-shirt-fr',our='M300416',part='MCMS10286NV-NAVY',wsname='Caldera Combat Shirt',
 mfr=[('Cascade Combat Shirt',P('cascade-combat-shirt'))],
 sheet=('Cascade Combat Shirt',U+'Cascade-Combat-Shirt-Tech-Sheet.pdf'),
 h1='Massif Cascade Combat FR Shirt, Navy or Sage Green \u2013 MCMS10286',
 sub='Flame-Resistant Quarter Zip Combat Shirt with a 4-Way Stretch Helium\u2122 Torso and Ripstop Sleeves, Made in the USA',
 mt='Massif Cascade Combat FR Shirt, Navy or Sage Green - Anchortex',
 md='Massif Cascade Combat Shirt: a flame-resistant quarter-zip combat shirt with a 4-way stretch Helium torso and ripstop sleeves, in Navy or Sage Green. '+GSA_END)
CC6_BODY=[
 ('p','The **Massif Cascade Combat\u2122 Shirt** is the newest of Massif\u2019s flame-resistant (FR) combat shirts, made in the USA. The torso is Massif\u00ae Helium\u2122 fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae for 4-way stretch and breathability, and the woven sleeves are Sigma 4 Star\u2122 Ripstop, which stays stable when wet. A high collar adds protection and cuts friction when you wear it with kit.'),
 ('b1','Quarter-zip combat shirt with inner storm fly and chin guard'),
 ('b1','High collar for enhanced protection'),
 ('b1','Offset shoulder seams to help alleviate chafing'),
 ('b1','Velcro\u00ae loop configuration: right and left sleeves with split loop for comfort'),
 ('b1','Zipper closure low-profile upper sleeve pockets with integrated pen pocket on left side'),
 ('b1','Mesh pocket bags for ventilation and drainage'),
 ('b1','Velcro\u00ae closure cuff tabs'),
 ('b1','Elastic thumb loops inside cuff'),
 ('b1','Flame-resistant Sigma 4 Star\u2122 Ripstop sleeves remain stable when wet'),
 ('b1','Breathable, durable Massif\u00ae Helium\u2122 torso with DuPont\u2122 Nomex\u00ae and Kevlar\u00ae provides 4-way stretch'),
 ('b1','Rapid dry times'),
 ('b1',ASTM),
 ('b1',SZR),('b1','Colors: Navy (MCMS10286NV-NAVY), Sage Green (MCMS10286S-SAGRN)'),('b1',USA),
 ('b1','Care: machine wash cold, tumble dry low; no bleach, liquid softener, or starch; do not dry clean'),
 ('h3','[H2] Applications'),
 ('p',f'The Cascade Combat Shirt is made to be worn with body armor and kit. The stretch torso breathes and moves with you, and the woven ripstop sleeves stand up to daily wear. Sleeve loops take MOS patches, and the upper sleeve pockets keep mission-critical information close. It comes in Navy and Sage Green. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+ABOUT
CC6_D=dict(CC6,tab='MCMS10286 - Cascade Combat Shirt (New)',tabh1='MCMS10286: Massif Cascade Combat Shirt (New Product)',vnote=VN6,
 var_intro=[f'New page with options Size and Color: 14 variants, SKU M300416 on all, compare-at ${money(MSRP["CC"])} / price ${price92(MSRP["CC"])} (same for both colors), 2 lb.'],
 variants=['Navy: XS to 3XL Regular (7 variants)','Sage Green: XS to 3XL Regular (7 variants)'],
 notes=[
 'Name: the worksheet says \u201cCaldera Combat Shirt\u201d, but MCMS10286 is the Cascade Combat Shirt on your price list, on Massif\u2019s page, and on its tech sheet. I used Cascade. OK?',
 'Colors: the worksheet gives the Navy part number (MCMS10286NV-NAVY), the first row on the price list. The price list and Massif also have Sage Green (MCMS10286S-SAGRN) at the same price, so I added it, as in your note to add the colors on the price list. OK, or Navy only?',
 'Approvals: Massif lists none for this shirt besides the flame-resistance spec, and it is not on Massif\u2019s approvals page.',
 'Fixed from Massif\u2019s text: \u201callieviate\u201d (tech sheet typo).',
 sku_note('M300416',14),prices(MSRP['CC']),W2,tag_note(),md_len(CC6),
 pdesc(['Navy front, back, mesh pocket, and pen pocket','Sage Green front, back, and pen pocket (Cascade-Combat-Shirt-<color>-<view>.png) as Massif-Cascade-Combat-Shirt-<Color>-<View>.jpg']),
 ])

# ---------------- 3. 2-Piece Flight Suit Jacket First Responder ----------------
FJ6=dict(handle='massif-2-piece-flight-suit-jacket-first-responder-fr',our='M300420',part='MJKT00089NV-NAVY',wsname='2-Piece Flight Suit Jacket - First Responder',
 mfr=[('2-Piece Flight Suit Jacket First Responder',P('2-piece-flight-suit-jacket-first-responder'))],
 sheet=('2-Piece Flight Suit First Responder',U+'Massif-2-Piece-Flight-Suit-%E2%80%94-First-Responder-Tech-Sheet.pdf'),
 h1='Massif 2-Piece FR Flight Suit Jacket First Responder, Navy \u2013 MJKT00089',
 sub='Flame-Resistant Flight Jacket for HEMS, Fire Aviation, and Law Enforcement Aircrews, Made in the USA',
 mt='Massif 2-Piece FR Flight Suit Jacket First Responder - Anchortex',
 md='Massif 2-Piece Flight Suit Jacket First Responder: a navy blue flame-resistant flight jacket for HEMS, fire aviation, and law enforcement aircrews. '+GSA_END)
FJ6_BODY=[
 ('p','The **Massif 2-Piece Flight Suit Jacket First Responder** is the flagship piece of Massif\u2019s First Responder Collection, made in the USA for HEMS, fire aviation, and law enforcement aircrews. Massif chose the true navy blue color from user feedback. The jacket is made from fully flame-resistant (FR) Sigma 4 Star\u2122 Ripstop with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae, and its mesh-lined pockets help with heat stress and dry quickly. A patented 3-point attachment system connects it to the matching pant, so you can move freely and stay covered in a flash fire.'),
 ('b1','Zippered flight suit jacket with patented 3-point attachment system that integrates with the matching Massif\u00ae flight suit pant or the Hellman Combat Pant'),
 ('b1','Modern athletic fit'),
 ('b1','High collar for enhanced protection'),
 ('b1','Name tape patch loop configured for Fire/HEMS/LE'),
 ('b1','Velcro\u00ae loop on chest and split loop on sleeves'),
 ('b1','Offset shoulder seams to help alleviate chafing'),
 ('b1','Zipper closure chest pockets'),
 ('b1','Zipper closure upper sleeve pockets with low-profile pen pocket'),
 ('b1','Articulated elbows for comfort and performance'),
 ('b1','Velcro\u00ae closure cuff tabs'),
 ('b1','Mesh upper sleeve pocket bags for ventilation and drainage'),
 ('b1',ASTM),
 ('b1',SZ_SRL),('b1','Color: Navy (MJKT00089NV-NAVY)'),('b1',USA),('b1',CARE_FRS),
 ('h3','[H2] Applications'),
 ('p',f'The First Responder flight jacket is made for HEMS, fire aviation, and law enforcement aircrews who need FR protection in a two-piece flight suit that moves with them. Wear it with the matching 2-Piece Flight Suit Pant First Responder or the Hellman Combat Pant; the 3-point attachment keeps jacket and pant together. The name tape loop is set up for fire, HEMS, and law enforcement patches. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+ABOUT
FJ6_D=dict(FJ6,tab='MJKT00089 - Flight Jacket First Responder (New)',tabh1='MJKT00089: Massif 2-Piece Flight Suit Jacket First Responder (New Product)',vnote=VN6,
 var_intro=[f'New page with options Size and Color: 21 variants, SKU M300420 on all, compare-at ${money(MSRP["FJ"])} / price ${price92(MSRP["FJ"])}, 2 lb.'],
 variants=['Navy: XS to 3XL in Short, Regular, and Long (21 variants)'],
 notes=[
 'Price: Massif\u2019s website still shows $450.98. The 2027 price list has $473.53, which I used for compare-at.',
 'Pant pairing: Massif\u2019s page says the jacket works with the Massif flight suit pant or the Hellman Combat Pant; the tech sheet says flight suit pants. I kept both, since you are adding both pants.',
 'Approvals: Massif lists only the flame-resistance spec for the First Responder jacket. Massif\u2019s approvals page says CBP Air and Marine Operations approved the \u201c2-Piece Flight Suit\u201d without naming a version, so I left it out.',
 'HEMS: Massif writes \u201cHEMS (Helicopter Emergency Management Services)\u201d. I used just \u201cHEMS\u201d, since the usual meaning is helicopter emergency medical services.',
 sku_note('M300420',21),prices(MSRP['FJ']),W2,tag_note(' Same as the flight jackets, where you OK\u2019d Shirts and Pants only.'),md_len(FJ6),
 pdesc(['navy front','front attachment points','back attachment point closed','back attachment point open','pen','pen pocket (2-Piece-Flight-Suit-...-1.png) as Massif-2-Piece-Flight-Suit-Jacket-First-Responder-Navy-<View>.jpg']),
 ])

# ---------------- 4. 2-Piece Flight Suit Pant First Responder (V3) ----------------
FP6=dict(handle='massif-2-piece-flight-suit-pant-first-responder-fr',our='M300423',part='MPNT00118NV-NAVYV3',wsname='2-Piece Flight Suit Pant - First Responder',
 mfr=[('2-Piece Flight Suit Pant (V3) First Responder',P('2-piece-flight-suit-pant-first-responder-fr-v3'))],
 sheet=('2-Piece Flight Suit First Responder',U+'Massif-2-Piece-Flight-Suit-%E2%80%94-First-Responder-Tech-Sheet.pdf'),
 h1='Massif 2-Piece FR Flight Suit Pant First Responder (V3), Navy \u2013 MPNT00118',
 sub='Flame-Resistant Flight Pant for HEMS, Fire Aviation, and Law Enforcement Aircrews, Made in the USA',
 mt='Massif 2-Piece FR Flight Suit Pant First Responder - Anchortex',
 md='Massif 2-Piece Flight Suit Pant First Responder (V3): a navy blue flame-resistant flight pant for HEMS, fire aviation, and law enforcement aircrews. '+GSA_END)
FP6_BODY=[
 ('p','The **Massif 2-Piece Flight Suit Pant First Responder (V3)** is the pant half of Massif\u2019s First Responder flight suit, made in the USA in true navy blue for HEMS, fire aviation, and law enforcement aircrews. It is made from fully flame-resistant (FR) Sigma 4 Star\u2122 Ripstop with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae. Its patented 3-point attachment system connects to the matching jacket for freedom of movement and coverage in a flash fire, and the mesh pocket bags help with heat stress and dry quickly.'),
 ('b1','Flight suit pant with patented 3-point attachment system that integrates with the matching Massif\u00ae flight suit jacket'),
 ('b1','Contoured waistband with integrated elastic for adaptive fit'),
 ('b1','Reinforced secure belt loops for superior durability'),
 ('b1','Extended fly zipper for bladder relief in flight'),
 ('b1','Zipper closure calf pockets with bellows'),
 ('b1','Slot-button waistband closure for enhanced durability'),
 ('b1','Articulated knees'),
 ('b1','Snap closure knife pocket with webbing reinforced liner'),
 ('b1','Zipper closure Dual Entry\u2122 cargo pockets with bellows'),
 ('b1','Mesh hand and cargo pocket bags for ventilation and drainage'),
 ('b1','Zippered leg gussets for donning and doffing over boots'),
 ('b1',ASTM),
 ('b1',SZ_SRL),('b1','Color: Navy (MPNT00118NV-NAVYV3)'),('b1',USA),('b1',CARE_FRS),
 ('h3','[H2] Applications'),
 ('p',f'The First Responder flight pant is worn with the matching 2-Piece Flight Suit Jacket First Responder by HEMS, fire aviation, and law enforcement aircrews. Zippered leg gussets let you pull it on and off over boots, the extended fly zipper is made for long flights, and the calf, cargo, and knife pockets keep gear within reach. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+ABOUT
FP6_D=dict(FP6,tab='MPNT00118 - Flight Pant First Responder (New)',tabh1='MPNT00118: Massif 2-Piece Flight Suit Pant First Responder V3 (New Product)',vnote=VN6,
 var_intro=[f'New page with options Size and Color: 21 variants, SKU M300423 on all, compare-at ${money(MSRP["FP"])} / price ${price92(MSRP["FP"])}, 2 lb.'],
 variants=['Navy: XS to 3XL in Short, Regular, and Long (21 variants)'],
 notes=[
 'Version: your price list part is MPNT00118NV-NAVYV3, and Massif\u2019s page is the V3 pant, so the H1 says (V3).',
 'Price: Massif\u2019s website still shows $488.97. The 2027 price list has $513.42, which I used for compare-at.',
 'Features: I used Massif\u2019s V3 page. The tech sheet also lists a bias-cut gusset, which the V3 page does not, so I left it out. The tech sheet also prints the pant part number as \u201c#MJKT00118\u201d (typo for MPNT00118).',
 'Approvals: Massif lists only the flame-resistance spec for the First Responder pant (same as the jacket).',
 sku_note('M300423',21),prices(MSRP['FP']),W2,tag_note(),md_len(FP6),
 pdesc(['navy front','back','front attachment','back attachment (2-Piece-Flight-Suit-Pant-First-Responder-Navy-<view>.png) as Massif-2-Piece-Flight-Suit-Pant-First-Responder-Navy-<View>.jpg']),
 ])

# ---------------- 5. Massif Field Shirt ----------------
FS6=dict(handle='massif-field-shirt-fr',our='M300435',part='MSRT00072O-OCP',wsname='Massif Field Shirt',
 mfr=[('Massif Field Shirt',P('massif-field-shirt'))],
 sheet=('Massif Field Shirt + Pant',U+'Massif%C2%AE-Field-Shirt-Pant.pdf'),
 h1='Massif FR Field Shirt, OCP \u2013 MSRT00072',
 sub='Lightweight Flame-Resistant OCP Field Shirt Designed for Air Force Special Operations, Made in the USA',
 mt='Massif Field Shirt, Flame-Resistant OCP Uniform Shirt - Anchortex',
 md='Massif Field Shirt: a lightweight flame-resistant OCP shirt with Kevlar and Nomex, designed for Air Force Special Operations. '+GSA_END)
FS6_BODY=[
 ('p','The **Massif Field Shirt** is a lightweight, durable flame-resistant (FR) shirt that Massif designed for Air Force Special Operations. It is made in the USA from Sigma 4 Star\u2122 fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae, and built for mobility, with plenty of usable pockets and a concealed mesh back panel for airflow.'),
 ('b1','Dual-entry zippered chest pockets with mesh lining'),
 ('b1','Forearm pen pocket'),
 ('b1','Zippered shoulder pockets'),
 ('b1','Concealed zippered front opening'),
 ('b1','Hook and loop cuff placket and wrist adjustment'),
 ('b1','Concealed mesh back panel for ventilation'),
 ('b1',ASTM),
 ('b1','Sizes: XS-XL Short, XS-2XL Regular, and S-2XL Long'),('b1','Color: OCP (MSRT00072O-OCP)'),('b1',OCPR),('b1',USA),
 ('h3','[H2] Applications'),
 ('p',f'The Field Shirt is made for Air Force Special Operations and other OCP users who want a lightweight FR uniform shirt that moves with them. The concealed mesh back panel lets air through, and the chest, shoulder, and forearm pockets keep small gear handy. Wear it with the matching Massif Field Pant. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
FS6_D=dict(FS6,tab='MSRT00072 - Field Shirt (New)',tabh1='MSRT00072: Massif Field Shirt (New Product)',vnote=VN6+' OCP FAQ added.',
 var_intro=[f'New page with options Size and Color: 16 variants, SKU M300435 on all, compare-at ${money(MSRP["FS"])} / price ${price92(MSRP["FS"])}, 2 lb.'],
 variants=[f'{OCPV}: XS-XL Short (5), XS-2XL Regular (6), S-2XL Long (5)'],
 notes=[
 'Sizes: your price list has 16 sizes (above). Massif\u2019s website also sells 2XL Short and 3XL Short (18). I used the price list. Add the 2 extra sizes?',
 'Features: Massif\u2019s Field Shirt page and its Field Shirt + Pant tech sheet list different features. The tech sheet\u2019s list is word for word the Utility Uniform Blouse list (stacked chest pockets with Velcro\u00ae flap, rollable sleeves, hem vent), so I think it is a copy error, and I used the product page. OK, or should we ask Massif?',
 'Air Force Special Operations: from the tech sheet (\u201cdesigned specifically for Air Force Special Operations\u201d). It is a design note, not an approval; Massif lists no approvals for the Field Shirt besides the flame-resistance spec.',
 'Care: Massif\u2019s page and tech sheet have no care instructions, so I left care out (as on the IWOL pant).',
 sku_note('M300435',16),prices(MSRP['FS']),W2,tag_note(),md_len(FS6),
 pdesc(['front and back (massif_field_shirt_ocp-3657_1.jpg, massif_field_shirt_ocp_3695-edit.jpg, 1250\u00d71000) as Massif-Field-Shirt-OCP-Front-View.jpg and -Back-View.jpg']),
 ])

# ---------------- 6. Massif Field Pant ----------------
FPN=dict(handle='massif-field-pant-fr',our='M300460',part='MPNT00085O-OCP',wsname='Massif Field Pants',
 mfr=[('Massif Field Pant',P('massifr-field-pant-fr-locp'))],
 sheet=('Massif Field Shirt + Pant',U+'Massif%C2%AE-Field-Shirt-Pant.pdf'),
 h1='Massif FR Field Pant, OCP \u2013 MPNT00085',
 sub='Lightweight Flame-Resistant OCP Field Pant Designed for Air Force Special Operations, Made in the USA',
 mt='Massif Field Pant, Flame-Resistant OCP Uniform Pant - Anchortex',
 md='Massif Field Pant: a lightweight flame-resistant OCP pant with Kevlar and Nomex, designed for Air Force Special Operations. '+GSA_END)
FPN_BODY=[
 ('p','The **Massif Field Pant** is a lightweight, durable flame-resistant (FR) pant that Massif designed for Air Force Special Operations, as the match for the Massif Field Shirt. It is made in the USA from Sigma 4 Star\u2122 fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae, and built for mobility and everyday utility.'),
 ('b1','Rigger belt compatible'),
 ('b1','Zippered back pockets'),
 ('b1','Mesh lined hand pockets'),
 ('b1','Dual Entry\u2122 zippered cargo pockets with mesh lining'),
 ('b1','Thigh cargo and calf pocket'),
 ('b1',ASTM),
 ('b1','Sizes: XS-XL Short, XS-2XL Regular, and S-2XL Long'),('b1','Color: OCP (MPNT00085O-OCP)'),('b1',OCPR),('b1',USA),
 ('h3','[H2] Applications'),
 ('p',f'The Field Pant is made for Air Force Special Operations and other OCP users who want a lightweight FR uniform pant with room to move. It takes a rigger belt, and the cargo, thigh, calf, and back pockets carry what you need for the day. Wear it with the matching Massif Field Shirt. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
FPN_D=dict(FPN,tab='MPNT00085 - Field Pant (New)',tabh1='MPNT00085: Massif Field Pant (New Product)',vnote=VN6+' OCP FAQ added.',
 var_intro=[f'New page with options Size and Color: 16 variants, SKU M300460 on all, compare-at ${money(MSRP["FPN"])} / price ${price92(MSRP["FPN"])}, 2 lb.'],
 variants=[f'{OCPV}: XS-XL Short (5), XS-2XL Regular (6), S-2XL Long (5)'],
 notes=[
 'Sizes: the same 16 on your price list and on Massif\u2019s website.',
 'Features: as with the shirt, the Field Shirt + Pant tech sheet lists the Utility Uniform Pant features (slot-button waistband, bias-cut gusset, cartridge pockets). I used Massif\u2019s Field Pant page. OK?',
 'Fabric: Massif\u2019s pant page says only \u201ccutting-edge fabrics\u201d; the tech sheet says the shirt and pant are Sigma 4 Star\u2122 with Kevlar\u00ae and Nomex\u00ae. I used the tech sheet.',
 'Name: Massif\u2019s page URL and title end \u201cLOCP\u201d. Your price list and the tech sheet say OCP, so I used OCP.',
 'Care: none on Massif\u2019s page or tech sheet, so left out.',
 sku_note('M300460',16),prices(MSRP['FPN']),W2,tag_note(),md_len(FPN),
 pdesc(['front (massif_field_pant_ocp_3845-web_crop_15_1.jpg, 1250\u00d71000) as Massif-Field-Pant-OCP-Front-View.jpg'],'Massif has only this one photo.'),
 ])

# ---------------- 7. Utility Uniform Blouse (V2) ----------------
UB=dict(handle='massif-utility-uniform-blouse-fr',our='M300496',part='MSRT00099O-OCP',wsname='Massif Utility Uniform Blouse V2',
 mfr=[('Massif Utility Uniform Blouse (V2)',P('massif-utility-uniform-blouse-v2-fr'))],
 sheet=('Massif Utility Uniform',U+'Massif%C2%AE-Utility-Uniform-Tech-Sheet.pdf'),
 h1='Massif Utility Uniform FR Blouse (V2), OCP \u2013 MSRT00099',
 sub='Flame-Resistant, Arc-Rated OCP Uniform Blouse for NFPA 70E PPE Category 2 (8 cal/cm\u00b2), Made in the USA',
 mt='Massif Utility Uniform FR Blouse V2, OCP, Arc Rated - Anchortex',
 md='Massif Utility Uniform Blouse (V2): a flame-resistant OCP uniform blouse in 7 oz FR sateen, rated 8 cal/cm\u00b2 for NFPA 70E PPE Category 2. '+GSA_END)
UB_BODY=[
 ('p','The **Massif Utility Uniform Blouse (V2)** is a flame-resistant (FR), arc-rated uniform blouse made in the USA for hard work around heavy machinery and tools. Its 7 oz Resilient Woven FR Sateen meets or exceeds an 8 cal/cm\u00b2 arc rating for PPE Level 2. Massif cut it to stay breathable and comfortable whether you are moving or seated.'),
 ('b1','Fully flame-resistant concealed zipper uniform blouse with draft flap'),
 ('b1','Velcro\u00ae loop on chest and split loop on sleeves'),
 ('b1','Stacked dual chest pockets with zipper closure and Velcro\u00ae flap'),
 ('b1','Zipper closure low-profile upper sleeve pockets'),
 ('b1','Mesh pocket bags for ventilation and drainage'),
 ('b1','Back mesh vent for added ventilation'),
 ('b1','Articulated elbows for enhanced performance and comfort'),
 ('b1','Dual-compartment pen pocket at lower left sleeve'),
 ('b1','Rollable sleeves with adjustable slot button cuff closures'),
 ('b1','Hem vent for improved range of motion'),
 ('b1','7 oz Resilient Woven FR Sateen fabric'),
 ('b1','Specs:'),('b2',ASTM),('b2',F1506),('b2',ARC),
 ('b1',SZ_SRL),('b1','Color: OCP (MSRT00099O-OCP)'),('b1',OCPR),('b1',USA),('b1',CARE_UU),
 ('h3','[H2] Applications'),
 ('p',f'The Utility Uniform Blouse is made for OCP personnel who work in harsh conditions around heavy machinery and tools and need both flame resistance and an arc rating. It meets NFPA 70E PPE Category 2 at 8 cal/cm\u00b2. Rollable sleeves, a back mesh vent, and a hem vent keep it comfortable through a long shift. Wear it with the matching Massif Utility Uniform Pant (V3). Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
UB_D=dict(UB,tab='MSRT00099 - Utility Uniform Blouse (New)',tabh1='MSRT00099: Massif Utility Uniform Blouse V2 (New Product)',vnote=VN6+' OCP FAQ added.',
 var_intro=[f'New page with options Size and Color: 21 variants, SKU M300496 on all, compare-at ${money(MSRP["UB"])} / price ${price92(MSRP["UB"])}, 2 lb.'],
 variants=[f'{OCPV}: XS to 3XL in Short, Regular, and Long (21 variants)'],
 notes=[
 'Specs: ASTM F1506 and the NFPA 70E PPE Category 2 arc rating are on Massif\u2019s blouse page and the Utility Uniform tech sheet. Massif writes both \u201cPPE Level 2\u201d and \u201cNFPA 70E PPE Category 2\u201d; I used Category 2 in the specs, the term NFPA 70E uses.',
 'Approvals: Massif lists no service approvals for the Utility Uniform, only the specs above.',
 sku_note('M300496',21),prices(MSRP['UB']),W2,tag_note(),md_len(UB),
 pdesc(['front and back (Utility-Unform-Jacket-OCP-Front.png, Utility-Uniform-Jacket-OCP-Back.png) as Massif-Utility-Uniform-Blouse-OCP-Front-View.jpg and -Back-View.jpg']),
 ])

# ---------------- 8. Utility Uniform Pant (V3) ----------------
UP=dict(handle='massif-utility-uniform-pant-fr',our='M300500',part='MPNT10328O-OCP',wsname='Massif Utility Uniform Pant V3',
 mfr=[('Massif Utility Uniform Pant (V3)',P('utility-uniform-pant-v3'))],
 sheet=('Massif Utility Uniform',U+'Massif%C2%AE-Utility-Uniform-Tech-Sheet.pdf'),
 h1='Massif Utility Uniform FR Pant (V3), OCP \u2013 MPNT10328',
 sub='Flame-Resistant, Arc-Rated OCP Uniform Pant in Numeric Waist Sizes, NFPA 70E PPE Category 2, Made in the USA',
 mt='Massif Utility Uniform FR Pant V3, OCP, Arc Rated - Anchortex',
 md='Massif Utility Uniform Pant (V3): a flame-resistant OCP uniform pant in 7.5 oz FR twill, rated 8 cal/cm\u00b2 for NFPA 70E PPE Category 2. '+GSA_END)
UP_BODY=[
 ('p','The **Massif Utility Uniform Pant (V3)** is the flame-resistant (FR), arc-rated pant that matches the Massif Utility Uniform Blouse, made in the USA for hard work around heavy machinery and tools. Its 7.5 oz Resilient FR Twill meets or exceeds an 8 cal/cm\u00b2 arc rating for PPE Level 2, and numeric waist sizing gives a precise fit.'),
 ('b1','Fully flame-resistant uniform pants with a contoured waistband'),
 ('b1','Numeric sizing for precision fit'),
 ('b1','Reinforced secure belt loops for superior durability'),
 ('b1','Slot-button waistband closure for enhanced durability'),
 ('b1','Bias-cut gusset for maximum range of motion'),
 ('b1','Zipper closure Dual Entry\u2122 cargo pockets with bellows'),
 ('b1','Quarter-top hand pockets'),
 ('b1','Mesh hand and cargo pocket bags for ventilation and drainage'),
 ('b1','Velcro\u00ae closure cartridge pockets'),
 ('b1','Zipper closure back seat pockets'),
 ('b1','7.5 oz Resilient FR Twill fabric'),
 ('b1','Specs:'),('b2',ASTM),('b2',F1506),('b2',ARC),
 ('b1',SZ_WAIST),('b1','Color: OCP (MPNT10328O-OCP)'),('b1',OCPR),('b1',USA),('b1',CARE_UU),
 ('h3','[H2] Applications'),
 ('p',f'The Utility Uniform Pant is made for OCP personnel who work in harsh conditions around heavy machinery and tools and need flame resistance with an arc rating of 8 cal/cm\u00b2 (NFPA 70E PPE Category 2). The bias-cut gusset gives room to move, and the cargo, cartridge, and back pockets carry tools and small gear. Wear it with the matching Massif Utility Uniform Blouse (V2). Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
UP_D=dict(UP,tab='MPNT10328 - Utility Uniform Pant (New)',tabh1='MPNT10328: Massif Utility Uniform Pant V3 (New Product)',vnote=VN6+' OCP FAQ added.',
 var_intro=[f'New page with options Size and Color: 25 variants, SKU M300500 on all, compare-at ${money(MSRP["UP"])} / price ${price92(MSRP["UP"])}, 2 lb. Size values like \u201c32 Regular\u201d, the same pattern as \u201cXS Regular\u201d on our other pages.'],
 variants=[f'{OCPV}: waist 26-50 Regular (13), 30-40 Short (6), 30-40 Long (6), even sizes'],
 notes=[
 'Sizes: the same 25 on your price list and on Massif\u2019s website.',
 'Specs: Massif\u2019s pant page lists only the ASTM D6413/F2302 spec and the arc rating in the features. The Utility Uniform tech sheet (blouse and pant together) adds ASTM F1506 and NFPA 70E PPE Category 2, so I used the same spec bullets as the blouse. OK?',
 'Approvals: none listed by Massif, only the specs above.',
 sku_note('M300500',25),prices(MSRP['UP']),W2,tag_note(),md_len(UP),
 pdesc(['front and back (Utility-Uniform-pant-OCP-Front.png, Utility-Uniform-Pant-OCP-Back.png) as Massif-Utility-Uniform-Pant-OCP-Front-View.jpg and -Back-View.jpg']),
 ])

# ---------------- 9. Hellman Combat Pant (V2) ----------------
HP=dict(handle='massif-hellman-combat-pant-fr',our='M300501',part='MPNT00053S-SAGRNV230',wsname='Hellman Combat Pant (w/Crye Knee Pad)',
 mfr=[('Hellman Combat Pant (V2)',P('hellman-combat-pant-v2-fr')),AP],
 sheet=('Hellman Combat Pant',U+'Hellman-Combat-Pant-Tech-Sheet.pdf'),
 h1='Massif Hellman FR Combat Pant (V2) with Crye Knee Pads \u2013 MPNT00053',
 sub='Flame-Resistant Aviation Combat Pant with 3-Point Flight Jacket Attachment, NAVAIR and Safe-to-Fly Approved, Made in the USA',
 mt='Massif Hellman FR Combat Pant with Crye Knee Pads - Anchortex',
 md='Massif Hellman Combat Pant (V2): a flame-resistant aviation combat pant with Crye Airflex knee pads, NAVAIR and Safe-to-Fly approved. '+GSA_END)
HP_BODY=[
 ('p','The **Massif Hellman Combat Pant (V2)** is a flame-resistant (FR) combat pant for aviation crews, made in the USA from fully flame-resistant Sigma 4 Star\u2122 Ripstop with DuPont\u2122 Nomex\u00ae and Kevlar\u00ae. It has the look and function of a modern combat pant, comes with Crye Airflex\u2122 knee pads, and its patented 3-point attachment system connects it to Massif\u00ae flight suit jackets.'),
 ('b1','Patented 3-point attachment system integrates with the matching Massif\u00ae flight suit jacket'),
 ('b1','Contoured waistband with integrated elastic for adaptive fit'),
 ('b1','Zipper closure Dual Entry\u2122 cargo pockets with bellows'),
 ('b1','Velcro\u00ae closure pleated cartridge pockets'),
 ('b1','Zipper closure flapped back pockets'),
 ('b1','Mesh-lined hand, cargo, and back pockets for ventilation and drainage'),
 ('b1','Bias-cut gusset for maximum range of motion'),
 ('b1','Velcro\u00ae and elastic knee straps for secure kneepad placement'),
 ('b1','Crye\u00ae Kneepad System integration with built-in drainage'),
 ('b1','Includes Crye Airflex\u2122 knee pads'),
 ('b1','Velcro\u00ae cuff tabs for adjustable hems'),
 ('b1','Reinforced secure belt loops for superior durability'),
 ('b1',ASTM),
]+appr(STF_H,NAV_H,USCG,CBP,DEA)+[
 ('b1','Sizes:'),('b2','Sage Green, NAVAIR Tan, OCP, and Navy: waist 26-50 Regular, 30-40 Short, and 30-40 Long (even sizes)'),('b2','Black: waist 28-44 Regular, 30-40 Short, and 30-40 Long (even sizes)'),
 ('b1','Colors: Sage Green (MPNT00053S-SAGRNV2), NAVAIR Tan (MPNT00053N-NVTANV2), OCP (MPNT00053O-OCPV2), Navy (MPNT00053NV-NAVYV2), Black (MPNT00053B-BLACKV2)'),
 ('b1',OCPR),('b1',USA),('b1',CARE_FRS),
 ('h3','[H2] Applications'),
 ('p',f'The Hellman Combat Pant is made for aircrews who want combat pant pockets and knee protection with their flight jacket. It attaches to Massif flight suit jackets, and the Crye Airflex knee pads fit the built-in kneepad system. It is approved by NAVAIR SOASI in Sage Green and NAVAIR Tan, Safe-to-Fly for USAF aircraft in OCP, and by the U.S. Coast Guard, CBP Air and Marine Operations, and the DEA. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
HP_D=dict(HP,tab='MPNT00053 - Hellman Combat Pant (New)',tabh1='MPNT00053: Massif Hellman Combat Pant V2 with Crye Knee Pads (New Product)',vnote=VN6+' OCP FAQ added.',
 var_intro=[f'New page with options Size and Color: 121 variants, SKU M300501 on all, compare-at ${money(MSRP["HP"])} / price ${price92(MSRP["HP"])} (same for every color), 2 lb. Size values like \u201c32 Regular\u201d.'],
 variants=['Sage Green: waist 26-50 Regular (13), 30-40 Short (6), 30-40 Long (6) = 25',
  'NAVAIR Tan: same 25 sizes','OCP [restricted to US military]: same 25 sizes','Navy: same 25 sizes',
  'Black: waist 28-44 Regular (9), 30-40 Short (6), 30-40 Long (6) = 21'],
 notes=[
 'Colors: the worksheet gives a Sage Green part number (MPNT00053S-SAGRNV230). The price list and Massif have 5 colors at the same price: Sage Green, NAVAIR Tan, OCP, Navy, and Black. I added all 5, as in your note to add the colors on the price list. OK, or Sage Green only? If Sage Green only, I will take out the Safe-to-Fly line (it is for OCP) and change the subtitle and meta description.',
 'Approvals: Safe-to-Fly, NAVAIR SOASI, Coast Guard, CBP AMO, and DEA are on Massif\u2019s Hellman page and its approvals page. The tech sheet says Safe-to-Fly in the OCP colorway, so I added \u201c(OCP)\u201d. For NAVAIR, Massif\u2019s page says Sage Green and Tan; the tech sheet says Sage Green, NVTan, and OCP. I used the product page (Sage Green and NAVAIR Tan). OK?',
 'Knee pads: the tech sheet says \u201cIncludes Crye Airflex\u2122 Knee Pads\u201d and your price list name is \u201cHellman Combat Pant (w/Crye Knee Pad)\u201d, so the H1 says with Crye knee pads. Massif\u2019s page title just says Hellman Combat Pant (V2).',
 'Navy: Massif shows the Navy Hellman as part of its First Responder line (photos named \u201cFirst Responder Navy\u201d). It pairs with the new 2-Piece Flight Suit Jacket First Responder.',
 'Name of the color: Massif writes \u201cNVTAN\u201d; I used \u201cNAVAIR Tan\u201d, as on our other Massif pages.',
 sku_note('M300501',121),prices(MSRP['HP']),W2,tag_note(),md_len(HP),
 pdesc(['for each color: front without pads, front with pads, and back (Black, NAVAIR Tan, OCP, Sage Green, Navy)','plus Sage Green left and right side pockets and the OCP knee pad close-up; 18 photos in all (Hellman-Combat-Pant-<color>-<view>.png) as Massif-Hellman-Combat-Pant-<Color>-<View>.jpg'],'If you want fewer, I suggest front with pads and back for each color (10).'),
 ])

APPS_START=APPS_START+('The Caldera Wind Shirt is','The Cascade Combat Shirt is','The First Responder flight','The Field Shirt is','The Field Pant is','The Utility Uniform','The Hellman Combat Pant is')
ALL6=[(CW_D,CW_BODY),(CC6_D,CC6_BODY),(FJ6_D,FJ6_BODY),(FP6_D,FP6_BODY),(FS6_D,FS6_BODY),(FPN_D,FPN_BODY),(UB_D,UB_BODY),(UP_D,UP_BODY),(HP_D,HP_BODY)]
PAGES6=[(d,content6(d,b)) for d,b in ALL6]

def checks6():
    global PAGES2
    PAGES2=PAGES6; bad=checks2()
    for d,items in PAGES6:
        if not d['md'].endswith(GSA_END): print('MD END',d['tab']);bad+=1
        txt=' '.join(plain(m) for k,m in items)
        for w in ('placeholder','\u2014',"'"):
            if w in txt: print('BAD',w,d['tab']);bad+=1
        if '- Anchortex' in d['h1']: print('H1 brand',d['tab']);bad+=1
    print('ISSUES6',bad)

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        i=int(sys.argv[2]); tab=sys.argv[3]
        R,text=build_nested(tab,PAGES6[i][1])
        json.dump(R,open(os.path.join(HERE,f'req6_{i}.json'),'w'),ensure_ascii=True)
        print('requests',len(R),'chars',len(text))
    elif len(sys.argv)>1 and sys.argv[1]=='show':
        for k,t in PAGES6[int(sys.argv[2])][1]: print(k,'|',t)
    else:
        checks6()
