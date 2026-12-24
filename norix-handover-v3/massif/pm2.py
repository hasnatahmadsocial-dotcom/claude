# Massif round 2 (Dec 23, 2026): Andrew asked "do the research, address the comments and questions that can be
# answered, make a question list, re-do the existing products, add a few more samples of representative products".
# Re-done: flight pant (V2 + V3 merged, men's + women's) partial/full, Cool Knit T-Shirt partial/full, with Andrew's
# Dec 23 marks: "Available in men's and women's fits."; "pants" plural; OCP = "The U.S. Military restricts the OCP
# pattern to active duty U.S. military personnel."; jacket FAQ "The pants are sold on their own..."; sizes and colors
# grouped BY FIT (his example "Men's Styles: / Sizes: ... / Color: OCP (MPNT00069O-OCPV2)"); approvals back to the
# ORIGINAL nested bullets ("I think I like the original bullet points"; = Massif one per line).
# New samples (partial rewrite = my recommendation): Advanced Quarter Zip Combat Shirt, Elements Jacket CWAS,
# Flamestretch Pullover, Locator Cold Weather Flight Gloves.
# Sources: massif/site2 (Massif pages, txt), massif/spec (tech sheets aqz/cwas/cwas_wf/flamestretch/glove + military),
# massif/live2 (Anchortex JSON + pages), massif/pricelist/rows.json.
# Run: python3 -I pm2.py                 -> checks
#      python3 -I pm2.py build <i> <tabId> [del_end] -> req2_<i>.json (nested bullets; del_end = delete 1..del_end first)
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'pm.py')).read().split('\nif __name__')[0]
exec(src)   # A, C, MAS, BASE, SHP, OUT, GSA, M, ABOUT, HDR, head, tail, content, plain, PANT, CK ...

OCPR='OCP: the U.S. Military restricts the OCP pattern to active duty U.S. military personnel'
STF='Safe-to-Fly (StF) approved by U.S. Air Force and Air National Guard'
NAV='Approved by NAVAIR State of the Art Survival Items (SOASI) for helicopter, fixed-wing (non-ejection seat) aircrew as well as flight deck personnel/maintainers'
ASTM='All fabrics pass the ASTM D6413/F2302 performance specification for flame resistance'
USA='Made in the USA and Berry Amendment compliant'
V2H='massif-mpnt00069o-2-piece-flight-suit-pant-v2-military-fr'
V3H='massif-mpnt00069-2-piece-flight-suit-pant-v3-military-fr'
SIZES_P='Sizes: XS-3XL in Short (30\u201d inseam), Regular (32\u201d), and Long (34\u201d)'

# ---------------- flight pant, V2 + V3 merged ----------------
PM=dict(handle=V2H,
 mfr=[('Men\u2019s fit V2 (OCP)',M+'product/2-piece-flight-suit-pant-v2-military-fr/'),('Men\u2019s fit V3 (Sage Green, NAVAIR Tan)',M+'product/2-piece-flight-suit-pant-v3-military-fr/'),('Women\u2019s fit',M+'product/2-piece-flight-suit-pant-v2-military-womens-fit-fr/'),('Military approvals',M+'military-approvals/')],
 sheet=('Massif 2-Piece Flight Suit, Military (men\u2019s fit)',M+'wp-content/uploads/2025/03/Massif-2-Piece-Flight-Suit-%E2%80%94-Military-Tech-Sheet.pdf'),
 h1='Massif Military FR Flight Suit Pant, Men\u2019s and Women\u2019s Fit \u2013 MPNT00069 / MPNT00084',
 sub='Flame-Resistant Sigma 4 Star\u2122 Ripstop Flight Pants for Military Aircrew, Made in the USA',
 cur_h1='Massif MPNT00069O 2-Piece Flight Suit Pant (V2) - Military (FR) (V3 page: Massif MPNT00069 2-Piece Flight Suit Pant (V3) - Military (FR))',
 cur_sub='Massif MPNT00069O-OCPV2 2-Piece Flight Suit Pant (V2) - Military (FR)',
 mt='Massif 2-Piece FR Flight Suit Pant, Military - Anchortex',
 md='Massif 2-Piece Flight Suit Pant, Military: flame-resistant Sigma 4 Star ripstop flight pants with Kevlar and Nomex, in men\u2019s and women\u2019s fit. Shop them at Anchortex, with GSA pricing for buyers.',
 cur_mt='Massif MPNT00069O-OCPV2 2-Piece Flight Suit Pant (V2) - Military (FR) | Anchortex',
 cur_md='Government and GSA pricing on Massif high performace tactical uniforms and apparel for U.S. military and tactical operators.')
PM_FIT=[('b1','Men\u2019s fit (MPNT00069):'),
 ('b2',SIZES_P),
 ('b2','Colors: OCP (MPNT00069O-OCPV2), Sage Green (MPNT00069S-SAGRNV3), NAVAIR Tan (MPNT00069N-NVTANV3)'),
 ('b1','Women\u2019s fit (MPNT00084):'),
 ('b2',SIZES_P),
 ('b2','Colors: OCP (MPNT00084O-OCPV2), Sage Green (MPNT00084S-SAGRNV2), NAVAIR Tan (MPNT00084N-NVTANV2)')]
PM_APPS=[('h3','[H2] Applications'),
 ('p',f'These flight pants are approved for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers under NAVAIR, and they are approved by AFSOC, the U.S. Coast Guard, and CBP Air and Marine Operations. Wear them with the matching Massif 2-Piece Flight Suit Jacket to keep coverage during flash fire events. Explore more [Military Tactical Clothing: Shirts and Pants]({SHP}) at Anchortex.')]
