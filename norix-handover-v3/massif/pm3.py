# Massif batch 3 (Dec 24, 2026): the remaining live Massif pages, written in the COPY doc
# 13YRu3vn4Y__qxT8uU2GYYAM_3sx3wMqTX9hR8uwD2Ns (Zeemal: "Copy doc"). Andrew-approved format (main doc Dec 24):
# partial rewrite; H1 "..., Men's or Women's Fit - PN / PN" where a women's fit is added; "Available in men's and
# women's fits."; Massif bullets kept; "Approvals:" + nested one-per-line; sizes/colors grouped by fit with part
# numbers; OCP line + OCP FAQ on OCP products; H2 Applications with collection link; About Massif with GSA line.
# Andrew answers (Questions tab): sizes keep "Regular"; OCP variant "OCP [restricted to US military]"; collections yes;
# photos yes (>= 500x500, short alt); approvals cover men's and women's for now; new variants = base SKU, same price.
# Sources: massif/site3 (Massif pages), massif/spec (coolknit, hotjohns, flamestretch tech sheets),
# massif/live3 (Anchortex JSON + pages, Dec 24), massif/pricelist/rows.json.
# Run: python3 -I pm3.py                 -> checks
#      python3 -I pm3.py build <i> <tabId> -> req3_<i>.json
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'pm2.py')).read().split('\nif __name__')[0]
exec(src)   # pm.py + pm2.py helpers/constants (ABOUT, head, tail, content, STF, NAV, ASTM, USA, OCPR, build_nested ...)

ARMY='Approved by U.S. Army and Army National Guard'
LOA='USAF Letter of Approval Flame-Resistant Certification'
USCG='U.S. Coast Guard Approved'
AMD='National Business Center, Aviation Management Directorate (AMD) approved for wear under a flight suit or under the yellow shirt and green pants'
CBP='Approved for CBP Air and Marine Operations (AMO)'
DEA='DEA Approved'
CARE_B='Care: machine wash cold, tumble dry low; no bleach or liquid softener; do not dry clean'
KN='DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'
CUR_MD='Government and GSA pricing on Massif high performace tactical uniforms and apparel for U.S. military and tactical operators.'
def appr(*xs): return [('b1','Approvals:')]+[('b2',x) for x in xs]
def fit(label,pn,sizes,colors): return [('b1',f'{label} ({pn}):'),('b2','Sizes: '+sizes),('b2','Colors: '+colors)]
MEN='Men\u2019s fit'; WOM='Women\u2019s fit'
AMD_FIX='Fixed: the AMD approval line repeats \u201cfor wear under a flight suit or under the yellow shirt and green pants\u201d twice on our page; the en dashes in the Army and Air Force lines became \u201cand\u201d (our no-dash rule).'
def md_note(d): return f'Meta description is {len(d["md"])} characters. The current one is the general Massif text with a typo (\u201cperformace\u201d).'

# ---------------- 1. Cool Knit Crew ----------------
CC=dict(handle='massif-msrt00010-flame-resistant-cool-knit-long-sleeve-t-shirt',
 mfr=[(MEN,M+'product/cool-knit-crew/'),(WOM,M+'product/cool-knit-crew-womens-fit/'),('Military approvals',M+'military-approvals/')],
 sheet=('Cool Knit Lightweight Base Layers',M+'wp-content/uploads/2025/02/Cool-Knit-Lightweight-Base-Layer-Tech-Sheet.pdf'),
 h1='Massif Cool Knit FR Long Sleeve Crew, Men\u2019s or Women\u2019s Fit \u2013 MSRT00010 / MSRT00056',
 sub='Lightweight Flame-Resistant Long Sleeve Base Layer with Kevlar\u00ae and Nomex\u00ae, Made in the USA',
 cur_h1='Massif MSRT00010 Cool Knit Crew Neck Baselayer Shirt (FR)',
 cur_sub=None,
 mt='Massif Cool Knit FR Long Sleeve Crew Base Layer - Anchortex',
 md='Massif Cool Knit Crew: a lightweight long sleeve flame-resistant base layer with Kevlar and Nomex, in men\u2019s and women\u2019s fit. Shop it at Anchortex, with GSA pricing for buyers.',
 cur_mt=None, cur_md=CUR_MD)
