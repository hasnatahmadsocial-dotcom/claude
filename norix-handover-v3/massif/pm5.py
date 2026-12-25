# Massif batch 5 (Dec 25, 2026): jackets, pants, bibs (15 live pages -> 14 tabs; the 2 NAVAIR Elements Jacket pages merged),
# COPY doc 13YRu3vn4Y__qxT8uU2GYYAM_3sx3wMqTX9hR8uwD2Ns. Same format as pm4.py.
# Sources: site5 (Massif pages), spec5 + spec (tech sheets), live5 (Anchortex JSON + pages Dec 25), pricelist/rows.json,
# site/pg_military-approvals.txt. Run: python3 -I pm5.py | build <i> <tabId> -> req5_<i>.json | show <i>
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'pm4.py')).read().split('\nAPPS_START=APPS_START+')[0])

def head(d):
    sh=d['sheet'] if isinstance(d['sheet'],list) else [d['sheet']]
    lab='Tech sheets: ' if len(sh)>1 else 'Tech sheet: '
    it=[('h1',d['tabh1']),
        ('p',f"Product URL: [{A}{d['handle']}]({A}{d['handle']})"),
        ('p',"Manufacturer pages: "+', '.join(f'[{t}]({u})' for t,u in d['mfr'])),
        ('p',lab+', '.join(f'[{t}]({u})' for t,u in sh)),
        ('p',f"Version: **{d['version']}**. {d['vnote']}"),
        ('h2','Recommended H1 and Subtitle'),
        ('p','**H1:** '+d['h1']),
        ('p','**Subtitle:** '+d['sub']),
        ('p','Current H1: '+d['cur_h1']),
        ('p','Current subtitle: '+d['cur_sub']),
        ('h2','Revised Product Description'),HDR]
    return it

U=M+'wp-content/uploads/2025/03/'
TM='\u2122'; R_='\u00ae'
def P(slug): return M+'product/'+slug+'/'
AP=('Military approvals',M+'military-approvals/')
KN_B='Constructed with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber, the first flame-resistant fiber selected for use in military uniforms'
BSX='Fully flame-resistant 4-way stretch Massif\u00ae Battleshield X\u00ae softshell fabric featuring WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS, a highly water-resistant, 100% windproof, and very breathable membrane'
TRIPLE='Triple-layer fabric construction with a fleece-lined interior, abrasion-resistant exterior, and a windproof, water-resistant, and breathable membrane'
FLEECE='Fleece lining made from Massif\u00ae Flamestretch\u00ae with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber for flame resistance, durability, and comfort'
IFF='IFF with Velcro\u00ae concealment tab on upper left sleeve'
CBP='Approved for CBP Air and Marine Operations (AMO)'
IW1='Approved by U.S. Army and Army National Guard by PEO Soldier for Aviators and Combat Vehicle Crewmen'
IW2='Approved for AF ground operators through the Airman Battle System-Ground (ABS-G) program'
IW3='Approved per AFCENT and MAJCOM programs'
SZ3='Sizes: XS-3XL in Short, Regular, and Long'; SZR='Sizes: XS-3XL Regular'
CARE_TAC='Care: machine wash warm, tumble dry delicate or lay flat to dry; no chlorine bleach or liquid softener; do not dry clean'
CARE_BSX='Care: machine wash warm separately on permanent press, tumble dry delicate or lay flat to dry; no chlorine bleach or fabric softener; do not iron or dry clean'
CARE_FS='Care: machine wash cold; no chlorine bleach, fabric softener, or starch; do not dry clean'
CARE_IW='Care: turn inside out, machine wash cold, tumble dry delicate or lay flat to dry; no bleach, bleach alternatives, starch, fabric softener, high heat, or iron; do not dry clean'
FAQ_Q='How do I verify that I am active duty U.S. military?'
FAQ_A='Use your military email address when you check out, or send us an email from your military email address. You can also email us a copy of your current military ID card.'
FAQ=[('h3','[H2] Frequently Asked Questions'),('p','**'+FAQ_Q+'**'),('p',FAQ_A)]
OCPV='OCP [restricted to US military]'
def prod(**k): k.setdefault('cur_sub',None); k.setdefault('cur_mt',None); k.setdefault('cur_md',CUR_MD); return k
def photos_same(n,desc): return f'Photos: {n} current photos ({desc}), kept.'
COLL_OUT='Collections: in Outerwear and Shirts and Pants. You OK\u2019d Outerwear only for the Elements jackets, so I suggest removing the Shirts and Pants tag. OK?'
VN='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; Made in the USA and care added from Massif.'
VN_OCP=VN+' OCP FAQ added.'

# ---------------- 1. Non-FR Quarter Zip Combat Shirt ----------------
NF=prod(handle='massif-mcms00078-non-fr-quarter-zip-combat-shirt',
 mfr=[('Non-FR Quarter Zip Combat Shirt',P('non-fr-quarter-zip-combat-shirt')),AP],
 sheet=('Non-FR Quarter Zip Combat Shirt',U+'Non-FR-Quarter-Zip-Combat-Shirt-Tech-Sheet.pdf'),
 h1='Massif Non-FR Quarter Zip Combat Shirt, OCP \u2013 MCMS00078',
 sub='Lightweight 4-Way Stretch Combat Shirt, Authorized for USAF and ANG Security Forces, Made in the USA',
 cur_h1='Massif MCMS00078 Non-FR Quarter Zip Combat Shirt',
 mt='Massif Non-FR Quarter Zip Combat Shirt, OCP - Anchortex',
 md='Massif Non-FR Quarter Zip Combat Shirt: a light, breathable 4-way stretch OCP combat shirt authorized for USAF and ANG Security Forces. Shop it at Anchortex, with GSA pricing.')