PM_PARTIAL=[
 ('p','The **Massif 2-Piece Flight Suit Pant, Military** is a pair of flame-resistant (FR) flight pants made in the USA from Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. Their patented 3-point attachment system connects them to the matching Massif 2-Piece Flight Suit Jacket, for flexibility while keeping coverage during flash fire events. Mesh-lined pockets help reduce heat stress and dry quickly. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1',ASTM),
 ('b1','Flight Suit Pants with patented 3-point attachment system integrates with corresponding Massif\u00ae Flight Suit Jacket'),
 ('b1','Contoured waistband with integrated elastic for adaptive fit'),
 ('b1','Reinforced secure belt loops for superior durability'),
 ('b1','Extended fly zipper for bladder relief in flight'),
 ('b1','Slot-button waistband closure for enhanced durability'),
 ('b1','Snap closure Knife Pocket with webbing reinforced liner'),
 ('b1','Zipper closure Dual Entry\u2122 Cargo Pockets with bellows'),
 ('b1','Mesh hand and cargo pocket bags for ventilation and drainage'),
 ('b1','Zipper closure calf pockets with bellows'),
 ('b1','Zippered leg gussets for donning and doffing over boots'),
 ('b1','Approvals:'),
 ('b2','AFSOC Approved'),
 ('b2',NAV),
 ('b2','U.S. Coast Guard Approved'),
 ('b2','Approved for CBP Air and Marine Operations (AMO)'),
]+PM_FIT+[('b1',OCPR)]+PM_APPS+ABOUT
PM_FULL=[
 ('p','The **Massif 2-Piece Flight Suit Pant, Military** is a pair of flame-resistant (FR) flight pants for military pilots and aircrew. They are made in the USA from Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber, and Massif developed them with feedback from users across several service branches and aircraft platforms.'),
 ('p','A patented 3-point attachment system connects the pants to the matching Massif 2-Piece Flight Suit Jacket, so you can move freely while staying covered during a flash fire. Mesh-lined pockets help reduce heat stress and dry quickly. The pants come in a men\u2019s fit and a women\u2019s fit, each in OCP, Sage Green, and NAVAIR Tan.'),
 ('h3','[H2] Features'),
 ('b1','Patented 3-point attachment system that connects to the matching Massif Flight Suit Jacket'),
 ('b1','Contoured waistband with built-in elastic and a slot-button closure'),
 ('b1','Reinforced belt loops'),
 ('b1','Extended fly zipper for bladder relief in flight'),
 ('b1','Zippered Dual Entry\u2122 cargo pockets with bellows'),
 ('b1','Zippered calf pockets with bellows'),
 ('b1','Snap-closure knife pocket with a webbing-reinforced liner'),
 ('b1','Mesh hand and cargo pocket bags for ventilation and drainage'),
 ('b1','Zippered leg gussets for putting the pants on and taking them off over boots'),
 ('h3','[H2] Fabric and Approvals'),
 ('b1','Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1',ASTM),
 ('b1','Approvals:'),
 ('b2','USAF authorized Safe-to-Fly (StF); the women\u2019s fit has interim Safe-to-Fly approval'),
 ('b2','AFSOC approved'),
 ('b2','Approved by NAVAIR State of the Art Survival Items (SOASI) for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers'),
 ('b2','U.S. Coast Guard approved'),
 ('b2','Approved for CBP Air and Marine Operations (AMO)'),
 ('b1',USA),
 ('h3','[H2] Sizes, Colors, and Care'),
]+PM_FIT+[
 ('b1','Men\u2019s and women\u2019s fit use separate Massif size charts. Size up if you are between measurements.'),
 ('b1',OCPR),
 ('b1','Care: turn inside out, machine wash cold, tumble dry low; no chlorine bleach, fabric softener, or starch; do not dry clean'),
]+PM_APPS+[
 ('h3','[H2] Frequently Asked Questions'),
 ('p','**Who can buy the OCP color?**'),
 ('p','The U.S. Military restricts the OCP pattern to active duty U.S. military personnel.'),
 ('p','**Is the jacket included?**'),
 ('p','No. The pants are sold on their own. The pants connect to the matching Massif 2-Piece Flight Suit Jacket, which is sold separately.'),
 ('p','**What is the difference between the men\u2019s and women\u2019s fit?**'),
 ('p','Both use the same fabric and features. The women\u2019s fit is cut to Massif\u2019s women\u2019s size chart.'),
]+ABOUT
PM_VAR=dict(
 var_intro=['V2 and V3 merged on the V2 page (M304760), as you prefer, with men\u2019s and women\u2019s fit. Options: Fit, Color, Size. 126 variants (6 fit and color pairs \u00d7 21 sizes), all $388.70 / compare-at $422.54 now (your price import will update them), 2 lb (as now).'],
 variants=['Men\u2019s, OCP: 21 sizes, already on this page (M304760-xx, MPNT00069O-OCPV2)',
  'Men\u2019s, Sage Green: 21 sizes, now on the V3 page (MPNT00069S-SAGRNV3). SKU: M304759 as now or M304760 (open point on the Questions tab)',
  'Men\u2019s, NAVAIR Tan: 21 sizes, now on the V3 page (MPNT00069N-NVTANV3). SKU as above',
  'Women\u2019s, OCP: 21 sizes, new, SKU M304760 (MPNT00084O-OCPV2)',
  'Women\u2019s, Sage Green: 21 sizes, new, SKU M304760 (MPNT00084S-SAGRNV2)',
  'Women\u2019s, NAVAIR Tan: 21 sizes, new, SKU M304760 (MPNT00084N-NVTANV2)'])
PM_NOTES=[
 'Your Dec 23 marks applied: \u201cAvailable in men\u2019s and women\u2019s fits.\u201d; \u201cpants\u201d in the plural (the product name stays \u201cFlight Suit Pant\u201d, as Massif names it); your OCP answer; your jacket FAQ wording; sizes and colors grouped by fit with the part numbers, as in your example; approvals back to the original one-per-line bullets.',
 'Merge: Massif\u2019s V2 and V3 pages are the same except that the V3 page leaves out \u201cBias-cut gusset for maximum range of motion\u201d and \u201cArticulated knees\u201d. I left those 2 bullets out until Massif confirms they are on V3 too (Questions tab). Details are on the Competitor Research tab, sections 4 and 5.',
 f'URL: keep this V2 page and redirect the V3 page ({A}{V3H}) to it after the merge. Both handles include the version; a new handle without it (massif-2-piece-flight-suit-pant-military-fr) is an open point on the Questions tab.',
 'Approvals: written for the whole product, as you said, with the women\u2019s fit coverage on the Massif question list.',
 'Variant color names: plain names (OCP, Sage Green, NAVAIR Tan) are an open point; the part numbers are in the description by fit.',
 'Collections: this page is only in Military Clothing - Outerwear. I linked Military Tactical Clothing - Shirts and Pants and suggest moving it there (Approach tab).',
 'Photos: Massif\u2019s V3 and women\u2019s fit pages have Sage Green and NAVAIR Tan photos; I can add them (500\u00d7500 or larger, short alt text) when the variants are added.',
]

# ---------------- Cool Knit T-Shirt (re-done) ----------------
CK_FIT=[('b1','Men\u2019s fit (MSRT00009):'),
 ('b2','Sizes: XS-3XL'),
 ('b2','Colors: Black (MSRT00009B-BLACK), Tan 499 (MSRT00009T-TN499)'),
 ('b1','Women\u2019s fit (MSRT00055):'),
 ('b2','Sizes: XS-3XL'),
 ('b2','Colors: Black (MSRT00055B-BLACK)')]