CC_BODY=[
 ('p',f'The **Massif Cool Knit\u00ae Crew** is a lightweight long sleeve flame-resistant (FR) base layer made in the USA from Massif\u2019s Cool Knit\u00ae fabric with {KN}. It wicks sweat away from your skin to keep you cool and prevent saturation, has four-way stretch for a trim fit that keeps its shape, and packs down small. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Long-sleeved base layer with a high neckline for protection'),
 ('b1','Flat seam construction with narrow collar for comfort'),
 ('b1','Underarm gussets for maximum range of motion'),
 ('b1','Highly compressible for easy stowage'),
 ('b1','Exceptional wicking for warm environments and strenuous activity'),
 ('b1','Rolled backward shoulder seams to alleviate chafing'),
 ('b1',ASTM),
]+appr(ARMY,STF,LOA,NAV,USCG,AMD,CBP,DEA)+fit(MEN,'MSRT00010','XS-3XL','Black (MSRT00010B-BLACK), Tan 499 (MSRT00010T-TN499)')+fit(WOM,'MSRT00056','XS-3XL','Black (MSRT00056B-BLACK)')+[
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'The Cool Knit Crew is worn as the first layer under a flight suit or uniform when you need FR protection on your arms, in warm environments and during strenuous activity. It is approved for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel under NAVAIR, and by the U.S. Army, U.S. Air Force, U.S. Coast Guard, CBP Air and Marine Operations, the DEA, and the Aviation Management Directorate. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
CC_D=dict(CC,tab='MSRT00010 - Cool Knit Crew',tabh1='MSRT00010: Massif Cool Knit Crew (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; women\u2019s fit added from your price list.',
 var_intro=['From your price list note \u201cadd variants\u201d (MSRT00056B-BLACK). Options: Size, Color, Fit. 21 variants, all $108.10 / compare-at $117.46 now, 2 lb (as now).'],
 variants=['Men\u2019s, Black and Tan 499: 14 variants, as now (M304720-01 to -14)',
  'Women\u2019s, Black: 7 sizes XS Regular to 3XL Regular, new, SKU M304720 (MSRT00056B-BLACK)'],
 notes=[
 'Approvals: all 8 on our page match Massif\u2019s men\u2019s Cool Knit Crew page and its approvals page. Massif\u2019s women\u2019s page lists none. Written for the whole product, as you said.',
 AMD_FIX,
 'Name: Massif calls it the Cool Knit Crew. Our current title says \u201cCrew Neck Baselayer Shirt\u201d and the URL says \u201clong sleeve t-shirt\u201d, so the H1 uses \u201cLong Sleeve Crew\u201d to keep both search terms. URL unchanged.',
 'Added from Massif\u2019s tech sheet: Made in the USA, Berry Amendment, care instructions.',
 'Women\u2019s colors: Black only (price list MSRT00056B and Massif\u2019s website). Tan 499 is men\u2019s only.',
 md_note(CC),
 'Photos: 2 current photos (Tan 499, Black, 1250\u00d71000). Massif\u2019s women\u2019s fit page has photos; I will add them (short alt text) when the variants are added.',
 ])

# ---------------- 2. Cool Knit Bottom ----------------
CB=dict(handle='massif-mpnt00009-flame-resistant-cool-knit-thermal-drawers',
 mfr=[(MEN,M+'product/cool-knit-bottom/'),(WOM,M+'product/cool-knit-bottom-womens-fit/'),('Military approvals',M+'military-approvals/')],
 sheet=CC['sheet'],
 h1='Massif Cool Knit FR Bottom Base Layer, Men\u2019s or Women\u2019s Fit \u2013 MPNT00009 / MPNT00072',
 sub='Lightweight Flame-Resistant Base Layer Pants with Kevlar\u00ae and Nomex\u00ae, Made in the USA',
 cur_h1='Massif MPNT00009 Cool Knit Baselayer Bottom (FR)',
 cur_sub=None,
 mt='Massif Cool Knit FR Bottom Base Layer Pants - Anchortex',
 md='Massif Cool Knit Bottom: lightweight flame-resistant base layer pants with Kevlar and Nomex, in men\u2019s and women\u2019s fit. Shop them at Anchortex, with GSA pricing for buyers.',
 cur_mt=None, cur_md=CUR_MD)
CB_BODY=[
 ('p',f'The **Massif Cool Knit\u00ae Bottom** is a lightweight flame-resistant (FR) base layer pant made in the USA from Massif\u2019s Cool Knit\u00ae fabric with {KN}. It wicks sweat away from your skin to keep you cool and prevent saturation, has four-way stretch for a trim fit that keeps its shape, and packs down small. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Concealed elastic waistband'),
 ('b1','Front fly with contoured pouch (men\u2019s fit only)'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Crotch gusset for maximum range of motion'),
 ('b1','Highly compressible for easy stowage'),
 ('b1','Exceptional wicking for warm environments and strenuous activity'),
 ('b1','Rolled backward and contoured side seams to alleviate chafing'),
 ('b1',ASTM),
]+appr(ARMY,STF,LOA,NAV,USCG,AMD,CBP,DEA)+fit(MEN,'MPNT00009','XS-3XL','Black (MPNT00009B-BLACK), Tan 499 (MPNT00009T-TN499)')+fit(WOM,'MPNT00072','XS-3XL','Black (MPNT00072B-BLACK)')+[
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'Wear the Cool Knit Bottom as the first layer under flight suit pants or uniform trousers, in warm environments and during strenuous activity. It pairs with the Cool Knit T-Shirt or Crew. It is approved for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel under NAVAIR, and by the U.S. Army, U.S. Air Force, U.S. Coast Guard, CBP Air and Marine Operations, the DEA, and the Aviation Management Directorate. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
CB_D=dict(CB,tab='MPNT00009 - Cool Knit Bottom',tabh1='MPNT00009: Massif Cool Knit Bottom (Partial Rewrite)',version='Partial rewrite',
 vnote=CC_D['vnote'],
 var_intro=['From your price list note \u201cadd variants\u201d (MPNT00072B-BLACK). Options: Size, Color, Fit. 21 variants, all $96.10 / compare-at $104.48 now, 2 lb (as now).'],
 variants=['Men\u2019s, Black and Tan 499: 14 variants, as now (M304722-01 to -14)',
  'Women\u2019s, Black: 7 sizes XS Regular to 3XL Regular, new, SKU M304722 (MPNT00072B-BLACK)'],
 notes=[
 'Approvals: all 8 on our page match Massif\u2019s men\u2019s Cool Knit Bottom page. Massif\u2019s women\u2019s page lists 4 (Army, Safe-to-Fly, AMD, DEA). Written for the whole product, as you said.',
 AMD_FIX,
 'Name: our URL and photo names say \u201cthermal drawers\u201d. Cool Knit is Massif\u2019s lightweight warm-weather layer (HotJohns is the warmer one), so the new H1 says \u201cBottom Base Layer\u201d. URL unchanged.',
 'Front fly: Massif says the contoured pouch is men\u2019s only, so the bullet says so.',
 'Added from Massif\u2019s tech sheet: Made in the USA, Berry Amendment, care instructions.',
 'Women\u2019s colors: Black only (price list MPNT00072B and Massif\u2019s website).',
 md_note(CB),
 'Photos: 2 current photos (Black, Tan 499, 1250\u00d71000). Massif\u2019s women\u2019s fit page has photos; I will add them (short alt text) when the variants are added.',
 ])

# ---------------- 3. HotJohns Crew ----------------
HC=dict(handle='massif-msrt00003-flame-resistant-hotjohns-thermal-crew-shirt',
 mfr=[(MEN,M+'product/hotjohns-crew/'),(WOM,M+'product/hotjohns-crew-womens-fit-fr/'),('Military approvals',M+'military-approvals/')],
 sheet=('HotJohns Midweight Base Layers',M+'wp-content/uploads/2025/02/HotJohns-Midweight-Base-Layer-Tech-Sheet.pdf'),
 h1='Massif HotJohns Midweight FR Crew Shirt, Men\u2019s or Women\u2019s Fit \u2013 MSRT00003 / MSRT00057',
 sub='Midweight Flame-Resistant Thermal Base Layer with Kevlar\u00ae and Nomex\u00ae, Made in the USA',
 cur_h1='Massif MSRT00003 Flame Resistant HotJohns Thermal Crew Shirt',
 cur_sub=None,
 mt='Massif HotJohns Midweight FR Crew Shirt Base Layer - Anchortex',
 md='Massif HotJohns Crew: a midweight flame-resistant thermal base layer with Kevlar and Nomex that keeps you warm and dry, in men\u2019s and women\u2019s fit. Shop it at Anchortex, with GSA pricing.',
 cur_mt=None, cur_md=CUR_MD)
HC_BODY=[
 ('p',f'The **Massif HotJohns\u00ae Crew** is a midweight flame-resistant (FR) base layer made in the USA from Massif\u2019s own midweight knit fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae, for warmth without weight. Wear it next to skin or over a Massif Cool Knit\u00ae layer. It is streamlined for easy layering, breathes well, and wicks moisture away to keep you warm and dry. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Long-sleeved base layer with a high neckline for protection'),
 ('b1','Sleeve cuff thumbholes for greater warmth and coverage (women\u2019s fit)'),
 ('b1','All flat seam construction for comfort'),
 ('b1','Exceptional wicking for moisture management'),
 ('b1','Rolled backward shoulder seams to alleviate chafing'),
 ('b1',ASTM),
]+appr(ARMY,STF,LOA,NAV,USCG,AMD,DEA)+fit(MEN,'MSRT00003','XS-3XL','Black (MSRT00003B-BLACK), Tan 499 (MSRT00003T-TN499)')+fit(WOM,'MSRT00057','XS-3XL','Black (MSRT00057B-BLACK)')+[
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'The HotJohns Crew is the middle layer of Massif\u2019s base layer system, for cool and cold conditions: wear it on its own, over a Cool Knit layer, or under a Flamestretch layer. It is approved for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel under NAVAIR, and by the U.S. Army, U.S. Air Force, U.S. Coast Guard, the DEA, and the Aviation Management Directorate. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
HJ_OLD='Left out from the current page (old Massif text, not on Massif\u2019s current page or tech sheet): ASTM F1506 and the arc rating (ATPV 6.7 cal/cm\u00b2, HRC 1), \u201cPart of the Massif Fire and Ice layering system\u201d, and the marketing lines in the opening. Should we ask Massif whether the arc rating still applies?'
HC_D=dict(HC,tab='MSRT00003 - HotJohns Crew',tabh1='MSRT00003: Massif HotJohns Crew (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; bullets replaced with Massif\u2019s current bullets (our page has old text); approvals one per line; women\u2019s fit added from your price list.',
 var_intro=['From your price list note \u201cadd variants\u201d (MSRT00057B-BLACK). Options: Size, Color, Fit. 21 variants, all $131.40 / compare-at $142.81 now, 2 lb (as now).'],
 variants=['Men\u2019s, Black and Tan 499: 14 variants, as now (M304723-01 to -14)',
  'Women\u2019s, Black: 7 sizes XS Regular to 3XL Regular, new, SKU M304723 (MSRT00057B-BLACK)'],
 notes=[
 'Our page has old Massif text. The bullets now follow Massif\u2019s current HotJohns Crew page and tech sheet.',
 HJ_OLD,
 'Approvals: our page lists only the U.S. Coast Guard. Massif\u2019s men\u2019s page lists 7 (Army, Safe-to-Fly, USAF letter, NAVAIR, Coast Guard, AMD, DEA), all added. Massif\u2019s women\u2019s page lists none. Written for the whole product, as you said.',
 'Thumbholes: only Massif\u2019s women\u2019s page lists sleeve cuff thumbholes, so the bullet says \u201cwomen\u2019s fit\u201d.',
 'Women\u2019s colors: Black only (price list MSRT00057B and Massif\u2019s website).',
 'Subtitle: the current subtitle lists a third color, MSRT00003A-AFDTB. It is not on Massif\u2019s website or your price list, and the page has no variant for it, so the new subtitle has no part numbers.',
 'Photos: image 1 is a Sage Green shirt, but the HotJohns Crew comes only in Black and Tan 499. I suggest replacing it with Massif\u2019s Tan 499 photo, and adding Massif\u2019s women\u2019s fit photos (short alt text) when the variants are added. OK?',
 md_note(HC),
 ])

# ---------------- 4. HotJohns Bottom ----------------
HB=dict(handle='massif-mpnt00005-flame-resistant-hotjohns-thermal-drawers',
 mfr=[(MEN,M+'product/hotjohns-bottom/'),(WOM+' (not on our page)',M+'product/hotjohns-bottom-womens-fit-fr/'),('Military approvals',M+'military-approvals/')],
 sheet=HC['sheet'],
 h1='Massif HotJohns Midweight FR Bottom Base Layer \u2013 MPNT00005',
 sub='Midweight Flame-Resistant Thermal Base Layer Pants with Kevlar\u00ae and Nomex\u00ae, Made in the USA',
 cur_h1='Massif MPNT00005 Flame Resistant HotJohns Thermal Drawers',
 cur_sub=None,
 mt='Massif HotJohns Midweight FR Bottom Base Layer - Anchortex',
 md='Massif HotJohns Bottom: midweight flame-resistant thermal base layer pants with Kevlar and Nomex that keep you warm and dry. Shop them at Anchortex, with GSA pricing for military buyers.',
 cur_mt=None, cur_md=CUR_MD)
HB_BODY=[
 ('p',f'The **Massif HotJohns\u00ae Bottom** is a midweight flame-resistant (FR) base layer pant made in the USA from Massif\u2019s own midweight knit fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae, for warmth without weight. Wear it next to skin or over a Massif Cool Knit\u00ae Bottom. It is streamlined for easy layering, breathes well, and wicks moisture away to keep you warm and dry.'),
 ('b1','Concealed elastic waistband'),
 ('b1','Front fly with contoured pouch'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Lower rise with crotch gusset for a greater range of motion'),
 ('b1','Exceptional wicking for moisture management'),
 ('b1','Rolled backward and contoured side seams to alleviate chafing'),
 ('b1',ASTM),
]+appr(ARMY,STF,LOA,NAV,USCG,AMD,DEA)+[
 ('b1','Sizes: XS-3XL'),
 ('b1','Colors: Black (MPNT00005B-BLACK), Tan 499 (MPNT00005T-TN499)'),
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'The HotJohns Bottom is the middle layer of Massif\u2019s base layer system, for cool and cold conditions: wear it on its own, over a Cool Knit Bottom, or under a Flamestretch Pant. It pairs with the HotJohns Crew. It is approved for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel under NAVAIR, and by the U.S. Army, U.S. Air Force, U.S. Coast Guard, the DEA, and the Aviation Management Directorate. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
HB_D=dict(HB,tab='MPNT00005 - HotJohns Bottom',tabh1='MPNT00005: Massif HotJohns Bottom (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; bullets replaced with Massif\u2019s current bullets (our page has old text); approvals one per line. Men\u2019s fit only (see note 1).',
 var_intro=['No change: 14 variants (Black and Tan 499, XS Regular to 3XL Regular), M304724-01 to -14, $129.60 / compare-at $140.85, 2 lb.'],
 variants=['Men\u2019s, Black: 7 sizes, as now (M304724-01 to -07)','Men\u2019s, Tan 499: 7 sizes, as now (M304724-08 to -14)'],
 notes=[
 'Women\u2019s fit: your price list has the HotJohns Bottom Women\u2019s Fit (MPNT00073B-BLACK, same price), but without an \u201cadd variants\u201d note (the HotJohns Crew has one). So I left it out. Should I add it like the others (H1 \u201cMen\u2019s or Women\u2019s Fit \u2013 MPNT00005 / MPNT00073\u201d, 7 Women\u2019s Black variants, SKU M304724)?',
 'Our page has old Massif text. The bullets now follow Massif\u2019s current HotJohns Bottom page and tech sheet.',
 HJ_OLD.replace('system\u201d, and the marketing','system\u201d, \u201cExtra length keeps ankles covered\u201d, and the marketing'),
 'Approvals: our page lists only the U.S. Coast Guard. Massif\u2019s page lists 7 (Army, Safe-to-Fly, USAF letter, NAVAIR, Coast Guard, AMD, DEA), all added.',
 'Name: \u201cThermal Drawers\u201d in our title is not a Massif name. The H1 uses Massif\u2019s name (HotJohns Bottom), and \u201cthermal\u201d stays in the subtitle and meta description. URL unchanged.',
 md_note(HB),
 'Photos: 2 current photos (Tan 499, Black, 1250\u00d71000). No change.',
 ])

# ---------------- 5. Flamestretch Pant ----------------
FP=dict(handle='massif-mpnt00004-flame-resistant-flamestretch-pants',
 mfr=[(MEN,M+'product/flamestretch-pant/'),(WOM,M+'product/flamestretch-bottom-womens-fit-fr/'),('Military approvals',M+'military-approvals/')],
 sheet=('Flamestretch Heavyweight Base Layer',M+'wp-content/uploads/2026/06/Flamestretch%C2%AE-Heavyweight-Base-Layer-Tech-Sheet.pdf'),
 h1='Massif Flamestretch FR Pant Base Layer, Men\u2019s or Women\u2019s Fit \u2013 MPNT00004 / MPNT00074',
 sub='Heavyweight Flame-Resistant Fleece Base Layer Pants with Kevlar\u00ae and Nomex\u00ae, Made in the USA',
 cur_h1='Massif MPNT00004 Flamestretch Baselayer Pants (FR)',
 cur_sub=None,
 mt='Massif Flamestretch FR Pant Heavyweight Base Layer - Anchortex',
 md='Massif Flamestretch Pant: Massif\u2019s warmest flame-resistant base layer pants, in fleece with Kevlar and Nomex, in men\u2019s and women\u2019s fit. Shop them at Anchortex, with GSA pricing for buyers.',
 cur_mt=None, cur_md=CUR_MD)
FP_BODY=[
 ('p','The **Massif Flamestretch\u00ae Pant** is Massif\u2019s warmest flame-resistant (FR) base layer pant. Made in the USA from Massif\u2019s Flamestretch\u00ae brushed-back knit fleece with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber, it insulates and wicks moisture away to keep you warm during operations. Available in men\u2019s and women\u2019s fits.'),
 ('b1','Flamestretch\u00ae brushed-back knit fleece fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1','Concealed elastic waistband'),
 ('b1','Front fly opening (men\u2019s fit only)'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Ultra-soft interior with exceptional wicking for moisture management'),
 ('b1','Rolled-forward and contoured side seams to alleviate chafing'),
 ('b1',ASTM),
]+appr(ARMY,STF,LOA,NAV,USCG,AMD)+fit(MEN,'MPNT00004','XS-3XL','Black (MPNT00004B-BLACK), Tan 499 (MPNT00004T-TN499)')+fit(WOM,'MPNT00074','XS-3XL','Black (MPNT00074B-BLACK), Tan 499 (MPNT00074T-TN499)')+[
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'Wear the Flamestretch Pant on its own or over Cool Knit or HotJohns base layers to build a mission-dependent layering system for cold conditions. It pairs with the Flamestretch Pullover. It is approved by the U.S. Army and Army National Guard, Safe-to-Fly approved by the U.S. Air Force and Air National Guard, approved by NAVAIR for aircrew and flight deck personnel, approved by the U.S. Coast Guard, and approved by the Aviation Management Directorate for wear under a flight suit. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
FP_D=dict(FP,tab='MPNT00004 - Flamestretch Pant',tabh1='MPNT00004: Massif Flamestretch Pant (Partial Rewrite)',version='Partial rewrite',
 vnote=CC_D['vnote'],
 var_intro=['From your price list note \u201cadd variants\u201d (women\u2019s Black and Tan 499). Options: Size, Color, Fit. 28 variants, all $249.90 / compare-at $271.65 now.'],
 variants=['Men\u2019s, Black and Tan 499: 14 variants, as now (all SKU M304726)',
  'Women\u2019s, Black: 7 sizes XS Regular to 3XL Regular, new, SKU M304726 (MPNT00074B-BLACK)',
  'Women\u2019s, Tan 499: 7 sizes XS Regular to 3XL Regular, new, SKU M304726 (MPNT00074T-TN499)'],
 notes=[
 'Approvals: the 6 on our page match Massif\u2019s men\u2019s page. Massif\u2019s women\u2019s page lists 3 (Army, Safe-to-Fly, AMD). Written for the whole product, as you said.',
 AMD_FIX,
 'Left out from the current opening: \u201cseamless fit in-between layers without bunching or riding up\u201d and \u201cextreme four-way stretch\u201d (not on Massif\u2019s current page or tech sheet), same as the Flamestretch Pullover.',
 'SKUs: all 14 current variants use M304726 with no -01, -02... (the other Massif pages have them). I did not change them; you may want to number them in your import.',
 'Weights: the current variants are 9.01 lb and 10.85 lb, while the other Massif base layers are 2 lb. Probably wrong; I did not change them. The new women\u2019s variants: 2 lb like the Flamestretch Pullover, or copy the men\u2019s?',
 'Collections: this page is also in \u201cWork Clothing - Base Layer Workwear & Thermal Undergarments\u201d (tag \u201cBase Layer and Thermal Underwear\u201d), the only Massif product there. Keep it or remove the tag?',
 'Front fly: Massif says the front fly is men\u2019s only, so the bullet says so.',
 md_note(FP),
 'Photos: 2 current photos (Black, Tan 499, 1250\u00d71000). Massif\u2019s women\u2019s fit page has photos; I will add them (short alt text) when the variants are added.',
 ])

# ---------------- 6. Flamestretch Uni ----------------
FU=dict(handle='massif-mopc00001-flame-resistant-flamestretch-union-suit',
 mfr=[('Flamestretch Uni',M+'product/flamestretch-uni/'),('Military approvals',M+'military-approvals/')],
 sheet=FP['sheet'],
 h1='Massif Flamestretch Uni FR Union Suit Base Layer \u2013 MOPC00001',
 sub='Heavyweight Flame-Resistant One-Piece Base Layer for Dry Suits and Flight Suits, Made in the USA',
 cur_h1='Massif MOPC00001 Flamestretch Uni - Flame Resistant Baselayer Union Suit',
 cur_sub=None,
 mt='Massif Flamestretch Uni FR Union Suit Base Layer - Anchortex',
 md='Massif Flamestretch Uni: a heavyweight flame-resistant union suit in Kevlar and Nomex fleece, made to wear under a dry suit or flight suit. Shop it at Anchortex, with GSA pricing for buyers.',
 cur_mt=None, cur_md=CUR_MD)
FU_BODY=[
 ('p','The **Massif Flamestretch\u00ae Uni** is a one-piece flame-resistant (FR) union suit and Massif\u2019s warmest base layer. It is made in the USA from Massif\u2019s Flamestretch\u00ae brushed-back knit fleece with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber, insulates, and wicks moisture away to keep you warm. Massif designed it for work under a dry suit where flame and arc hazards are present, and it also works under a flight suit or Massif outer shell garments.'),
 ('b1','Flamestretch\u00ae brushed-back knit fleece fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1','Uni with two-way center-front zipper opening for easy donning'),
 ('b1','Convenient fly opening with inner storm fly'),
 ('b1','Contoured sleeves with sleeve cuff thumbholes'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Ultra-soft interior with exceptional wicking for moisture management'),
 ('b1','Rolled backward underarm seams and side panels to help alleviate chafing'),
 ('b1',ASTM),
]+appr(ARMY,STF,LOA,NAV,USCG)+[
 ('b1','Sizes: XS-3XL'),
 ('b1','Color: Black (MOPC00001B-BLACK)'),
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'The Flamestretch Uni is worn under a dry suit, a flight suit, or Massif outer shell garments when you need FR protection and warmth in one piece, with no gap at the waist. Wear it on its own or over Cool Knit or HotJohns base layers. It is approved by the U.S. Army and Army National Guard, Safe-to-Fly approved by the U.S. Air Force and Air National Guard, approved by NAVAIR, and approved by the U.S. Coast Guard. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
FU_D=dict(FU,tab='MOPC00001 - Flamestretch Uni',tabh1='MOPC00001: Massif Flamestretch Uni (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept with errors fixed; approvals one per line. No women\u2019s fit (Massif makes the Uni in one fit).',
 var_intro=['No change: 7 variants (Black, XS Regular to 3XL Regular), M304728-01 to -07, $451.90 / compare-at $491.17.'],
 variants=['Black: 7 sizes XS Regular to 3XL Regular, as now (M304728-01 to -07)'],
 notes=[
 'Approvals: our page and Massif\u2019s Uni page list 4 (Army, Safe-to-Fly, USAF letter, Coast Guard). Massif\u2019s approvals page also names the Flamestretch Uni on the NAVAIR SOASI list, so I added NAVAIR. OK?',
 'Fixed: typo \u201cMassaif\u201d; en dashes in the Army and Air Force lines became \u201cand\u201d; empty paragraph and old About Massif text replaced.',
 'Sizes: our page says XS-2XL, but we have 7 variants XS to 3XL and your price list has 3XL (MOPC00001B-BLACK-3XL). Massif\u2019s website shows XS-2XL only. I wrote XS-3XL to match the variants and price list. OK?',
 'Weights: the current variants are 17.08 lb and 19.8 lb, while the other Massif base layers are 2 lb. Probably wrong; I did not change them.',
 'Collections: as you agreed on the Approach tab, Base Layer only (remove the \u201cMilitary Clothing - Shirts and Pants\u201d tag).',
 'Name: Massif calls it the Flamestretch Uni; \u201cunion suit\u201d is the common search term (our URL and title already use it), so the H1 has both.',
 md_note(FU),
 'Photos: 4 current photos (front, back, collar, flat, 1250\u00d71000). No change.',
 ])

APPS_START=APPS_START+('The Cool Knit Crew','Wear the Cool Knit Bottom','The HotJohns','Wear the Flamestretch Pant','The Flamestretch Uni')

# current H1 / subtitle / SEO from the live page (filled at import, so nothing is typed by hand)
def live_fill(d):
    j=json.load(open(os.path.join(HERE,'live3',d['handle']+'.json')))['product']
    h=open(os.path.join(HERE,'live3',d['handle']+'.html'),encoding='utf-8').read()
    import html as H
    assert j['title']==d['cur_h1'],(j['title'],d['cur_h1'])
    t=re.search(r'<title>(.*?)</title>',h,re.S).group(1).strip()
    sub=re.search(r'<p class="product-subtitle__new mpn">(.*?)</p>',h,re.S)
    md=re.search(r'<meta name="description" content="([^"]*)"',h)
    if d['cur_mt'] is None: d['cur_mt']=H.unescape(re.sub(r'\s+',' ',t))
    if d['cur_sub'] is None: d['cur_sub']=H.unescape(re.sub(r'<[^>]+>','',sub.group(1)).strip()) if sub else '(none)'
    if md: assert H.unescape(md.group(1)).strip()==d['cur_md'],(H.unescape(md.group(1)),)
for d in (CC_D,CB_D,HC_D,HB_D,FP_D,FU_D): live_fill(d)
PAGES3=[(d,content(d,b)) for d,b in [(CC_D,CC_BODY),(CB_D,CB_BODY),(HC_D,HC_BODY),(HB_D,HB_BODY),(FP_D,FP_BODY),(FU_D,FU_BODY)]]

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        i=int(sys.argv[2]); tab=sys.argv[3]; de=int(sys.argv[4]) if len(sys.argv)>4 else None
        R,text=build_nested(tab,PAGES3[i][1],del_end=de)
        json.dump(R,open(os.path.join(HERE,f'req3_{i}.json'),'w'),ensure_ascii=True)
        print('requests',len(R),'chars',len(text))
    elif len(sys.argv)>1 and sys.argv[1]=='show':
        for k,t in PAGES3[int(sys.argv[2])][1]: print(k,'|',t)
    else:
        PAGES2=PAGES3; checks2()