NF_BODY=[
 ('p','The **Massif Non-FR Quarter Zip Combat Shirt** is the non-flame-resistant version of the combat shirt that put Massif on the map. It is made in the USA from lightweight, proprietary Massif\u00ae fabrics with 4-way stretch that let air through, reduce chafing, wick sweat away, and dry fast without giving up durability.'),
 ('b1','High collar with inner storm fly and chin guard for enhanced protection'),
 ('b1','Offset shoulder seams to help alleviate chafing'),
 ('b1','Dual shoulder Velcro\u00ae loop for MOS needs'),
 ('b1','Zipper closure low-profile upper sleeve pockets'),
 ('b1','Velcro\u00ae closure cuff tabs and flapped dual-compartment forearm pen pockets'),
 ('b1','SuperFabric\u00ae reinforced elbows for protection and abrasion resistance'),
 ('b1','Non-FR garment'),
]+appr('Non-FR Combat Shirts authorized for USAF and ANG Security Forces personnel')+[
 ('b1',SZR),('b1','Color: OCP (MCMS00078O-OCP)'),('b1',OCPR),('b1',USA),
 ('b1','Care: machine wash warm; no bleach, fabric softener, or starch; do not dry clean'),
 ('h3','[H2] Applications'),
 ('p',f'The Non-FR Quarter Zip Combat Shirt is a light, breathable OCP shirt for long days when airflow matters, with sleeve pockets, pen pockets, and reinforced elbows for daily work. It is authorized for USAF and ANG Security Forces personnel. It is not flame resistant, so choose the Massif Advanced Quarter Zip Combat Shirt when your job calls for FR clothing. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
NF_D=dict(NF,tab='MCMS00078 - Non-FR Combat Shirt',tabh1='MCMS00078: Massif Non-FR Quarter Zip Combat Shirt (Partial Rewrite)',version='Partial rewrite',vnote=VN_OCP,
 var_intro=[f'Change: rename the Color value \u201cOCP - MCMS00078O-OCP\u201d to \u201c{OCPV}\u201d (your rule). Otherwise no change: 7 variants (XS-3XL Regular), $150.60 / compare-at $163.73, 2 lb.'],
 variants=[f'{OCPV}: XS to 3XL Regular (SKU M304757 on all 7)'],
 notes=[
 'Approval: matches Massif\u2019s page and its approvals page (\u201cNon-FR Combat Shirt authorized for USAF & ANG Security Forces personnel\u201d).',
 'Collections: in Outerwear and Shirts and Pants. You OK\u2019d Shirts and Pants only for the non-FR combat shirt (Approach tab), so I suggest removing the Outerwear tag. OK?',
 'Added: the non-FR line, the OCP restriction, Made in the USA / Berry, Massif\u2019s care instructions, and the OCP FAQ.',
 'SKUs: all 7 variants share M304757 (no -01, -02). Left as is.',
 md_note(NF),
 'Photos: 2 current photos (front, back, 600 px wide). Massif has the same 2 photos at 1080\u00d71350. Both current photos are over 500 px, so no change needed.',
 ])

# ---------------- 2. Elements Jacket NAVAIR (2 pages merged) ----------------
NJ=prod(handle='massif-mjkt00005-flame-resistant-elements-jacket-navair-w-battleshield-x',
 mfr=[('Sage Green with Battleshield X',P('navair-elements-jacket-battleshield')),('Coyote Tan',P('elements-jacket-navair')),AP],
 sheet=[('Sage Green',U+'Elements%E2%84%A2-Jacket-PANT-%E2%80%94-NAVAIR-Sage-Green-Tech-Sheet.pdf'),('Coyote Tan',U+'Elements%E2%84%A2-Jacket-PANT-%E2%80%94-NAVAIR-Coyote-Tan-Tech-Sheet.pdf')],
 h1='Massif Elements FR Jacket NAVAIR, Sage Green or Coyote Tan \u2013 MJKT00005',
 sub='Flame-Resistant Softshell Jacket for Navy and Marine Corps Aviators, NAVAIR Approved, Made in the USA',
 cur_h1='Massif MJKT00005 Elements Jacket - NAVAIR with Battleshield X Softshell (FR)',
 mt='Massif Elements Jacket NAVAIR, FR Softshell - Anchortex',
 md='Massif Elements Jacket NAVAIR: a flame-resistant softshell jacket for Navy and Marine Corps aviators, in Sage Green with Battleshield X or Coyote Tan. Shop it at Anchortex, with GSA pricing.')
NJ_BODY=[
 ('p','The **Massif Elements Jacket NAVAIR** is a flame-resistant (FR) softshell jacket designed for Navy and Marine Corps aviators and made in the USA with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. It comes in two versions with the same features. The Sage Green jacket is made from Massif\u2019s 4-way stretch Battleshield X\u00ae fabric with WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS. The Coyote Tan jacket has a triple-layer fabric with a fleece-lined interior, an abrasion-resistant exterior, and a windproof, water-resistant, breathable membrane.'),
 ('b1','Sage Green: fully flame-resistant 4-way stretch Massif\u00ae Battleshield X\u00ae softshell fabric featuring WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS, a windproof, water-resistant, breathable membrane'),
 ('b1','Coyote Tan: triple-layer fabric construction with a fleece-lined interior, abrasion-resistant exterior, and a windproof, water-resistant, and breathable membrane'),
 ('b1',KN_B),
 ('b1','Full zip jacket with inner storm fly/chin guard and fleece-lined collar'),
 ('b1','Velcro\u00ae loop configuration: Left chest and Right/Left Sleeves'),
 ('b1','Zipper closure hand and upper sleeve pockets'),
 ('b1','Upper sleeve right/left pen pockets with Velcro\u00ae closures'),
 ('b1','Velcro\u00ae closure left forearm flapped dual compartment pen pocket'),
 ('b1','Zipper closure right forearm pocket'),
 ('b1','Adjustable elastic drawcord bottom hem'),
 ('b1','Gusseted sleeve hems with Velcro\u00ae closure cuff tabs'),
 ('b1',IFF),('b1',ASTM),
 ('b1','Approvals, Sage Green with Battleshield X\u00ae:'),('b2',NAV),('b2',USCG),
 ('b1','Approvals, Coyote Tan:'),('b2',CBP),
 ('b1','Sizes and colors:'),
 ('b2','Sage Green (MJKT00005S-BSXSGNAVAIR): XS-3XL in Short, Regular, and Long'),
 ('b2','Coyote Tan (MJKT00005A-ABAFBNAVAIR): XS-3XL Regular'),
 ('b1',USA),
 ('b1','Care: machine wash warm (Sage Green separately on permanent press), tumble dry delicate or lay flat to dry; no chlorine bleach or fabric softener; do not iron or dry clean'),
 ('h3','[H2] Applications'),
 ('p',f'The Elements Jacket NAVAIR is made for Navy and Marine Corps aviators who need a warm, weather-resistant FR jacket. The Sage Green version with Battleshield X is NAVAIR SOASI approved for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel, and approved by the U.S. Coast Guard. The Coyote Tan version is approved for CBP Air and Marine Operations. It pairs with the matching Elements Pant NAVAIR, sold separately. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+ABOUT
NJ_D=dict(NJ,tab='MJKT00005 - Elements Jacket NAVAIR (Merged)',tabh1='MJKT00005: Massif Elements Jacket NAVAIR, Sage Green and Coyote Tan Merged (Partial Rewrite)',version='Partial rewrite, 2 pages merged',
 vnote='The Sage Green and Coyote Tan NAVAIR jacket pages merged into one page with both colors; new opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals per version.',
 var_intro=['Merge: keep the Sage Green page (product 7667488489708, 21 variants) and move the 7 Coyote Tan variants from the Coyote Tan page (6236449013948, massif-mjkt00005-flame-resistant-navair-elements-tactical-jacket). Both pages have the same price: $641.40 / compare-at $697.18. 28 variants, 2 lb. Rename the Color values to plain names: \u201cSage Green - MJKT00005S-BSXSG\u201d to \u201cSage Green\u201d, \u201cCoyote Tan - MJKT00005-ABAFB\u201d to \u201cCoyote Tan\u201d.'],
 variants=['Sage Green: XS-3XL in Short, Regular, and Long, 21 variants, as now (M304030-01 to -21)',
  'Coyote Tan: XS-3XL Regular, 7 variants (now M304717-01 to -07 on the Coyote Tan page). As in the flight pant merge, I suggest SKU M304030 (the kept page) on these 7. OK?'],
 notes=[
 'Merge: Massif sells two NAVAIR Elements Jackets with the same features and price (Sage Green with Battleshield X, and Coyote Tan). We have each on its own page with almost the same H1, so they compete in search. One page with both colors works like our Elements Pant NAVAIR page, which already has both colors.',
 'URL: the kept page\u2019s URL ends \u201c-navair-w-battleshield-x\u201d, which does not fit the Coyote Tan jacket. I suggest a new handle massif-elements-jacket-navair-fr with \u201cCreate URL redirect\u201d checked. The Coyote Tan page then goes to Draft (stock copied first) and needs a redirect to the new URL, which I cannot make. OK?',
 'Not merged: the Elements Jacket Tactical (Black, also MJKT00005) has a different fabric, fewer features, different approvals, and a lower price ($622.53). Massif sells it separately, so it has its own tab.',
 'Approvals: on Massif\u2019s approvals page, NAVAIR SOASI and the Coast Guard list the \u201cNAVAIR with Battleshield X\u201d jacket (Sage Green), and CBP AMO lists the Elements Jacket NAVAIR. Massif\u2019s Coyote Tan page lists only CBP AMO, like our Coyote Tan page. So each version shows its own approvals.',
 'IFF: Massif\u2019s Coyote Tan web page says IFF tabs on both sleeves; both NAVAIR tech sheets and our pages say upper left sleeve. I used the tech sheets.',
 'Care: the Sage Green care tab adds \u201cseparately on Perm Press\u201d and \u201cDo not iron\u201d; both are in one care line.',
 'Collections: the Sage Green page is in Outerwear and Shirts and Pants, the Coyote Tan page in Outerwear only. You OK\u2019d Outerwear only for the Elements jackets, so I suggest removing the Shirts and Pants tag. OK?',
 md_note(NJ),
 'Photos: 7 current photos (2 Sage Green and 5 Coyote Tan, all 1250\u00d71000). The 5 Coyote Tan photos move to the kept page with the variants (short alt text).',
 ])

# ---------------- 3. Elements Jacket Tactical ----------------
TJ=prod(handle='massif-mjkt00005-flame-resistant-elements-tactical-jacket',
 mfr=[('Elements Jacket Tactical',P('elements-jacket-tactical')),AP],
 sheet=('Elements Jacket + Pant Tactical',U+'Elements%E2%84%A2-Jacket-Pant-%E2%80%94-Tactical-Tech-Sheet.pdf'),
 h1='Massif Elements FR Jacket Tactical, Black \u2013 MJKT00005',
 sub='Triple-Layer Fleece-Lined Flame-Resistant Softshell Jacket, Coast Guard and CBP AMO Approved, Made in the USA',
 cur_h1='Massif MJKT00005 Elements Jacket - Tactical (FR)',
 mt='Massif Elements Jacket Tactical, Black FR Softshell - Anchortex',
 md='Massif Elements Jacket Tactical: a black flame-resistant softshell with a fleece-lined triple-layer fabric that keeps rain and snow out. Coast Guard approved. Shop it at Anchortex.')
TJ_BODY=[
 ('p','The **Massif Elements Jacket Tactical** is a black flame-resistant (FR) softshell jacket made in the USA with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. Its triple-layer fabric has a fleece-lined interior, an abrasion-resistant exterior, and a windproof, water-resistant, breathable membrane that keeps rain and snow out without trapping moisture. Massif built it from on-the-job feedback from its customers.'),
 ('b1',TRIPLE),('b1',KN_B),
 ('b1','Full zip jacket with inner storm fly/chin guard and fleece-lined collar'),
 ('b1','Zipper closure hand and upper sleeve pockets'),
 ('b1','Velcro\u00ae closure left forearm flapped pen pocket'),
 ('b1','Gusseted sleeve hems with Velcro\u00ae closure cuff tabs'),
 ('b1','Adjustable elastic drawcord bottom hem'),
 ('b1',ASTM),
]+appr(USCG,CBP)+[
 ('b1',SZR),('b1','Color: Black (MJKT00005B-BLACKEMBBK)'),('b1',USA),('b1',CARE_TAC),
 ('h3','[H2] Applications'),
 ('p',f'The Elements Jacket Tactical is a warm FR outer layer for cold, wet, and windy work, and its black color suits tactical and law enforcement teams. It is approved by the U.S. Coast Guard and by CBP Air and Marine Operations (AMO). It pairs with the matching Elements Pant Tactical, sold separately. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+ABOUT
TJ_D=dict(TJ,tab='MJKT00005 - Elements Jacket Tactical',tabh1='MJKT00005: Massif Elements Jacket Tactical (Partial Rewrite)',version='Partial rewrite',vnote=VN,
 var_intro=['No change: 7 variants (XS-3XL Regular, Black), M304711-01 to -07, $572.70 / compare-at $622.53. See note 2 about the weights.'],
 variants=['Black: XS to 3XL Regular (M304711-01 to -07)'],
 notes=[
 'Approvals: Coast Guard and CBP AMO match Massif\u2019s page and its approvals page (\u201cElements Jacket, Pant, and Bib - Tactical\u201d for the Coast Guard, \u201cElements Jacket - Tactical\u201d for CBP AMO).',
 'Weights: 5 variants are 31.22 lb and 2 are 41.35 lb, which looks wrong for a jacket (the other Elements jackets are 2 lb). I did not change them. Can you fix them in your import?',
 'Membrane: Massif\u2019s description tab says \u201cwaterproof\u201d, its top text and the tech sheet say \u201cwater-resistant\u201d. I used water-resistant.',
 COLL_OUT,
 md_note(TJ),
 'Photos: 1 current photo (1250\u00d71000). Massif has a back photo (1080\u00d71350). I suggest adding it with short alt text. OK?',
 ])

# ---------------- 4. Elements Pant Tactical ----------------
TP=prod(handle='massif-mpnt00001-flame-resistant-elements-tactical-pants',
 mfr=[('Elements Pant Tactical',P('elements-tactical-pant')),AP],
 sheet=TJ['sheet'],
 h1='Massif Elements FR Pant Tactical, Black \u2013 MPNT00001',
 sub='Triple-Layer Fleece-Lined Flame-Resistant Softshell Pants with Boot Zips, Coast Guard Approved, Made in the USA',
 cur_h1='Massif MPNT00001 Flame Resistant Elements Tactical Pants',
 mt='Massif Elements Pant Tactical, Black FR Softshell - Anchortex',
 md='Massif Elements Pant Tactical: black flame-resistant softshell pants with a fleece-lined triple-layer fabric, boot zips, and cargo pockets. Coast Guard approved. Shop them at Anchortex.')
TP_BODY=[
 ('p','The **Massif Elements Pant Tactical** is a pair of black flame-resistant (FR) softshell pants made in the USA with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. The triple-layer fabric has a fleece-lined interior, an abrasion-resistant exterior, and a windproof, water-resistant, breathable membrane that keeps rain and snow out without trapping moisture. The pants stretch well and are warm for their weight, so they keep bulk down and let you move. Knee-length zippers make them easy to pull on over a uniform, and lower-leg cargo pockets keep gear within reach.'),
 ('b1',TRIPLE),('b1',KN_B),
 ('b1','Elastic waistband pants with integrated adjustable webbing belt'),
 ('b1','Fleece-lined hand pockets with zipper closure'),
 ('b1','Velcro\u00ae closure bellowed lower leg cargo pockets for seated accessibility'),
 ('b1','Inner leg gusset for added comfort and movement'),
 ('b1','Welted zipper closure right back hip pocket'),
 ('b1','Knee-length inner donning/doffing zippers'),
 ('b1',ASTM),
]+appr(USCG)+[
 ('b1',SZR),('b1','Color: Black (MPNT00001B-BLACK)'),('b1',USA),('b1',CARE_TAC),
 ('h3','[H2] Applications'),
 ('p',f'Wear the Elements Pant Tactical as a warm FR outer layer for cold, wet, and windy work, over a uniform or a base layer. It is approved by the U.S. Coast Guard, and its black color suits tactical and law enforcement teams. It pairs with the matching Elements Jacket Tactical, sold separately. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+ABOUT
TP_D=dict(TP,tab='MPNT00001 - Elements Pant Tactical',tabh1='MPNT00001: Massif Elements Pant Tactical (Partial Rewrite)',version='Partial rewrite',vnote=VN,
 var_intro=['Change: rename the Color value \u201cBlack - MPNT00001B-BLACK\u201d to \u201cBlack\u201d (plain names, your rule). Otherwise no change: 7 variants (XS-3XL Regular), M304712-01 to -07, $574.30 / compare-at $624.29, 2 lb.'],
 variants=['Black: XS to 3XL Regular (M304712-01 to -07)'],
 notes=[
 'Approvals: our page also says CBP AMO. Massif\u2019s approvals page lists CBP AMO for the Elements Jacket Tactical and the Elements Jacket and Pant NAVAIR, not the Tactical pant, and Massif\u2019s pant page lists only the Coast Guard. So I left CBP AMO out. OK?',
 'Not merged with the Elements Pant NAVAIR (also MPNT00001): different fabric, features, approvals, and price, and Massif sells them separately.',
 'Collections: stays in Shirts and Pants (as now).',
 md_note(TP),
 'Photos: 2 current photos (front, back, 1250\u00d71000). No change.',
 ])

# ---------------- 5. Elements Pant NAVAIR ----------------
NP=prod(handle='massif-mpnt00001-flame-resistant-navair-elements-tactical-pants',
 mfr=[('Sage Green with Battleshield X',P('navair-elements-pant-battleshield')),('Coyote Tan',P('elementsandtrade-pant-navair-fr')),AP],
 sheet=NJ['sheet'],
 h1='Massif Elements FR Pant NAVAIR, Sage Green or Coyote Tan \u2013 MPNT00001',
 sub='Flame-Resistant Softshell Pants for Navy and Marine Corps Aviators, NAVAIR Approved, Made in the USA',
 cur_h1='Massif MPNT00001 Elements Pants - NAVAIR with Battleshield X Softshell Fabric (FR)',
 mt='Massif Elements Pant NAVAIR, FR Softshell Pants - Anchortex',
 md='Massif Elements Pant NAVAIR: flame-resistant softshell pants for Navy and Marine Corps aviators, in Sage Green with Battleshield X or Coyote Tan. Shop them at Anchortex, with GSA pricing.')
NP_BODY=[
 ('p','The **Massif Elements Pant NAVAIR** is a pair of flame-resistant (FR) softshell pants designed for Navy and Marine Corps aviators and made in the USA with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. The Sage Green pants are made from Massif\u2019s Battleshield X\u00ae fabric with WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS and a Massif Flamestretch\u00ae fleece lining. The Coyote Tan pants have a triple-layer fabric with a fleece-lined interior, an abrasion-resistant exterior, and a windproof, water-resistant, breathable membrane. Knee-length zippers make them easy to pull on over a uniform, and lower-leg cargo pockets keep gear within reach.'),
 ('b1','Sage Green: fully flame-resistant Massif\u00ae Battleshield X\u00ae softshell fabric featuring WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS, with a fleece lining made from Massif\u00ae Flamestretch\u00ae'),
 ('b1','Coyote Tan: triple-layer fabric construction with a fleece-lined interior, abrasion-resistant exterior, and a windproof, water-resistant, and breathable membrane'),
 ('b1',KN_B),
 ('b1','Elastic waistband pants with integrated adjustable webbing belt'),
 ('b1','Zippered front opening with storm fly'),
 ('b1','Welted zipper closure fleece lined hand pockets'),
 ('b1','Velcro\u00ae closure bellowed lower leg cargo pockets for seated accessibility'),
 ('b1','Inner leg gusset for added comfort and movement'),
 ('b1','Back hip pocket with zipper closure'),
 ('b1','Knee-length lower inner leg zippers to ease donning/doffing'),
 ('b1',ASTM),
 ('b1','Approvals, Sage Green with Battleshield X\u00ae:'),('b2',NAV),('b2',USCG),
 ('b1','Approvals, Coyote Tan:'),('b2',CBP),
 ('b1','Sizes and colors:'),
 ('b2','Sage Green (MPNT00001S-BSXSGNAVAIR): XS-3XL in Short, Regular, and Long'),
 ('b2','Coyote Tan (MPNT00001A-ABAFBNAVAIR): XS-3XL Regular'),
 ('b1',USA),
 ('b1','Care: machine wash warm (Sage Green separately on permanent press), tumble dry delicate or lay flat to dry; no chlorine bleach or fabric softener; do not iron or dry clean'),
 ('h3','[H2] Applications'),
 ('p',f'The Elements Pant NAVAIR is made for Navy and Marine Corps aviators who need warm, weather-resistant FR pants. The Sage Green version with Battleshield X is NAVAIR SOASI approved for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel, and approved by the U.S. Coast Guard. The Coyote Tan version is approved for CBP Air and Marine Operations. They pair with the matching Elements Jacket NAVAIR, sold separately. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+ABOUT
NP_D=dict(NP,tab='MPNT00001 - Elements Pant NAVAIR',tabh1='MPNT00001: Massif Elements Pant NAVAIR, Sage Green and Coyote Tan (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals per version; Made in the USA and care added from Massif.',
 var_intro=['Change: rename the Color values to plain names: \u201cCoyote Tan - MPNT00001A-ABAFBNAVAIR\u201d to \u201cCoyote Tan\u201d, \u201cSage Green - MPNT00001S-BSXSG\u201d to \u201cSage Green\u201d. Otherwise no change: 28 variants, $589.00 / compare-at $640.19. See note 2 about the weights.'],
 variants=['Coyote Tan: XS-3XL Regular (M304718-01 to -07)','Sage Green: XS-3XL in Short, Regular, and Long (M304718-08 to -28)'],
 notes=[
 'Approvals: our page lists NAVAIR SOASI and the Coast Guard for both colors. Massif\u2019s approvals page lists both for the \u201cNAVAIR with Battleshield X\u201d pant (Sage Green), and CBP AMO for the Elements Jacket and Pant NAVAIR; Massif\u2019s Coyote Tan page lists only CBP AMO. So each version shows its own approvals, as on the jacket tab.',
 'Weights: all 28 variants are 37.03 lb, which looks wrong for pants (other Elements pants are 2 lb). I did not change them. Can you fix them in your import?',
 'Care: the Sage Green care tab adds \u201cseparately on Perm Press\u201d and \u201cDo not iron\u201d; both are in one care line.',
 'Collections: stays in Shirts and Pants (as now).',
 md_note(NP),
 'Photos: 6 current photos (4 Coyote Tan 1250\u00d71000, 2 Sage Green 600\u00d7750). No change.',
 ])

# ---------------- 6. 2-Piece Flight Suit Jacket NAVAIR ----------------
FJ=prod(handle='massif-mjkt00062-2-piece-flight-suit-jacket-v2-navair-fr',
 mfr=[('Men\u2019s fit',P('2-piece-flight-suit-jacket-v2-navair-fr')),('Women\u2019s fit',P('2-piece-flight-suit-jacket-v2-navair-womens-fit-fr')),AP],
 sheet=[('Men\u2019s fit',U+'Massif-2-Piece-Flight-Suit-%E2%80%94-NAVAIR-Tech-Sheet.pdf'),('Women\u2019s fit',U+'Massif-2-Piece-Flight-Suit-%E2%80%94-NAVAIR-Womens-Fit-Tech-Sheet.pdf')],
 h1='Massif 2-Piece FR Flight Suit Jacket NAVAIR, Men\u2019s or Women\u2019s Fit \u2013 MJKT00062 / MJKT00064',
 sub='Flame-Resistant Ripstop Flight Jacket with Patented 3-Point Attachment, NAVAIR Approved, Made in the USA',
 cur_h1='Massif MJKT00062 2-Piece Flight Suit Jacket (V2) - NAVAIR (FR)',
 mt='Massif 2-Piece Flight Suit Jacket NAVAIR, FR - Anchortex',
 md='Massif 2-Piece Flight Suit Jacket NAVAIR: a flame-resistant ripstop flight jacket that attaches to the flight pant, in men’s or women’s fit. Shop it at Anchortex, with GSA pricing.')
FJ_BODY=[
 ('p','The **Massif 2-Piece Flight Suit Jacket NAVAIR** is the top half of Massif\u2019s two-piece flight suit for Navy and Marine Corps aircrew. It is made in the USA from flame-resistant Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae. A patented 3-point attachment system connects it to the flight suit pant, so you can move freely and stay covered in a flash fire. Mesh-lined pockets help with heat stress and dry fast. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Zippered flight suit jacket with patented 3-point attachment system, integrates with corresponding Massif\u00ae Flight Suit or Hellman Combat Pants'),
 ('b1','Modern athletic fit'),
 ('b1','High collar for enhanced protection'),
 ('b1','Offset shoulder seams to help alleviate chafing'),
 ('b1','Zipper closure chest and upper sleeve pockets with low-profile pen pocket'),
 ('b1','Velcro\u00ae loop on chest and split loop on sleeves'),
 ('b1','Articulated elbows for comfort and performance'),
 ('b1','Velcro\u00ae closure cuff tabs'),
 ('b1','Mesh upper sleeve pocket bags for ventilation and drainage'),
 ('b1',IFF),('b1',ASTM),
]+appr(NAV,USCG,CBP)+fit(MEN,'MJKT00062',SZ3[7:],'Sage Green (MJKT00062S-SAGRNV2), NAVAIR Tan (MJKT00062N-NVTANV2)')+fit(WOM,'MJKT00064',SZ3[7:],'Sage Green (MJKT00064S-SAGRNV2), NAVAIR Tan (MJKT00064N-NVTANV2)')+[
 ('b1',USA),('b1',CARE_FS),
 ('h3','[H2] Applications'),
 ('p',f'The 2-Piece Flight Suit Jacket NAVAIR is worn with a Massif flight suit pant by helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel. It is approved by NAVAIR SOASI for the U.S. Navy and U.S. Marine Corps, by the U.S. Coast Guard, and by CBP Air and Marine Operations (AMO), in men\u2019s and women\u2019s fits. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+ABOUT
FJ_D=dict(FJ,tab='MJKT00062 / MJKT00064 - Flight Jacket NAVAIR',tabh1='MJKT00062 / MJKT00064: Massif 2-Piece Flight Suit Jacket NAVAIR (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; women\u2019s fit added from your price list; Made in the USA and care added from Massif.',
 var_intro=['From your price list note \u201cadd variants for M304756\u201d (women\u2019s Sage Green and NAVAIR Tan). Add option Fit (Men\u2019s / Women\u2019s). Rename the Color values to plain names: \u201cSage Green - MJKT00062S-SAGRNV2\u201d to \u201cSage Green\u201d, \u201cNV Tan - MJKT00062N-NVTANV2\u201d to \u201cNAVAIR Tan\u201d. 84 variants, all $362.30 / compare-at $393.75, 2 lb (as now).'],
 variants=['Men\u2019s, Sage Green and NAVAIR Tan: 42 variants (21 sizes each), as now (SKU M304756 on all)',
  'Women\u2019s, Sage Green: 21 sizes, new, SKU M304756 (MJKT00064S-SAGRNV2)',
  'Women\u2019s, NAVAIR Tan: 21 sizes, new, SKU M304756 (MJKT00064N-NVTANV2)'],
 notes=[
 'Approvals: NAVAIR SOASI, Coast Guard, and CBP AMO match our page and Massif\u2019s men\u2019s page. Massif\u2019s approvals page lists NAVAIR and the Coast Guard for the \u201c2-Piece Flight Suit Jacket and Pant - NAVAIR version, men\u2019s and women\u2019s\u201d, and CBP AMO for the 2-Piece Flight Suit. Massif\u2019s women\u2019s page lists only the Coast Guard; I followed the approvals page.',
 'Name: Massif calls this jacket V2, and it has no NAVAIR V3. I left \u201cV2\u201d out of the H1 (as on the flight pant). URL unchanged.',
 'IFF: Massif\u2019s web page says both sleeves; the tech sheets and our page say upper left sleeve. I used the tech sheets.',
 'Collections: in Outerwear and Shirts and Pants. The flight pant moved to Shirts and Pants only (your OK), so I suggest the same here. OK?',
 md_note(FJ),
 'Photos: 4 current photos (600 px wide; the third is 600\u00d7397, under 500 px tall). Massif has 1080\u00d71350 photos: Sage Green and NAVAIR Tan front, back, pen pocket, and the women\u2019s Sage Green front. I suggest replacing the 600\u00d7397 photo with Massif\u2019s larger one and adding the women\u2019s front, with short alt text. OK?',
 ])

# ---------------- 7. 2-Piece Flight Suit Jacket Military ----------------
MJ=prod(handle='massif-mjkt00076-2-piece-flight-suit-jacket-v3-military-fr',
 mfr=[('Men\u2019s fit',P('2-piece-flight-suit-jacket-v3-military-fr')),('Women\u2019s fit',P('2-piece-flight-suit-jacket-v3-military-womens-fit-fr')),AP],
 sheet=[('Men\u2019s fit',U+'Massif-2-Piece-Flight-Suit-%E2%80%94-Military-Tech-Sheet.pdf'),('Women\u2019s fit',U+'Massif-2-Piece-Flight-Suit-%E2%80%94-Military-Womens-Fit-Tech-Sheet.pdf')],
 h1='Massif 2-Piece FR Flight Suit Jacket Military, Men\u2019s or Women\u2019s Fit \u2013 MJKT00076 / MJKT00074',
 sub='Flame-Resistant OCP Flight Jacket with Patented 3-Point Attachment for U.S. Air Force Aircrew, Made in the USA',
 cur_h1='Massif MJKT00076 2-Piece Flight Suit Jacket (V3) - Military (FR)',
 mt='Massif 2-Piece Flight Suit Jacket Military, OCP FR - Anchortex',
 md='Massif 2-Piece Flight Suit Jacket Military: a flame-resistant OCP flight jacket for U.S. Air Force aircrew, in men’s or women’s fit. Shop it at Anchortex, with GSA pricing.')
MJ_BODY=[
 ('p','The **Massif 2-Piece Flight Suit Jacket Military** is the top half of Massif\u2019s two-piece flight suit, the U.S. Air Force version in OCP. It is made in the USA from flame-resistant Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae. A patented 3-point attachment system connects it to the flight suit pant, so you can move freely and stay covered in a flash fire. Mesh-lined pockets help with heat stress and dry fast. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Zippered flight suit jacket with patented 3-point attachment system, integrates with corresponding Massif\u00ae Flight Suit or Hellman Combat Pants'),
 ('b1','Modern athletic fit'),
 ('b1','High collar for enhanced protection'),
 ('b1','Offset shoulder seams to help alleviate chafing'),
 ('b1','Velcro\u00ae loop on chest and split loop on sleeves'),
 ('b1','Zipper closure chest pockets'),
 ('b1','Zipper closure upper sleeve pockets with low-profile pen pocket'),
 ('b1','Mesh upper sleeve pocket bags for ventilation and drainage'),
 ('b1',IFF),('b1',ASTM),
 ('b1','Approvals:'),
 ('b2','Men\u2019s fit: AFSOC Approved'),
 ('b2','Women\u2019s fit: Safe-to-Fly (StF) approved by U.S. Air Force and Air National Guard (Interim) for helicopter and fixed-wing (non-ejection seat) aircrew'),
]+fit(MEN,'MJKT00076',SZ3[7:],'OCP (MJKT00076O-OCPV3)')+fit(WOM,'MJKT00074',SZ3[7:],'OCP (MJKT00074O-OCPV3)')+[
 ('b1',OCPR),('b1',USA),('b1',CARE_FS),
 ('h3','[H2] Applications'),
 ('p',f'The 2-Piece Flight Suit Jacket Military is the U.S. Air Force version of Massif\u2019s two-piece flight suit, worn with the matching OCP flight suit pant. The men\u2019s jacket is AFSOC approved, and the women\u2019s two-piece flight suit is Safe-to-Fly approved (interim) by the U.S. Air Force and Air National Guard for helicopter and fixed-wing (non-ejection seat) aircrew. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
MJ_D=dict(MJ,tab='MJKT00076 / MJKT00074 - Flight Jacket Military',tabh1='MJKT00076 / MJKT00074: Massif 2-Piece Flight Suit Jacket Military (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; women\u2019s fit added from your price list; Made in the USA, care, and the OCP FAQ added.',
 var_intro=[f'From your price list note \u201cadd variants for M304755\u201d (women\u2019s OCP). Add option Fit (Men\u2019s / Women\u2019s). Rename the Color value \u201cOCP - MJKT00076O-OCPV3 (restricted to US Military)\u201d to \u201c{OCPV}\u201d. 42 variants, all $362.30 / compare-at $393.75, 2 lb (as now).'],
 variants=['Men\u2019s, OCP: 21 sizes (XS-3XL in Short, Regular, and Long), as now (SKU M304755 on all)',
  'Women\u2019s, OCP: 21 sizes, new, SKU M304755 (MJKT00074O-OCPV3)'],
 notes=[
 'NAVAIR: Massif\u2019s V3 jacket page says \u201cNow approved by NAVAIR for use within the U.S. Navy and U.S. Marine Corps\u201d, but its approvals page lists NAVAIR only for the NAVAIR version, and the jacket\u2019s own approvals tab says AFSOC. I left NAVAIR out. Should we ask Massif?',
 'Approvals: AFSOC is on our page and Massif\u2019s men\u2019s page. The women\u2019s Safe-to-Fly (interim) line is from Massif\u2019s women\u2019s page and its approvals page.',
 'Version: ours is V3 (part number MJKT00076O-OCPV3). Massif also sells a V2 Military jacket on clearance ($85, without the split Velcro on the bicep). I left \u201cV3\u201d out of the H1 (as on the flight pant). URL unchanged.',
 'Collections: in Outerwear and Shirts and Pants. The flight pant moved to Shirts and Pants only (your OK), so I suggest the same here. OK?',
 md_note(MJ),
 'Photos: 3 current photos (600 px wide). Massif\u2019s women\u2019s page has 3 photos (front, back, front zippers, 1080\u00d71350). I suggest adding them with short alt text when the women\u2019s variants are added. OK?',
 ])

# ---------------- 8. Elements Jacket IWOL ----------------
IJ=prod(handle='massif-mjkt00065-flame-resistant-free-iwol-elements-tactical-jacket',
 mfr=[('Elements Jacket IWOL',P('elements-jacket-iwol')),AP],
 sheet=('Elements Jacket + Pant IWOL',U+'Elements%E2%84%A2-Jacket-Pant-%E2%80%94-IWOL-Tech-Sheet.pdf'),
 h1='Massif Elements FR Jacket IWOL with Battleshield X, OCP \u2013 MJKT00065',
 sub='U.S. Army Flame-Resistant Softshell Jacket with WINDSTOPPER\u00ae and a Flamestretch\u00ae Fleece Lining, Made in the USA',
 cur_h1='Massif MJKT00065 Elements Jacket - IWOL with Battleshield X Softshell (FR)',
 mt='Massif Elements Jacket IWOL, OCP FR Softshell - Anchortex',
 md='Massif Elements Jacket IWOL: a flame-resistant OCP softshell with Battleshield X and a Flamestretch lining, approved for Army aviators and vehicle crews. Shop it at Anchortex.')
IJ_BODY=[
 ('p','The **Massif Elements Jacket IWOL** is a flame-resistant (FR) OCP softshell jacket for the U.S. Army, tested by troops worldwide. It is made in the USA from Massif\u2019s Battleshield X\u00ae fabric with WINDSTOPPER\u00ae by GORE-TEX\u00ae LABS and a fleece lining made from Massif Flamestretch\u00ae with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. It stretches in every direction, resists water well, and is warm for its weight, so you can wear it on its own or under a pack or body armor.'),
 ('b1',BSX),('b1',FLEECE),
 ('b1','Full zip jacket with inner storm fly and fleece-lined collar'),
 ('b1','Velcro\u00ae loop configuration: Right/Left Chest and Right/Left Sleeves'),
 ('b1','Zipper closure hand, right chest, and upper left sleeve pockets'),
 ('b1',IFF),
 ('b1','Velcro\u00ae closure forearm flapped dual compartment pen pockets'),
 ('b1','Back pass-through flap for CVC extraction strap'),
 ('b1','Adjustable elastic drawcord bottom hem'),
 ('b1','Internal knit Sand Cuffs at sleeve hems'),
 ('b1',ASTM),
]+appr(IW1,IW2,IW3,CWG)+[
 ('b1',SZ3),('b1','Color: OCP (MJKT00065O-BSXOC)'),('b1',OCPR),('b1',USA),('b1',CARE_IW),
 ('h3','[H2] Applications'),
 ('p',f'The Elements Jacket IWOL is approved by U.S. Army and Army National Guard PEO Soldier for aviators and combat vehicle crewmen, with a back pass-through flap for a CVC extraction strap. The Air Force approves it for ground operators through the ABS-G program, per AFCENT and MAJCOM programs, and on the AFSFC Cold Weather Gear list. It pairs with the Elements Pant IWOL, sold separately. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+FAQ+ABOUT
IJ_D=dict(IJ,tab='MJKT00065 - Elements Jacket IWOL',tabh1='MJKT00065: Massif Elements Jacket IWOL with Battleshield X (Partial Rewrite)',version='Partial rewrite',vnote=VN_OCP,
 var_intro=[f'No change: 21 variants (XS-3XL in Short, Regular, and Long), Color already \u201c{OCPV}\u201d, M304715-01 to -21, $741.30 / compare-at $805.77, 2 lb.'],
 variants=[f'{OCPV}: 21 sizes (M304715-01 to -21)'],
 notes=[
 'Approvals: the 4 on our page match Massif\u2019s page and its approvals page (\u201cElements (FREE IWOL) Jacket and Pant\u201d). Fixed: the en dash in the Army line became \u201cand\u201d (our no-dash rule).',
 'Name: Massif\u2019s approvals page says \u201cFREE IWOL\u201d (our URL too); its product page says IWOL. I used IWOL. The CWAS jacket and pant are also called \u201cAF-IWOL\u201d in approval publications; that is a different product.',
 'Collections: stays in Outerwear (as now).',
 md_note(IJ),
 'Photos: 2 current photos (1250\u00d71000). No change.',
 ])

# ---------------- 9. Elements Pant IWOL ----------------
IP=prod(handle='massif-mpnt00083-flame-resistant-free-iwol-elements-tactical-pants',
 mfr=[('Elements Pant IWOL',P('elements-pant-iwol')),AP], sheet=IJ['sheet'],
 h1='Massif Elements FR Pant IWOL with Battleshield X, OCP \u2013 MPNT00083',
 sub='U.S. Army Flame-Resistant Softshell Pants with WINDSTOPPER\u00ae and a Flamestretch\u00ae Fleece Lining, Made in the USA',
 cur_h1='Massif MPNT00083 Elements Pants - IWOL with Battleshield X Softshell (FR)',
 mt='Massif Elements Pant IWOL, OCP FR Softshell Pants - Anchortex',
 md='Massif Elements Pant IWOL: flame-resistant OCP softshell pants with Battleshield X and a Flamestretch lining, approved for Army aviators and vehicle crews. Shop them at Anchortex.')
IP_BODY=[
 ('p','The **Massif Elements Pant IWOL** is a pair of flame-resistant (FR) OCP softshell pants for the U.S. Army, the match for the Elements Jacket IWOL. They are made in the USA from Massif\u2019s Battleshield X\u00ae fabric with WINDSTOPPER\u00ae by GORE-TEX\u00ae LABS and a fleece lining made from Massif Flamestretch\u00ae with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. They stretch in every direction, resist water well, and are warm for their weight. Knee-length zippers make them easy to pull on and off.'),
 ('b1',BSX),('b1',FLEECE),
 ('b1','Elastic waistband pants with integrated adjustable webbing belt'),
 ('b1','Zippered front opening with storm fly'),
 ('b1','Welted zipper closure fleece lined hand pockets'),
 ('b1','Velcro\u00ae closure bellowed lower leg cargo pockets for seated accessibility'),
 ('b1','Inner leg gusset for added comfort and movement'),
 ('b1','Back hip pocket with zipper closure'),
 ('b1','Knee-length lower inner leg zippers to ease donning/doffing'),
 ('b1',ASTM),
]+appr(IW1,IW2,IW3,CWG)+[
 ('b1',SZ3),('b1','Color: OCP (MPNT00083O-BSXOC)'),('b1',OCPR),('b1',USA),
 ('h3','[H2] Applications'),
 ('p',f'Wear the Elements Pant IWOL over a base layer in cold, wet weather, with the Elements Jacket IWOL, sold separately. It is approved by U.S. Army and Army National Guard PEO Soldier for aviators and combat vehicle crewmen. The Air Force approves it for ground operators through the ABS-G program, per AFCENT and MAJCOM programs, and on the AFSFC Cold Weather Gear list. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
IP_D=dict(IP,tab='MPNT00083 - Elements Pant IWOL',tabh1='MPNT00083: Massif Elements Pant IWOL with Battleshield X (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening (the current one describes the jacket), H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; Made in the USA and the OCP FAQ added.',
 var_intro=[f'No change in the text: 21 variants (XS-3XL in Short, Regular, and Long), Color already \u201c{OCPV}\u201d, M304716-01 to -21, $689.50 / compare-at $749.49. See note 2 about the weights.'],
 variants=[f'{OCPV}: 21 sizes (M304716-01 to -21)'],
 notes=[
 'Fixed: the current opening is the jacket text (\u201cJacket + Pant\u201d, \u201cpass-through flap on the jacket\u201d), copied from Massif\u2019s page. The new opening describes the pants. Approvals match Massif\u2019s page and its approvals page; the en dash in the Army line became \u201cand\u201d.',
 'Weights: 15 variants are 35.2 lb, 3 are 42.03 lb, and 3 are 42.65 lb, which looks wrong for pants. I did not change them. Can you fix them in your import?',
 'Care: Massif\u2019s pant page and the IWOL tech sheet have no care instructions (the jacket page has them), so I left care out. Should I use the jacket\u2019s care line?',
 'Collections: stays in Shirts and Pants (as now).',
 md_note(IP),
 'Photos: 2 current photos (1250\u00d71000). No change.',
 ])

# ---------------- 10. Elements Pant CWAS ----------------
CP=prod(handle='massif-mpnt00078-flame-resistant-cwas-elements-pants',
 mfr=[('Men\u2019s fit (OCP, Sage Green)',P('elements-pant-cwas-with-battleshield-x-fabric-fr')),('Men\u2019s fit (Tan)',P('elements-pant-cwas')),('Women\u2019s fit',P('elements-pant-cwas-wf')),AP],
 sheet=[('Men\u2019s fit',U+'Elements%E2%84%A2-Jacket-Pant-%E2%80%94-CWAS-Tech-Sheet.pdf'),('Women\u2019s fit',M+'wp-content/uploads/2025/10/Elements%E2%84%A2-Jacket-Pant-%E2%80%94-CWAS-Womens-Fit-Tech-Sheet.pdf')],
 h1='Massif Elements FR Pant CWAS with Battleshield X, Men\u2019s or Women\u2019s Fit \u2013 MPNT00078 / MPNT10357',
 sub='Flame-Resistant Softshell Cold Weather Aviation Pants with WINDSTOPPER\u00ae, Safe-to-Fly, Made in the USA',
 cur_h1='Massif MPNT00078 Elements Pants - CWAS with Battleshield X (FR)',
 mt='Massif Elements Pant CWAS, FR Softshell Pants - Anchortex',
 md='Massif Elements Pant CWAS: flame-resistant Battleshield X softshell pants with WINDSTOPPER for Air Force aircrew, Safe-to-Fly, in men’s or women’s fit. Shop them at Anchortex.')
CP_BODY=[
 ('p','The **Massif Elements Pant CWAS** is a pair of flame-resistant (FR) softshell pants for aircrew, made in the USA from Massif\u2019s 4-way stretch Battleshield X\u00ae fabric with WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS. The membrane is highly water resistant, 100% windproof, and very breathable, and the fabric is made with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. A low-profile fit makes it easy to move in tight spaces and reach gear and hose port systems. Available in men\u2019s and women\u2019s fits.'),
 ('b1',BSX),
 ('b1','Constructed with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1','Elastic waistband pants with integrated adjustable webbing belt'),
 ('b1','Zippered front opening with storm fly'),
 ('b1','Welted zipper closure fleece lined hand pockets with internal hose port welt pass-through'),
 ('b1','Velcro\u00ae closure bellowed lower leg cargo pockets for seated accessibility'),
 ('b1','Left leg knife pocket'),
 ('b1','Inner leg gusset for added comfort and movement'),
 ('b1','Four attachment tabs'),
 ('b1','Back hip pocket with zipper closure'),
 ('b1','Knee-length inner leg zippers with snap closure cuff tabs for easy donning/doffing'),
 ('b1',ASTM),
]+appr(STF,NAV)+fit(MEN,'MPNT00078',SZ3[7:],'OCP (MPNT00078O-BSXOC), Sage Green (MPNT00078S-BSXSG), Tan (MPNT00078TN-BSXTN)')+fit(WOM,'MPNT10357',SZ3[7:],'OCP (MPNT10357O-OCP), Sage Green (MPNT10357S-SAGRN)')+[
 ('b1',OCPR),('b1',USA),('b1',CARE_BSX),
 ('h3','[H2] Applications'),
 ('p',f'Massif designed the Elements Pant CWAS (Cold Weather Aviation System) for the U.S. Air Force. It is authorized Safe-to-Fly and approved for all aircrew on all platforms, and NAVAIR approves it for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers in the U.S. Navy and U.S. Marine Corps. It pairs with the matching Elements Jacket CWAS, sold separately. Explore more [Military Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+FAQ+ABOUT
CP_D=dict(CP,tab='MPNT00078 - Elements Pant CWAS',tabh1='MPNT00078: Massif Elements Pant CWAS with Battleshield X (Partial Rewrite)',version='Partial rewrite',
 vnote='Same format as the CWAS jacket: new opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; men\u2019s Tan and women\u2019s fit added from your price list; OCP FAQ added.',
 var_intro=['From your price list note \u201cadd variants for M304714\u201d (men\u2019s Tan, women\u2019s Sage Green and OCP), as on the CWAS jacket. Options: Fit, Color, Size. 105 variants, all $674.20 / compare-at $732.85, 2 lb (as now).'],
 variants=['Men\u2019s, Sage Green: 21 sizes, as now (M304714-01 to -21)',
  'Men\u2019s, OCP: 21 sizes, as now (M304714-22 to -35; see note 1)',
  'Men\u2019s, Tan: 21 sizes, new, SKU M304714 (MPNT00078TN-BSXTN)',
  'Women\u2019s, OCP: 21 sizes, new, SKU M304714 (MPNT10357O-OCP)',
  'Women\u2019s, Sage Green: 21 sizes, new, SKU M304714 (MPNT10357S-SAGRN)'],
 notes=[
 'SKUs: the 7 OCP Long variants reuse M304714-29 to -35, the same SKUs as OCP Regular (the same issue as the CWAS jacket). They should probably be -36 to -42. I did not change them. Can you fix them in your import?',
 'Tan: Massif sells the men\u2019s Tan pant on a separate page (MPNT00078TN, same price, $732.85). Your price list adds it to this page.',
 'Approvals: Safe-to-Fly and NAVAIR SOASI, as on our page and Massif\u2019s page. Massif\u2019s approvals page lists Safe-to-Fly for the women\u2019s Elements Jacket and Pant CWAS; NAVAIR for the women\u2019s fit is on the Massif question list (as on the jacket).',
 'Name: Massif says CWAS is also called \u201cAF-IWOL\u201d. I left it out so it does not get mixed up with the Elements Pant IWOL (MPNT00083).',
 'Collections: stays in Shirts and Pants (as now).',
 'Fixed: a double space and the en dash in the approval lines.',
 md_note(CP),
 'Photos: 3 current photos (1250\u00d71000). Massif\u2019s Tan and women\u2019s pages have front and back photos (1080\u00d71350). I can add them (short alt text) when the variants are added.',
 ])

# ---------------- 11. Elements Lightweight Jacket ----------------
LJ=prod(handle='massif-mjkt00084-elements-lightweight-jacket-fr',
 mfr=[('Elements Lightweight Jacket',P('elementstm-lightweight-jacket')),AP],
 sheet=('Elements Lightweight Jacket',U+'Elements%E2%84%A2-Lightweight-Jacket-Tech-Sheet.pdf'),
 h1='Massif Elements FR Lightweight Jacket, OCP \u2013 MJKT00084',
 sub='Lighter Flame-Resistant Battleshield\u00ae Softshell Jacket with WINDSTOPPER\u00ae and Pit Zips, Made in the USA',
 cur_h1='Massif MJKT00084 Elements Lightweight Jacket (FR)',
 mt='Massif Elements Lightweight Jacket, OCP FR Softshell - Anchortex',
 md='Massif Elements Lightweight Jacket: a lighter flame-resistant OCP softshell in Battleshield with WINDSTOPPER, with pit zips and fleece-lined pockets. Shop it at Anchortex, with GSA pricing.')
LJ_BODY=[
 ('p','The **Massif Elements Lightweight Jacket** is a lighter version of the Elements Jacket, made at the request of end users. It is made in the USA from Massif\u2019s lightweight Battleshield\u00ae softshell fabric with WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS, a highly water-resistant, 100% windproof, and very breathable membrane, with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae. It keeps the flame resistance of the original Elements softshells and moves more easily.'),
 ('b1','Flame-resistant lightweight Massif\u00ae Battleshield\u00ae softshell fabric featuring WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS, a highly water-resistant, 100% windproof, and very breathable membrane with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae'),
 ('b1','4-way stretch'),
 ('b1','Pit zips for extra breathability'),
 ('b1','Tall fleece-lined collar'),
 ('b1','Zippered chest pocket and sleeve cargo pocket'),
 ('b1','Zippered fleece-lined hand-warmer pockets'),
 ('b1','Adjustable hem drawcord'),
 ('b1','Dual-compartment forearm pen pockets secured with Velcro\u00ae'),
 ('b1',IFF),
 ('b1','Cuff adjustment tabs'),
 ('b1','Loop for name, rank, flag, and unit tape'),
 ('b1',ASTM),
 ('b1',SZR),('b1','Color: OCP (MJKT00084O-OCP)'),('b1',OCPR),('b1',USA),('b1',CARE_BSX),
 ('h3','[H2] Applications'),
 ('p',f'The Elements Lightweight Jacket is for days when the standard Elements Jacket is more than you need. Pit zips let heat out, the fleece-lined collar and hand-warmer pockets keep the cold off, and the loop for name, rank, flag, and unit tape lets you wear it with your uniform. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+FAQ+ABOUT
LJ_D=dict(LJ,tab='MJKT00084 - Elements Lightweight Jacket',tabh1='MJKT00084: Massif Elements Lightweight Jacket (Partial Rewrite)',version='Partial rewrite',vnote=VN_OCP,
 var_intro=[f'Change: rename the Color value \u201cOCP MJKT00084O-OCP [restricted to US military]\u201d to \u201c{OCPV}\u201d. Otherwise no change: 7 variants (XS-3XL Regular), $531.30 / compare-at $577.54, 2 lb.'],
 variants=[f'{OCPV}: XS to 3XL Regular (SKU M304750 on all 7)'],
 notes=[
 'Fabric: our page says Battleshield X\u00ae. Massif\u2019s page and tech sheet say the lightweight Battleshield\u00ae fabric (not X), so I corrected it.',
 'Approvals: Massif lists none for this jacket (product page and approvals page), so there is no approvals bullet. Added: the flame-resistance spec, Made in the USA / Berry, and care.',
 'Collections: stays in Outerwear (as now).',
 md_note(LJ),
 'Photos: 2 current photos (551 px wide). Massif has the same front and back at 1080\u00d71350. Both are over 500 px, so no change needed.',
 ])

# ---------------- 12. Elements Jacket First Responder ----------------
FR=prod(handle='massif-mjkt00090-elements-jacket-first-responder-with-battleshield-x-softshell-fr',
 mfr=[('Elements Jacket First Responder',P('elementstm-jacket-first-responder-with-battleshield-xr-fabric-fr'))],
 sheet=('Elements Jacket First Responder',U+'Elements%E2%84%A2-Jacket-%E2%80%94-First-Responder.pdf'),
 h1='Massif Elements FR Jacket First Responder with Battleshield X, Navy \u2013 MJKT00090',
 sub='Flame-Resistant Navy Softshell Jacket with WINDSTOPPER\u00ae and a Flamestretch\u00ae Fleece Lining, Made in the USA',
 cur_h1='Massif MJKT00090 Elements Jacket - First Responder with Battleshield X Softshell (FR)',
 mt='Massif Elements Jacket First Responder, Navy FR - Anchortex',
 md='Massif Elements Jacket First Responder: a navy flame-resistant softshell with Battleshield X and a Flamestretch fleece lining for cold, wet work. Shop it at Anchortex, with GSA pricing.')
FR_BODY=[
 ('p','The **Massif Elements Jacket First Responder** brings the Elements softshell to first responders, in navy. It is made in the USA from Massif\u2019s Battleshield X\u00ae fabric with WINDSTOPPER\u00ae by GORE-TEX\u00ae LABS and a fleece lining made from Massif Flamestretch\u00ae with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. It stretches in every direction, resists water well, and is warm for its weight.'),
 ('b1',BSX),('b1',FLEECE),
 ('b1','Full zip jacket with inner storm fly/chin guard and fleece-lined collar'),
 ('b1','Velcro\u00ae loop on upper right chest'),
 ('b1','Zipper closure hand and upper sleeve pockets'),
 ('b1','Adjustable elastic drawcord bottom hem'),
 ('b1','Gusseted sleeve hems with Velcro\u00ae closure cuff tabs'),
 ('b1',ASTM),
 ('b1',SZR),('b1','Color: Navy (MJKT00090NV-NAVY)'),('b1',USA),('b1',CARE_BSX),
 ('h3','[H2] Applications'),
 ('p',f'The Elements Jacket First Responder is a warm FR outer layer for first responders and air medical (HEMS) crews who work in cold, wet, and windy conditions. The navy color fits most department uniforms, and the Velcro\u00ae loop on the upper right chest takes a patch. Wear it over a flight suit, uniform shirt, or FR base layer. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+ABOUT
FR_D=dict(FR,tab='MJKT00090 - Elements Jacket First Responder',tabh1='MJKT00090: Massif Elements Jacket First Responder (Partial Rewrite)',version='Partial rewrite',vnote=VN,
 var_intro=['Change: rename the Color value \u201cNavy - MJKT00090NV-NAVY\u201d to \u201cNavy\u201d. Otherwise no change: 7 variants (XS-3XL Regular), $644.80 / compare-at $700.84, 2 lb.'],
 variants=['Navy: XS to 3XL Regular (SKU M304751 on all 7)'],
 notes=[
 'Approvals: Massif lists none for this jacket, so there is no approvals bullet. I left out \u201crigorously tested by troops worldwide\u201d from Massif\u2019s text (it is a first responder jacket).',
 'Color: our page says \u201cNavy Blue\u201d; Massif and the price list say Navy.',
 'Collections: in Outerwear and Shirts and Pants. It is an outer jacket, so I suggest Outerwear only. OK?',
 md_note(FR),
 'Photos: the 3 current photos are under 500 px (420, 412, and 319 px wide). Massif has the same 3 photos at 1250\u00d71000. I suggest replacing them with Massif\u2019s larger ones, with short alt text. OK?',
 ])

# ---------------- 13. Elements Bib ----------------
EB=prod(handle='massif-mopc00002-flame-resistant-elements-bib-overalls',
 mfr=[('Elements Bib',P('elements-bib')),AP],
 sheet=('Elements Bib',U+'Elements%E2%84%A2-BIB-Tech-Sheet.pdf'),
 h1='Massif Elements FR Bib Overalls, Black \u2013 MOPC00002',
 sub='Triple-Layer Fleece-Lined Flame-Resistant Softshell Bib, Worn by the Coast Guard Under a Drysuit, Made in the USA',
 cur_h1='Massif MOPC00002 Elements Bib Overalls (FR)',
 mt='Massif Elements Bib Overalls, Black FR Softshell - Anchortex',
 md='Massif Elements Bib Overalls: black flame-resistant softshell bibs with a fleece interior and foot stirrups, used by the Coast Guard under a drysuit. Shop them at Anchortex, with GSA pricing.')
EB_BODY=[
 ('p','The **Massif Elements Bib** gives full coverage in the harshest conditions. It is made in the USA from a triple-layer flame-resistant (FR) softshell fabric with abrasion-resistant DuPont\u2122 Kevlar\u00ae and Nomex\u00ae and a windproof, waterproof, breathable membrane. The fleece-lined interior keeps rain and snow out without trapping moisture. The U.S. Coast Guard wears it under a drysuit for warmth in extreme conditions.'),
 ('b1','Pull on bib with adjustable shoulder straps'),
 ('b1','Large chest pocket with zipper closure'),
 ('b1','Zippered front fly opening'),
 ('b1','Side zipper closure with Velcro\u00ae closure tab'),
 ('b1','Calf-length inseam zips for easy donning and doffing'),
 ('b1','Foot stirrups for easy donning with a dry suit'),
 ('b1','Fleece interior for comfort'),
 ('b1',ASTM),
]+appr(USCG)+[
 ('b1',SZR),('b1','Color: Black (MOPC00002B-BLACK)'),('b1',USA),('b1',CARE_TAC),
 ('h3','[H2] Applications'),
 ('p',f'The Elements Bib is a warm FR layer for cold, wet work on the water and on land. The U.S. Coast Guard approves it and wears it under a drysuit, and the foot stirrups keep the legs in place while you pull the drysuit on. It pairs with the Elements Jacket Tactical, sold separately. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+ABOUT
EB_D=dict(EB,tab='MOPC00002 - Elements Bib',tabh1='MOPC00002: Massif Elements Bib Overalls (Partial Rewrite)',version='Partial rewrite',vnote=VN,
 var_intro=['Change: rename the Color value \u201cBlack - MOPC00002B-BLACK\u201d to \u201cBlack\u201d. Otherwise no change: 7 variants (XS-3XL Regular), M304719-01 to -07, $605.60 / compare-at $658.25, 2 lb.'],
 variants=['Black: XS to 3XL Regular (M304719-01 to -07)'],
 notes=[
 'Fixed: \u201cMassic\u201d typo in the opening. Massif calls it the Elements Bib; I kept \u201cBib Overalls\u201d in the H1 and metas because shoppers search for it.',
 'Approval: Coast Guard matches Massif\u2019s page and its approvals page (\u201cElements Jacket, Pant, and Bib - Tactical\u201d).',
 'Collections: in Outerwear and Shirts and Pants. It is a cold-weather shell, so I suggest Outerwear only. OK?',
 md_note(EB),
 'Photos: 3 current photos (1250\u00d71000). No change.',
 ])

# ---------------- 14. Elements Bib Military ----------------
BM=prod(handle='massif-mopc00013-elements-bib-overalls-military-fr',
 mfr=[('Elements Bib Military',P('elements-bib-military')),AP],
 sheet=('Elements Bib Military',U+'Elements%E2%84%A2-Bib-%E2%80%94-Military.pdf'),
 h1='Massif Elements FR Bib Overalls Military with Battleshield X, OCP \u2013 MOPC00013',
 sub='Flame-Resistant 4-Way Stretch OCP Softshell Bib with WINDSTOPPER\u00ae for Extreme Cold, Made in the USA',
 cur_h1='Massif MOPC00013 Elements Bib Overalls - Military (FR)',
 mt='Massif Elements Bib Overalls Military, OCP FR - Anchortex',
 md='Massif Elements Bib Military: flame-resistant OCP softshell bib overalls in Battleshield X with WINDSTOPPER, for full coverage in the harshest cold. Shop them at Anchortex, with GSA pricing.')
BM_BODY=[
 ('p','The **Massif Elements Bib Military** was built to give full coverage in the harshest cold environments. It is made in the USA from Massif\u2019s flame-resistant 4-way stretch Battleshield X\u00ae softshell fabric with WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS, a windproof, water-resistant, breathable membrane, with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae. Massif\u2019s fit system gives it more mobility, with plenty of storage and warmth.'),
 ('b1','Flame-resistant 4-way stretch Massif\u00ae Battleshield X\u00ae softshell fabric featuring WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS, a windproof, water-resistant, breathable membrane with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae'),
 ('b1','Pull-on bib with 2-way center front zipper and inner storm fly'),
 ('b1','Adjustable shoulder straps'),
 ('b1','Side entry chest pockets'),
 ('b1','Adjustable waistband with elastic band and dual side hook and loop'),
 ('b1','Lower hand pockets with hidden pass-through zippers'),
 ('b1','Bellowed cargo pockets with Velcro\u00ae closure'),
 ('b1','Inner leg gusset for added comfort and movement'),
 ('b1','Knee length side seam leg zippers with storm flap'),
 ('b1','CORDURA\u00ae reinforced knee and hems'),
 ('b1',ASTM),
 ('b1',SZR),('b1','Color: OCP (MOPC00013O-OCP)'),('b1',OCPR),('b1',USA),('b1',CARE_BSX),
 ('h3','[H2] Applications'),
 ('p',f'The Elements Bib Military is made for extreme cold, when you need full coverage from chest to boots. Wear it over base layers and under a cold-weather jacket. Side seam leg zippers, cargo pockets, and CORDURA\u00ae reinforced knees and hems are made for long days in the field. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+FAQ+ABOUT
BM_D=dict(BM,tab='MOPC00013 - Elements Bib Military',tabh1='MOPC00013: Massif Elements Bib Overalls Military (Partial Rewrite)',version='Partial rewrite',vnote=VN_OCP,
 var_intro=[f'Change: rename the Color value \u201cOCP (restricted to Military customers)\u201d to \u201c{OCPV}\u201d. Otherwise no change: 7 variants (XS-3XL Regular), $887.40 / compare-at $964.57, 2 lb.'],
 variants=[f'{OCPV}: XS to 3XL Regular (SKU M304752 on all 7)'],
 notes=[
 'Membrane: Massif\u2019s top text says \u201cwaterproof\u201d; its description tab and the tech sheet say \u201cwater-resistant\u201d. I used water-resistant.',
 'Approvals: Massif lists none for this bib besides the flame-resistance spec. Our page had the spec under \u201cApprovals:\u201d; it is now its own bullet.',
 'Collections: in Outerwear and Shirts and Pants. It is a cold-weather shell, so I suggest Outerwear only. OK?',
 md_note(BM),
 'Photos: 2 current photos (front, back, 600\u00d7750). No change.',
 ])

APPS_START=APPS_START+('The Non-FR Quarter Zip','The Elements Jacket','The Elements Pant','Wear the Elements Pant','The 2-Piece Flight Suit Jacket','The Elements Lightweight','The Elements Bib')
def live_fill5(d):
    j=json.load(open(os.path.join(HERE,'live5',d['handle']+'.json')))['product']
    h=open(os.path.join(HERE,'live5',d['handle']+'.html'),encoding='utf-8').read()
    import html as H
    assert j['title']==d['cur_h1'],(j['title'],d['cur_h1'])
    t=re.search(r'<title>(.*?)</title>',h,re.S).group(1).strip()
    sub=re.search(r'<p class="product-subtitle__new mpn">(.*?)</p>',h,re.S)
    md=re.search(r'<meta name="description" content="([^"]*)"',h)
    d['cur_mt']=H.unescape(re.sub(r'\s+',' ',t))
    d['cur_sub']=re.sub(r'\s+',' ',H.unescape(re.sub(r'<[^>]+>','',sub.group(1)))).strip() if sub else '(none)'
    assert H.unescape(md.group(1)).strip()==d['cur_md'],(d['handle'],md.group(1))
ALL5=[(NF_D,NF_BODY),(NJ_D,NJ_BODY),(TJ_D,TJ_BODY),(TP_D,TP_BODY),(NP_D,NP_BODY),(FJ_D,FJ_BODY),(MJ_D,MJ_BODY),
      (IJ_D,IJ_BODY),(IP_D,IP_BODY),(CP_D,CP_BODY),(LJ_D,LJ_BODY),(FR_D,FR_BODY),(EB_D,EB_BODY),(BM_D,BM_BODY)]
for d,_ in ALL5: live_fill5(d)
# merged tab: add the Coyote Tan page's current H1 / meta title
NJ_D['cur_h1']=NJ_D['cur_h1']+' (Coyote Tan page: Massif MJKT00005 Elements Jacket - NAVAIR (FR))'
PAGES5=[(d,content(d,b)) for d,b in ALL5]

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        i=int(sys.argv[2]); tab=sys.argv[3]
        R,text=build_nested(tab,PAGES5[i][1])
        json.dump(R,open(os.path.join(HERE,f'req5_{i}.json'),'w'),ensure_ascii=True)
        print('requests',len(R),'chars',len(text))
    elif len(sys.argv)>1 and sys.argv[1]=='show':
        for k,t in PAGES5[int(sys.argv[2])][1]: print(k,'|',t)
    else:
        PAGES2=PAGES5; checks2()