CK_APPR=[('b1','Approvals:'),
 ('b2','Approved by U.S. Army and Army National Guard'),
 ('b2',STF),
 ('b2','USAF Letter of Approval Flame-Resistant Certification'),
 ('b2',NAV),
 ('b2','U.S. Coast Guard Approved'),
 ('b2','National Business Center, Aviation Management Directorate (AMD) approved for wear under a flight suit or under the yellow shirt and green pants'),
 ('b2','Approved for CBP Air and Marine Operations (AMO)'),
 ('b2','DEA Approved')]
CK2_PARTIAL=[
 ('p','The **Massif Cool Knit T-Shirt** is a lightweight flame-resistant (FR) base layer made in the USA from Massif\u2019s Cool Knit\u00ae fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. It wicks sweat away from your skin to keep you cool and prevent saturation, has four-way stretch for a trim fit that keeps its shape, and packs down small. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Short-sleeved Baselayer with a high neckline for protection'),
 ('b1','Flat seam construction with narrow collar for comfort'),
 ('b1','Underarm gussets for maximum range of motion'),
 ('b1','Highly compressible for easy stowage'),
 ('b1','Exceptional wicking for warm environments and strenuous activity'),
 ('b1','Rolled forward shoulder seams to alleviate chafing'),
 ('b1',ASTM),
]+CK_APPR+CK_FIT+CK_APPS+ABOUT
CK2_FULL=[
 ('p','The **Massif Cool Knit T-Shirt** is a lightweight flame-resistant (FR) base layer for military and federal crews who need FR protection next to the skin. It is made in the USA from Massif\u2019s Cool Knit\u00ae fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber.'),
 ('p','The fabric wicks sweat away from your skin to keep you cool and prevent saturation. Four-way stretch gives a trim fit that keeps its shape over time, and the shirt packs down small. It comes in a men\u2019s fit (Black and Tan 499) and a women\u2019s fit (Black).'),
 ('h3','[H2] Features'),
 ('b1','Short sleeves and a high neckline for protection'),
 ('b1','Flat seams and a narrow collar for comfort'),
 ('b1','Underarm gussets for range of motion'),
 ('b1','Shoulder seams rolled forward to reduce chafing'),
 ('b1','Strong wicking for warm environments and hard work'),
 ('b1','Packs down small for easy storage'),
 ('h3','[H2] Fabric and Approvals'),
 ('b1','Cool Knit\u00ae fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1',ASTM),
]+CK_APPR+[('b1',USA),
 ('h3','[H2] Sizes, Colors, and Care'),
]+CK_FIT+[
 ('b1','Men\u2019s and women\u2019s fit use separate Massif size charts. Size up if you are between measurements.'),
 ('b1','Care: machine wash cold, tumble dry low; no bleach or liquid softener; do not dry clean'),
]+CK_APPS+[
 ('h3','[H2] Frequently Asked Questions'),
 ('p','**What is the difference between the Cool Knit T-Shirt and the Cool Knit Crew?**'),
 ('p','The T-Shirt has short sleeves and shoulder seams rolled forward. The Crew has long sleeves and shoulder seams rolled backward. Both are made from the same Cool Knit fabric.'),
 ('p','**Is there a women\u2019s version?**'),
 ('p','Yes. The women\u2019s fit has the same fabric and features and is cut to Massif\u2019s women\u2019s size chart. It comes in Black.'),
]+ABOUT
CK2_NOTES=[
 'Re-done with the rules from your flight pant marks: \u201cAvailable in men\u2019s and women\u2019s fits.\u201d, sizes and colors grouped by fit with the part numbers, and approvals back to the original one-per-line bullets.',
 'Approvals: all 8 are on Massif\u2019s Cool Knit page and its approvals page. Written for the whole product, as you said; the women\u2019s fit approvals are on the Massif question list.',
 'Fixed: the AMD approval line repeats \u201cfor wear under a flight suit or under the yellow shirt and green pants\u201d twice on our page. The en dashes in the Army and Air Force lines became \u201cand\u201d (our no-dash rule).',
 'Women\u2019s colors: Black only (price list MSRT00055B and Massif\u2019s website). Tan 499 is men\u2019s only.',
 'Sizes: written as XS-3XL without \u201cRegular\u201d (Cool Knit has one length; open point on the Questions tab).',
 'Photos: Massif\u2019s women\u2019s fit page has photos; I can add them (500\u00d7500 or larger, short alt text) when the variants are added.',
]

# ---------------- Advanced Quarter Zip Combat Shirt (new sample) ----------------
AQZ=dict(handle='massif-mcms00032-flame-resistant-advanced-quarter-zip-combat-shirt',
 mfr=[('Men\u2019s fit',M+'product/advanced-quarter-zip-combat-shirt/'),('Women\u2019s fit',M+'product/advanced-14-zip-combat-shirt-womens-fit/'),('Military approvals',M+'military-approvals/')],
 sheet=('Advanced Quarter Zip Combat Shirt',M+'wp-content/uploads/2025/03/Advanced-Quarter-Zip-Combat-Shirt-Tech-Sheet.pdf'),
 h1='Massif Advanced Quarter Zip FR Combat Shirt, Men\u2019s and Women\u2019s Fit \u2013 MCMS00032 / MCMS00038',
 sub='Flame-Resistant 4-Way Stretch Combat Shirt with Internal Elbow Pad Pockets, Made in the USA',
 cur_h1='Massif MCMS00032 Advanced Quarter Zip Combat Shirt (FR)',
 cur_sub='Massif MCMS00032B-BLACK-REG, MCMS00032N-NVTAN-REG, MCMS00032O-OCP-REG, MCMS00032S-SAGRN-REG Massif Flame Resistant Advanced Quarter Zip Combat Shirt',
 mt='Massif Advanced Quarter Zip FR Combat Shirt - Anchortex',
 md='Massif Advanced Quarter Zip Combat Shirt: a flame-resistant combat shirt with 4-way stretch and elbow pad pockets, in men\u2019s and women\u2019s fit. Shop it at Anchortex, with GSA pricing for buyers.',
 cur_mt='Massif MCMS00032 Flame Resistant Advanced Quarter Zip Combat Shirt | Anchortex',
 cur_md=PM['cur_md'])
AQZ_APPS=[('h3','[H2] Applications'),
 ('p',f'The Advanced Quarter Zip Combat Shirt is approved by AFSOC, the U.S. Coast Guard, CBP Air and Marine Operations, and the DEA, and it has a USAF Letter of Approval for flame-resistant certification. In Sage Green and NAVAIR Tan, NAVAIR approves it for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers. Explore more [Military Tactical Clothing: Shirts and Pants]({SHP}) at Anchortex.')]
AQZ_BODY=[
 ('p','The **Massif Advanced Quarter Zip Combat Shirt** is a flame-resistant (FR) combat shirt made in the USA from Massif\u2019s own FR fabrics. The fabric has 4-way stretch, breathes, wicks moisture, and dries fast while staying lightweight and durable. A quarter zip neck with a chin guard, internal elbow pad pockets, and SuperFabric\u00ae reinforced elbows round it out. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Quarter-zip combat shirt with inner storm fly and chin guard'),
 ('b1','High collar for enhanced protection'),
 ('b1','Offset shoulder seams to help alleviate chafing'),
 ('b1','IFF with Velcro\u00ae concealment tab on upper left sleeve (OCP only)'),
 ('b1','Zipper closure low-profile upper sleeve pockets with mesh pocket bags for ventilation and drainage'),
 ('b1','Dual Shoulder Velcro\u00ae Loop for MOS needs'),
 ('b1','Internal elbow pad pockets for customizable function and ease of washing'),
 ('b1','Velcro\u00ae closure cuff tabs and flapped shoulder pen pockets'),
 ('b1','Elastic thumb loops inside cuff'),
 ('b1','SuperFabric\u00ae reinforced elbows for protection and abrasion resistance'),
 ('b1',ASTM),
 ('b1','Approvals:'),
 ('b2','USAF Letter of Approval Flame-Resistant Certification'),
 ('b2','AFSOC Approved'),
 ('b2',NAV+' (Sage Green and NAVAIR Tan colors)'),
 ('b2','U.S. Coast Guard Approved'),
 ('b2','Approved for CBP Air and Marine Operations (AMO)'),
 ('b2','DEA Approved'),
 ('b1','Men\u2019s fit (MCMS00032):'),
 ('b2','Sizes: XS-3XL'),
 ('b2','Colors: Black (MCMS00032B-BLACK), Sage Green (MCMS00032S-SAGRN), NAVAIR Tan (MCMS00032N-NVTAN), OCP (MCMS00032O-OCP)'),
 ('b1','Women\u2019s fit (MCMS00038):'),
 ('b2','Sizes: XS-3XL'),
 ('b2','Colors: Sage Green (MCMS00038S-SAGRN), OCP (MCMS00038O-OCP)'),
 ('b1',OCPR),
 ('b1',USA),
 ('b1','Care: machine wash warm, tumble dry low; no bleach, fabric softener, or starch; no commercial hot press; do not dry clean'),
]+AQZ_APPS+ABOUT
AQZ_D=dict(AQZ,tab='MCMS00032 - Adv. Quarter Zip Combat Shirt',tabh1='MCMS00032: Massif Advanced Quarter Zip Combat Shirt (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; women\u2019s fit added from your price list.',
 var_intro=['From your price list note \u201cadd variant for M304742 - Sage, OCP\u201d. Options: Fit, Color, Size. 42 variants, all $260.40 / compare-at $283.05 now, 2 lb (as now).'],
 variants=['Men\u2019s, Black, Sage Green, NAVAIR Tan, OCP: 28 variants (7 sizes each), as now (M304742-01 to -28)',
  'Women\u2019s, Sage Green: 7 sizes XS-3XL, new, SKU M304742 (MCMS00038S-SAGRN)',
  'Women\u2019s, OCP: 7 sizes XS-3XL, new, SKU M304742 (MCMS00038O-OCP)'])
AQZ_D['notes']=[
 'Approvals: the 6 on our page match Massif\u2019s product page. Massif says NAVAIR approval is for Sage Green and NAVAIR Tan, so I added that to the NAVAIR line.',
 'Women\u2019s fit: Massif\u2019s women\u2019s page lists no approvals, and says \u201cNAVAIR TAN is approved by NAVAIR\u201d although the women\u2019s fit comes only in OCP and Sage Green. Written for the whole product, as you said for the pant; on the Massif question list.',
 'Collections: this page is in Base Layer as well as Shirts and Pants. A combat shirt is not a base layer, so I suggest Shirts and Pants only.',
 'Kept from our page: \u201cMade in USA and Berry Compliant\u201d (tech sheet: 100% Made in the USA, Berry Amendment Compliant). Added: the flame-resistance spec and Massif\u2019s care instructions.',
 'Variant names: the color is \u201cOCP [restricted to US military]\u201d and sizes say \u201cRegular\u201d (one length). Plain names are the same open point as on the pant and Cool Knit.',
 f'Meta description is {len(AQZ["md"])} characters. The current one is the general Massif text with a typo (\u201cperformace\u201d).',
 'Photos: 8 current photos (1250\u00d71000, front and back of each color). Massif\u2019s women\u2019s fit page has photos; I can add them (short alt text) when the variants are added.',
]

# ---------------- Elements Jacket CWAS (new sample) ----------------
CW=dict(handle='massif-mjkt00059-flame-resistant-cwas-elements-jacket',
 mfr=[('Men\u2019s fit (OCP, Sage Green)',M+'product/elements-jacket-cwas/'),('Men\u2019s fit (Tan)',M+'product/elements-jacket-cwas-with-battleshield-x-fabric-fr/'),('Women\u2019s fit',M+'product/elements-jacket-cwas-wf-with-battleshield-x/'),('Military approvals',M+'military-approvals/')],
 sheet=('Elements Jacket + Pant CWAS (men\u2019s fit)',M+'wp-content/uploads/2025/03/Elements%E2%84%A2-Jacket-Pant-%E2%80%94-CWAS-Tech-Sheet.pdf'),
 h1='Massif Elements FR Jacket CWAS with Battleshield X, Men\u2019s and Women\u2019s Fit \u2013 MJKT00059 / MJKT00094',
 sub='Flame-Resistant Softshell Cold Weather Aviation Jacket with WINDSTOPPER\u00ae, Made in the USA',
 cur_h1='Massif MJKT00059 Elements Jacket - CWAS with Battleshield X (FR)',
 cur_sub='Massif MJKT00059O-BSXOC-SHT, MJKT00059O-BSXOC-REG, MJKT00059O-BSXOC-LNG, MJKT00059S-BSXSG-SHT, MJKT00059S-BSXSG-REG, MJKT00059S-BSXSG-LNG Massif Flame Resistant Elements Jacket - CWAS with Battleshield X Fabric',
 mt='Massif Elements Jacket CWAS, FR Softshell - Anchortex',
 md='Massif Elements Jacket CWAS: a flame-resistant Battleshield X softshell with WINDSTOPPER for U.S. Air Force aircrew, in men\u2019s and women\u2019s fit. Shop it at Anchortex, with GSA pricing for buyers.',
 cur_mt='Massif MJKT00059 Flame Resistant Elements Jacket - CWAS | Anchortex',
 cur_md=PM['cur_md'])
CW_APPS=[('h3','[H2] Applications'),
 ('p',f'Massif designed the Elements Jacket CWAS (Cold Weather Aviation System) for the U.S. Air Force. It is authorized Safe-to-Fly and approved for all aircrew on all platforms, and NAVAIR approves it for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers in the U.S. Navy and U.S. Marine Corps. It pairs with the matching Elements Pant CWAS, sold separately. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.')]
CW_BODY=[
 ('p','The **Massif Elements Jacket CWAS** is a flame-resistant (FR) softshell jacket for aircrew, made in the USA from Massif\u2019s 4-way stretch Battleshield X\u00ae fabric with WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS. The membrane is highly water resistant, 100% windproof, and very breathable, and the fabric is made with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. Its low-profile fit makes it easy to move in tight spaces and reach gear and hose port systems. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Fully flame-resistant 4-way stretch Massif\u00ae Battleshield X\u00ae softshell fabric featuring WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS, a highly water-resistant, 100% windproof, and very breathable membrane'),
 ('b1','Constructed with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1','Full zip jacket with inner storm fly and chin guard'),
 ('b1','Velcro\u00ae loop configuration: Right/Left Chest and Right/Left Sleeves'),
 ('b1','Right chest hose port opening'),
 ('b1','Zipper closure hand and upper sleeve pockets'),
 ('b1','IFF with Velcro\u00ae concealment tab on upper left sleeve'),
 ('b1','Velcro\u00ae closure shoulder and left forearm pen pockets'),
 ('b1','Adjustable elastic drawcord bottom hem'),
 ('b1','Gusseted sleeve hems with Velcro\u00ae closure cuff tabs'),
 ('b1',ASTM),
 ('b1','Approvals:'),
 ('b2',STF),
 ('b2',NAV),
 ('b1','Men\u2019s fit (MJKT00059):'),
 ('b2','Sizes: XS-3XL in Short, Regular, and Long'),
 ('b2','Colors: OCP (MJKT00059O-BSXOC), Sage Green (MJKT00059S-BSXSG), Tan (MJKT00059TN-BSXTN)'),
 ('b1','Women\u2019s fit (MJKT00094):'),
 ('b2','Sizes: XS-3XL in Short, Regular, and Long'),
 ('b2','Colors: OCP (MJKT00094O-OCP), Sage Green (MJKT00094S-SAGRN)'),
 ('b1',OCPR),
 ('b1',USA),
 ('b1','Care: turn inside out, machine wash warm separately on permanent press, tumble dry delicate or lay flat to dry; no chlorine bleach or fabric softener; do not iron'),
]+CW_APPS+ABOUT
CW_D=dict(CW,tab='MJKT00059 - Elements Jacket CWAS',tabh1='MJKT00059: Massif Elements Jacket CWAS with Battleshield X (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; men\u2019s Tan and women\u2019s fit added from your price list.',
 var_intro=['From your price list note \u201cadd variants for M304713\u201d (men\u2019s Tan, women\u2019s Sage Green and OCP). Options: Fit, Color, Size (the Size values already include the length, for example \u201cXS Short\u201d). 105 variants, all $718.60 / compare-at $781.08 now, 2 lb (as now).'],
 variants=['Men\u2019s, OCP and Sage Green: 42 variants (21 sizes each), as now (M304713-01 to -42)',
  'Men\u2019s, Tan: 21 sizes, new, SKU M304713 (MJKT00059TN-BSXTN)',
  'Women\u2019s, OCP: 21 sizes, new, SKU M304713 (MJKT00094O-OCP)',
  'Women\u2019s, Sage Green: 21 sizes, new, SKU M304713 (MJKT00094S-SAGRN)'],
 notes=[
 'Tan: Massif sells the men\u2019s Tan jacket on a separate page (MJKT00059TN, same price, $781.08). Your price list adds it to this page.',
 'Approvals: Safe-to-Fly and NAVAIR SOASI, as on our page and Massif\u2019s page. Massif\u2019s approvals page lists Safe-to-Fly for the women\u2019s Elements Jacket CWAS; NAVAIR for the women\u2019s fit is on the Massif question list.',
 'IFF bullet: it is on Massif\u2019s tech sheet and our page, but not in the features on Massif\u2019s men\u2019s web page. I kept it (tech sheet).',
 'Fabric: Massif\u2019s women\u2019s tech sheet says DuPont Nomex only; its women\u2019s web page says Kevlar and Nomex. On the Massif question list.',
 'Name: Massif says CWAS is also called \u201cAF-IWOL\u201d in approval and DLA publications. We also sell the Elements Jacket IWOL (MJKT00065), a different product, so I left \u201cAF-IWOL\u201d out to avoid mixing them up.',
 'Collections: in Outerwear and Shirts and Pants. It is an outer jacket, so I suggest Outerwear only (Approach tab).',
 'Fixed: a double space in the NAVAIR line. Added: the flame-resistance spec, Made in the USA / Berry, and Massif\u2019s care instructions.',
 f'Meta description is {len(CW["md"])} characters. The current one is the general Massif text with a typo.',
 'Photos: 4 current photos (OCP and Sage Green, front and back). Massif\u2019s Tan and women\u2019s fit pages have photos; I can add them (short alt text) when the variants are added.',
 ])

# ---------------- Flamestretch Pullover (new sample) ----------------
FS=dict(handle='massif-msrt00005-flame-resistant-flamestretch-pullover',
 mfr=[('Men\u2019s fit',M+'product/flamestretch-pullover/'),('Women\u2019s fit',M+'product/flamestretch-pullover-womens-fit-fr/'),('Military approvals',M+'military-approvals/')],
 sheet=('Flamestretch Heavyweight Base Layer',M+'wp-content/uploads/2026/06/Flamestretch%C2%AE-Heavyweight-Base-Layer-Tech-Sheet.pdf'),
 h1='Massif Flamestretch FR Pullover, Men\u2019s and Women\u2019s Fit \u2013 MSRT00005 / MSRT00058',
 sub='Heavyweight Flame-Resistant Quarter-Zip Base Layer with Kevlar\u00ae and Nomex\u00ae, Made in the USA',
 cur_h1='Massif MSRT00005 Flame Resistant Flamestretch Pullover',
 cur_sub='Massif MSRT00005B-BLACK-REG, MSRT00005T8-TN498-REG, MSRT00005T-TN499-REG Massif Flamestretch Pullover Shirt - Flame Resistant Heavyweight Base Layer Shirt - Quarter-Zip Pullover',
 mt='Massif Flamestretch FR Pullover Base Layer - Anchortex',
 md='Massif Flamestretch Pullover: Massif\u2019s warmest flame-resistant base layer, a quarter-zip fleece with Kevlar and Nomex, in men\u2019s and women\u2019s fit. Shop it at Anchortex, with GSA pricing for buyers.',
 cur_mt='Massif MSRT00005 Flame Resistant Flamestretch Pullover | Anchortex',
 cur_md=PM['cur_md'])
FS_APPS=[('h3','[H2] Applications'),
 ('p',f'Wear the Flamestretch Pullover on its own or over Cool Knit or HotJohns base layers to build a mission-dependent layering system. It is approved by the U.S. Army and Army National Guard, Safe-to-Fly approved by the U.S. Air Force and Air National Guard, approved by NAVAIR for aircrew and flight deck personnel, approved by the U.S. Coast Guard, and approved by the Aviation Management Directorate for wear under a flight suit. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.')]
FS_BODY=[
 ('p','The **Massif Flamestretch\u00ae Pullover** is Massif\u2019s warmest flame-resistant (FR) base layer. Made in the USA from Massif\u2019s Flamestretch\u00ae brushed-back knit fleece with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber, it insulates and wicks moisture away to keep you warm during operations. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Flamestretch\u00ae brushed-back knit fleece fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1','Long-sleeved quarter-zip shirt with inner storm fly and chin guard'),
 ('b1','Internal chest pocket'),
 ('b1','Underarm gussets for maximum range of motion'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Ultra-soft interior with exceptional wicking for moisture management'),
 ('b1','Rolled-forward shoulder seams to alleviate chafing'),
 ('b1',ASTM),
 ('b1','Approvals:'),
 ('b2','Approved by U.S. Army and Army National Guard'),
 ('b2',STF),
 ('b2','USAF Letter of Approval Flame-Resistant Certification'),
 ('b2',NAV),
 ('b2','U.S. Coast Guard Approved'),
 ('b2','National Business Center, Aviation Management Directorate (AMD) approved for wear under a flight suit or under the yellow shirt and green pants'),
 ('b1','Men\u2019s fit (MSRT00005):'),
 ('b2','Sizes: XS-3XL'),
 ('b2','Colors: Black (MSRT00005B-BLACK), Tan 499 (MSRT00005T-TN499)'),
 ('b1','Women\u2019s fit (MSRT00058):'),
 ('b2','Sizes: XS-3XL'),
 ('b2','Colors: Black (MSRT00058B-BLACK), Tan 499 (MSRT00058T-TN499)'),
 ('b1',USA),
 ('b1','Care: machine wash cold, tumble dry low; no bleach or liquid softener; do not dry clean'),
]+FS_APPS+ABOUT
FS_D=dict(FS,tab='MSRT00005 - Flamestretch Pullover',tabh1='MSRT00005: Massif Flamestretch Pullover (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept with errors fixed; approvals one per line; women\u2019s fit added from your price list.',
 var_intro=['From your price list note \u201cadd variants\u201d (women\u2019s Black and Tan 499). Options: Fit, Color, Size. 28 variants, all $257.10 / compare-at $279.46 now, 2 lb (as now).'],
 variants=['Men\u2019s, Black and Tan 499: 14 variants, as now',
  'Women\u2019s, Black: 7 sizes XS-3XL, new, SKU M304725 (MSRT00058B-BLACK)',
  'Women\u2019s, Tan 499: 7 sizes XS-3XL, new, SKU M304725 (MSRT00058T-TN499)'],
 notes=[
 'Approvals: the 6 on our page match Massif\u2019s men\u2019s page. Massif\u2019s women\u2019s page lists only 3 (Army, Safe-to-Fly, AMD), and its approvals page names the Flamestretch Pullover without saying which fit. Written for the whole product, as you said for the pant; on the Massif question list.',
 'Fixed: the AMD line repeats \u201cfor wear under a flight suit or under the yellow shirt and green pants\u201d twice; the en dashes in the Army and Air Force lines became \u201cand\u201d; a typo in the current opening (\u201cthis shirts moves\u201d), now rewritten.',
 'Left out from the current opening: \u201cseamless fit in-between layers without bunching or riding up\u201d and \u201cextreme four-way stretch\u201d. They are not on Massif\u2019s current page or tech sheet.',
 'Subtitle: the current subtitle lists MSRT00005T8-TN498 (Tan 498). It is not on Massif\u2019s website or your price list, so the new subtitle has no part numbers. The variant SKUs skip numbers (M304725-03, -06, -09, -12, -15, -18), probably from removed Tan 498 variants. No change needed.',
 f'Meta description is {len(FS["md"])} characters. The current one is the general Massif text with a typo.',
 'Photos: 2 current photos (Black, Tan 499, 1250\u00d71000). Massif\u2019s women\u2019s fit page has photos; I can add them (short alt text) when the variants are added.',
 ])

# ---------------- Locator Cold Weather Flight Gloves (new sample) ----------------
GL=dict(handle='massif-mglv00012-flame-resistant-cold-weather-flight-gloves',
 mfr=[('Locator Intermediate Cold Weather Flight Glove',M+'product/locator-cold-weather-flight-glove/'),('Military approvals',M+'military-approvals/')],
 sheet=('Locator Intermediate Cold Weather Flight Glove',M+'wp-content/uploads/2025/03/Locator-Intermediate-Cold-Weather-Flight-Glove-Tech-Sheet.pdf'),
 h1='Massif Locator Intermediate Cold Weather FR Flight Gloves \u2013 MGLV00012',
 sub='Flame-Resistant Touchscreen Flight Gloves with Battleshield X\u00ae and Goatskin Leather, Made in the USA',
 cur_h1='Massif MGLV00012 Locator Intermediate Cold Weather Flight Gloves (FR)',
 cur_sub='Massif MGLV00012O-BSXOCV2, MGLV00012O-BSXSGV2 Locator Intermediate Cold Weather Flight Gloves Flame Resistant',
 mt='Massif Locator Cold Weather FR Flight Gloves - Anchortex',
 md='Massif Locator Cold Weather Flight Gloves: flame-resistant Battleshield X gloves with a fleece liner and touchscreen-compatible goatskin. Shop them at Anchortex, with GSA pricing for buyers.',
 cur_mt='Massif MGLV00012 Flame Resistant Cold Weather Flight Gloves | Anchortex',
 cur_md=PM['cur_md'])
GL_APPS=[('h3','[H2] Applications'),
 ('p',f'The Locator gloves are intermediate cold weather flight gloves for aircrew. They are Safe-to-Fly approved by the U.S. Air Force and Air National Guard, approved by NAVAIR for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers, and approved by the U.S. Coast Guard. The goatskin leather works with touchscreens. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.')]
GL_BODY=[
 ('p','The **Massif Locator Intermediate Cold Weather Flight Gloves** are flame-resistant (FR) flight gloves that keep your motor skills working in the cold. They are made in the USA from Massif\u2019s Battleshield X\u00ae fabric with WINDSTOPPER\u00ae technology by GORE-TEX\u00ae LABS and DuPont\u2122 Kevlar\u00ae and Nomex\u00ae, with a fleece lining for warmth and FR conductive goatskin leather for durability, grip, and touchscreen use.'),
 ('b1','Massif\u00ae Battleshield X\u00ae fabric, an FR nylon-faced laminate with a windproof, breathable WINDSTOPPER\u00ae membrane by GORE-TEX\u00ae LABS, with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae'),
 ('b1','Multidirectional stretch and excellent water resistance'),
 ('b1','FR conductive goatskin leather'),
 ('b1','Tactile fit'),
 ('b1','Touchscreen compatible'),
 ('b1','Special-wrapped index finger for optimum directional control'),
 ('b1','Inner wrist concealed elastic for optimal fit'),
 ('b1','Intermediate layer with fleece liner for added warmth'),
 ('b1',ASTM),
 ('b1','Approvals:'),
 ('b2',STF),
 ('b2',NAV),
 ('b2','U.S. Coast Guard Approved'),
 ('b1','Sizes: 5-13'),
 ('b1','Colors: Sage Green (MGLV00012S-BSXSGV2), OCP (MGLV00012O-BSXOCV2)'),
 ('b1',OCPR),
 ('b1',USA),
]+GL_APPS+ABOUT
GL_D=dict(GL,tab='MGLV00012 - Cold Weather Flight Gloves',tabh1='MGLV00012: Massif Locator Intermediate Cold Weather Flight Gloves (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept with one error fixed; approvals one per line. No women\u2019s fit or new colors.',
 var_intro=['No change. Your price list has no new variants for the gloves: 18 variants (OCP and Sage Green, sizes 5 to 13), M304749-01 to -18, $186.20 / compare-at $202.35, 2.48 lb (as now).'],
 variants=[],
 notes=[
 'Fixed: our page says the membrane is \u201cwindproof, waterproof, breathable\u201d. Massif\u2019s tech sheet says \u201cwindproof, breathable membrane\u201d and \u201cexcellent water-resistance\u201d, and Massif\u2019s description says water-resistant, so I left out \u201cwaterproof\u201d.',
 'Subtitle: the current subtitle lists the Sage Green part number as \u201cMGLV00012O-BSXSGV2\u201d. Your price list and Massif use MGLV00012S-BSXSGV2. Fixed in the colors bullet; the new subtitle has no part numbers.',
 'Approvals: Safe-to-Fly, NAVAIR SOASI, and U.S. Coast Guard, as on our page, Massif\u2019s page, and its approvals page (\u201ctouchscreen compatible\u201d).',
 'Collections: the gloves are only in the Massif collection. I linked Military Clothing - Outerwear and suggest adding them there, with the beanie and skull cap (Approach tab).',
 'Care: Massif gives no care instructions for the gloves, so there is no care bullet.',
 f'Meta description is {len(GL["md"])} characters. The current one is the general Massif text with a typo.',
 'Photos: 2 current photos (Sage Green, OCP, 1250\u00d71000). No change needed.',
 ])

# ---------------- tabs ----------------
PM_P=dict(PM,tab='MPNT00069 / MPNT00084 - Flight Pant (Partial)',tabh1='MPNT00069 / MPNT00084: Massif 2-Piece Flight Suit Pant, Military, V2 and V3 Merged (Partial Rewrite)',version='Partial rewrite, re-done Dec 23',vnote='Your Dec 23 comments applied; V2 and V3 merged with men\u2019s and women\u2019s fit; Massif\u2019s bullets kept; approvals one per line.',**PM_VAR,notes=PM_NOTES)
PM_F=dict(PM,tab='MPNT00069 / MPNT00084 - Flight Pant (Full)',tabh1='MPNT00069 / MPNT00084: Massif 2-Piece Flight Suit Pant, Military, V2 and V3 Merged (Full Rewrite)',version='Full rewrite, re-done Dec 23',vnote='Your Dec 23 comments applied; V2 and V3 merged with men\u2019s and women\u2019s fit; everything rewritten in plain language under short H2s, with care, Berry Amendment, and a short FAQ.',**PM_VAR,notes=PM_NOTES)
CK2_P=dict(CK_P,tab='MSRT00009 - Cool Knit T-Shirt (Partial)',tabh1='MSRT00009 / MSRT00055: Massif Cool Knit T-Shirt (Partial Rewrite)',version='Partial rewrite, re-done Dec 23',notes=CK2_NOTES)
CK2_F=dict(CK_F,tab='MSRT00009 - Cool Knit T-Shirt (Full)',tabh1='MSRT00009 / MSRT00055: Massif Cool Knit T-Shirt (Full Rewrite)',version='Full rewrite, re-done Dec 23',notes=CK2_NOTES)
CK2_P['h1']=CK2_F['h1']='Massif Cool Knit FR T-Shirt, Men\u2019s and Women\u2019s Fit \u2013 MSRT00009 / MSRT00055'

PAGES2=[(PM_P,content(PM_P,PM_PARTIAL)),(PM_F,content(PM_F,PM_FULL)),(CK2_P,content(CK2_P,CK2_PARTIAL)),(CK2_F,content(CK2_F,CK2_FULL)),
 (AQZ_D,content(AQZ_D,AQZ_BODY)),(CW_D,content(CW_D,CW_BODY)),(FS_D,content(FS_D,FS_BODY)),(GL_D,content(GL_D,GL_BODY))]
APPS_START=('These flight pants','The Cool Knit T-Shirt is worn','The Advanced Quarter Zip','Massif designed the Elements','Wear the Flamestretch','The Locator gloves')

def checks2():
    bad=0
    allowed_h2={'[H2] Applications','[H2] About Massif','[H2] Features','[H2] Fabric and Approvals','[H2] Sizes, Colors, and Care','[H2] Frequently Asked Questions'}
    for d,items in PAGES2:
        t=d['tab']
        if len(t)>50: print('TAB LEN',t,len(t));bad+=1
        prev=None
        for k,m in items:
            p=plain(m)
            if '\u2014' in p: print('EM DASH',t,p[:60]);bad+=1
            if '  ' in p or p!=p.strip(): print('SPACES',t,p[:60]);bad+=1
            if "'" in p: print('STRAIGHT APOS',t,p[:60]);bad+=1
            if re.search(r"\d'",p) or re.search(r'\d"',p): print('FEET/INCH MARK',t,p[:60]);bad+=1
            if k=='b2' and prev not in('b1','b2'): print('B2 WITHOUT B1',t,p[:60]);bad+=1
            if k=='h3' and p.startswith('[H2]') and p not in allowed_h2: print('H2?',t,p);bad+=1
            if k in('b1','b2') and p.endswith('.') and not p.endswith('measurements.'): print('BULLET DOT',t,p[:60]);bad+=1
            for u in re.findall(r'\]\(([^)]+)\)',m):
                if u.startswith('https://www.anchortex.com/') and not (u.startswith(C) or u.startswith(A) or u==GSA): print('LINK',t,u);bad+=1
            if re.search(r'\bplaceholder\b',p,re.I): print('PLACEHOLDER WORD',t);bad+=1
            prev=k
        start=next(i for i,(k,m) in enumerate(items) if m.startswith('Headings marked'))
        end=next(i for i,(k,m) in enumerate(items) if m=='Meta Title and Description')
        for k,m in items[start:end]:
            if '\u2013' in plain(m): print('EN DASH in body',t,plain(m)[:60]);bad+=1
        if d['h1'].count('\u2013')!=1: print('H1 EN DASH',t);bad+=1
        apps=[plain(m) for k,m in items if k=='p' and m.startswith(APPS_START)]
        aw=len(apps[0].split()) if apps else 0
        words=sum(len(plain(m).split()) for k,m in items[start+1:end] if k!='h3')
        print(f"{t}: H1 {len(d['h1'])} | sub {len(d['sub'])} | MT {len(d['mt'])} | MD {len(d['md'])} | body {words} | apps {aw}")
        if not 50<=len(d['mt'])<=65: print('  MT length!');bad+=1
        if not 140<=len(d['md'])<=195: print('  MD length!');bad+=1
        if not 45<=aw<=90: print('  APPS length!');bad+=1
        if '- Anchortex' not in d['mt']: print('  MT brand');bad+=1
    print('ISSUES',bad)
    return bad

# nested builder (same as frenchcreek/pfc3.py build_nested), optional delete of old content first
def build_nested(tab,items,start=1,del_end=None):
    exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read(),globals())
    text='';paras=[];bolds=[];links=[]
    for kind,md in items:
        t,b,l=parse(md); assert '\n' not in t
        pre='\t' if kind=='b2' else ''
        s=start+U16(text); text+=pre+t+'\n'; e=start+U16(text); o=s+U16(pre)
        paras.append((kind,s,e))
        bolds+=[(o+a,o+c) for a,c in b]; links+=[(o+a,o+c,u) for a,c,u in l]
    R=[]
    if del_end:
        R.append({'deleteParagraphBullets':{'range':{'startIndex':1,'endIndex':del_end,'tabId':tab}}})
        R.append({'deleteContentRange':{'range':{'startIndex':1,'endIndex':del_end,'tabId':tab}}})
        R.append({'updateParagraphStyle':{'range':{'startIndex':1,'endIndex':2,'tabId':tab},'paragraphStyle':{'namedStyleType':'NORMAL_TEXT'},'fields':'namedStyleType'}})
    R.append({'insertText':{'text':text,'location':{'index':start,'tabId':tab}}})
    R.append({'updateTextStyle':{'range':{'startIndex':start,'endIndex':start+U16(text),'tabId':tab},'textStyle':{},'fields':'bold,link,underline,foregroundColor'}})
    R.append({'updateParagraphStyle':{'range':{'startIndex':start,'endIndex':start+U16(text),'tabId':tab},'paragraphStyle':{'namedStyleType':'NORMAL_TEXT'},'fields':'namedStyleType'}})
    sty={'h1':'HEADING_1','h2':'HEADING_2','h3':'HEADING_3'}
    for k,s,e in paras:
        if k in sty: R.append({'updateParagraphStyle':{'range':{'startIndex':s,'endIndex':e,'tabId':tab},'paragraphStyle':{'namedStyleType':sty[k]},'fields':'namedStyleType'}})
    for s,e in bolds: R.append({'updateTextStyle':{'range':{'startIndex':s,'endIndex':e,'tabId':tab},'textStyle':{'bold':True},'fields':'bold'}})
    for s,e,u in links: R.append({'updateTextStyle':{'range':{'startIndex':s,'endIndex':e,'tabId':tab},'textStyle':{'link':{'url':u},'underline':True,'foregroundColor':LINKC},'fields':'link,underline,foregroundColor'}})
    groups=[];i=0
    grp=lambda k:'b' if k in('b1','b2') else k
    while i<len(paras):
        k=paras[i][0]
        if k in('b1','b2','n1'):
            j=i
            while j+1<len(paras) and grp(paras[j+1][0])==grp(k): j+=1
            groups.append((paras[i][1],paras[j][2]-1,'BULLET_DISC_CIRCLE_SQUARE' if k!='n1' else 'NUMBERED_DECIMAL_ALPHA_ROMAN'))
            i=j+1
        else: i+=1
    for s,e,preset in reversed(groups):
        R.append({'createParagraphBullets':{'range':{'startIndex':s,'endIndex':e,'tabId':tab},'bulletPreset':preset}})
    return R,text

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        i=int(sys.argv[2]); tab=sys.argv[3]; de=int(sys.argv[4]) if len(sys.argv)>4 else None
        R,text=build_nested(tab,PAGES2[i][1],del_end=de)
        json.dump(R,open(os.path.join(HERE,f'req2_{i}.json'),'w'),ensure_ascii=True)
        print('requests',len(R),'chars',len(text))
    elif len(sys.argv)>1 and sys.argv[1]=='show':
        for k,t in PAGES2[int(sys.argv[2])][1]: print(k,'|',t)
    else:
        checks2()
