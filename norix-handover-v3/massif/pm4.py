# Massif batch 4 (Dec 25, 2026): accessories + PCU Level 2, COPY doc 13YRu3vn4Y__qxT8uU2GYYAM_3sx3wMqTX9hR8uwD2Ns.
# Same format as pm3.py. Sources: site4 (Massif pages incl. care + approvals tabs), spec4 (tech sheets),
# live4 (Anchortex JSON + pages Dec 25), pricelist/rows.json, site/pg_military-approvals.txt, img4 (photo checks).
# Run: python3 -I pm4.py | build <i> <tabId> -> req4_<i>.json | show <i>
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'pm3.py')).read().split('\nif __name__')[0])

AMD_FIX1='Fixed: the AMD approval line repeats \u201cfor wear under a flight suit or under the yellow shirt and green pants\u201d twice (on our page and on Massif\u2019s page).'
HEAD_SIZES='Sizes: S/M (head 22-22\u00be\u201d) and L/XL (head 23\u00bd-24\u00bd\u201d)'
CARE_PCU='Care: machine wash cold and line dry; no bleach, fabric softener, or dryer sheets; do not iron or dry clean; wash separately for best results'
APPR_PAGE='Military approvals'
def mfr1(name,slug): return [(name,M+'product/'+slug+'/'),(APPR_PAGE,M+'military-approvals/')]

# ---------------- 1. Flamestretch Beanie ----------------
BE=dict(handle='massif-mhdw00001-flame-resistant-flamestretch-beanie',
 mfr=mfr1('Flamestretch Beanie','flamestretch-beanie'),
 sheet=('Flamestretch Beanie',M+'wp-content/uploads/2025/03/Flamestretch%C2%AE-Beanie.pdf'),
 h1='Massif Flamestretch FR Fleece Beanie \u2013 MHDW00001',
 sub='Flame-Resistant Stretch Fleece Beanie with Kevlar\u00ae and Nomex\u00ae, Worn Alone or Under a Helmet, Made in the USA',
 cur_h1='Massif MHDW00001 Flamestretch Beanie (FR)', cur_sub=None,
 mt='Massif Flamestretch FR Fleece Beanie Cap - Anchortex',
 md='Massif Flamestretch Beanie: a flame-resistant stretch fleece beanie with Kevlar and Nomex, worn alone or under a helmet in the cold. Shop it at Anchortex, with GSA pricing.',
 cur_mt=None, cur_md=CUR_MD)
BE_BODY=[
 ('p',f'The **Massif Flamestretch\u00ae Beanie** is a form-fitting flame-resistant (FR) stretch fleece beanie made in the USA from Massif\u2019s Flamestretch\u00ae fabric with {KN}. Wear it on its own or under a helmet in cold conditions. It is soft and comfortable and wicks moisture away from your head.'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Massif\u00ae embroidered logo on head band'),
 ('b1','Ultra-soft interior with exceptional wicking for moisture management'),
 ('b1',ASTM),
]+appr(LOA,NAV,USCG,AMD)+[
 ('b1',HEAD_SIZES),
 ('b1','Colors: Black with black logo (MHDW00001B-BLACKEMBBK), Tan 499 (MHDW00001T-TN499EMBT4)'),
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'The Flamestretch Beanie keeps your head warm in cold conditions, on its own or under a helmet, and pairs with the Flamestretch Pullover and Pant. It has a USAF Letter of Approval for flame resistance and is approved by NAVAIR for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel, by the U.S. Coast Guard, and by the Aviation Management Directorate. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+ABOUT
BE_D=dict(BE,tab='MHDW00001 - Flamestretch Beanie',tabh1='MHDW00001: Massif Flamestretch Beanie (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; head sizes added from Massif\u2019s size chart.',
 var_intro=['No change: 4 variants (S/M and L/XL in Black and Tan 499), $34.70 / compare-at $37.70, 1.05 lb.'],
 variants=['Black: S/M (M304730-01), L/XL (M304730-03)','Tan 499: S/M (M304730-04), L/XL (M304730-06)'],
 notes=[
 'Approvals: the 4 on our page match Massif\u2019s beanie page and its approvals page (USAF letter, NAVAIR, Coast Guard; AMD approves Flamestretch products).',
 AMD_FIX1,
 'Sizes: our page says S-XL. Massif sells S/M and L/XL, so the bullet lists both with the head sizes from Massif\u2019s size chart.',
 'Colors: Massif calls the black one \u201cBlack/Black\u201d (black logo on black). The variant name \u201cBlack\u201d stays.',
 'Added from Massif\u2019s tech sheet and page: Made in the USA, Berry Amendment, care instructions.',
 'Collections: stays in Outerwear (as now, with the skull cap and gloves).',
 md_note(BE),
 'Photos: 2 current photos (Black, Tan 499, 1250\u00d71000), the same photos Massif uses. No change.',
 ])

# ---------------- 2. Cool Knit Skull Cap ----------------
SK=dict(handle='massif-mhdw00008-flame-resistant-cool-knit-skull-cap',
 mfr=mfr1('Cool Knit Skull Cap','cool-knit-skull-cap'),
 sheet=('Cool Knit Skull Cap',M+'wp-content/uploads/2025/03/Cool-Knit%C2%AE-Skull-Cap-Tech-Sheet.pdf'),
 h1='Massif Cool Knit FR Skull Cap for Flight Helmets \u2013 MHDW00008',
 sub='Lightweight Flame-Resistant Skull Cap with Ear Coverage, Kevlar\u00ae and Nomex\u00ae, Made in the USA',
 cur_h1='Massif MHDW00008 Flame Resistant Cool Knit Skull Cap', cur_sub=None,
 mt='Massif Cool Knit FR Skull Cap for Flight Helmets - Anchortex',
 md='Massif Cool Knit Skull Cap: a lightweight flame-resistant cap with Kevlar and Nomex that covers your ears and wicks sweat under a flight helmet. Shop it at Anchortex, with GSA pricing.',
 cur_mt=None, cur_md=CUR_MD)
SK_BODY=[
 ('p',f'The **Massif Cool Knit\u00ae Skull Cap** is a lightweight flame-resistant (FR) cap made in the USA to wear under a flight helmet in hot weather. Its shaped headband covers your ears, and Massif\u2019s Cool Knit\u00ae fabric with {KN} wicks moisture away from your head and dries fast. It has four-way stretch for a trim fit that keeps its shape, and packs down small.'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Highly compressible for easy stowage'),
 ('b1','Exceptional wicking for warm environments and strenuous activity'),
 ('b1',ASTM),
]+appr(LOA,NAV,AMD)+[
 ('b1',HEAD_SIZES),
 ('b1','Color: Tan 499 (MHDW00008T-TN499)'),
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'Wear the Cool Knit Skull Cap under a flight helmet in hot weather or during strenuous activity, with the Cool Knit T-Shirt, Crew, and Bottom. It has a USAF Letter of Approval for flame resistance and is approved by NAVAIR for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel, and by the Aviation Management Directorate. Explore more [Military Clothing: Outerwear]({OUT}) at Anchortex.'),
]+ABOUT
SK_D=dict(SK,tab='MHDW00008 - Cool Knit Skull Cap',tabh1='MHDW00008: Massif Cool Knit Skull Cap (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; head sizes added from Massif\u2019s size chart.',
 var_intro=['No change: 2 variants (S/M and L/XL in Tan 499), $29.70 / compare-at $32.26, 0.8 lb.'],
 variants=['Tan 499: S/M (M304731-01), L/XL (M304731-02)'],
 notes=[
 'Approvals: the 3 on our page match Massif\u2019s skull cap page. Massif\u2019s approvals page names the skull cap under NAVAIR, but its USAF letter list names only the Cool Knit T-Shirt, Crew, and Bottom. I kept the USAF letter because Massif\u2019s skull cap page lists it.',
 'CBP Air and Marine Operations and the DEA approve \u201cCool Knit products\u201d on Massif\u2019s approvals page, but the skull cap page does not list them, so I did not add them.',
 AMD_FIX1,
 'Name: \u201cfor Flight Helmets\u201d added to the H1 because that is what Massif made it for. URL unchanged.',
 'Added from Massif\u2019s tech sheet and page: head sizes, Made in the USA, Berry Amendment, care instructions.',
 'Collections: stays in Outerwear (as now).',
 md_note(SK),
 'Photos: 1 current photo (front, 1250\u00d71000). Massif has a back photo and a side photo (1080\u00d71350). I suggest adding both with short alt text. OK?',
 ])

# ---------------- 3. Flamestretch Sock System ----------------
SO=dict(handle='massif-msox00001-flame-resistant-flamestretch-sock-system',
 mfr=mfr1('Flamestretch Sock System','flamestretch-sock-system'),
 sheet=('Flamestretch Sock System',M+'wp-content/uploads/2025/03/Flamestretch%C2%AE-Sock-System-Tech-Sheet.pdf'),
 h1='Massif Flamestretch FR Sock System with Darn Tough Inner Socks \u2013 MSOX00001',
 sub='Two-Sock System: Darn Tough Wool Inner Sock and Flame-Resistant Flamestretch\u00ae Outer Sock, Made in the USA',
 cur_h1='Massif MSOX00001 Flame Resistant Flamestretch Sock System', cur_sub=None,
 mt='Massif Flamestretch FR Sock System with Darn Tough - Anchortex',
 md='Massif Flamestretch Sock System: a Darn Tough wool inner sock and a flame-resistant Flamestretch outer sock that keep your feet warm, even when wet. Shop it at Anchortex, with GSA pricing.',
 cur_mt=None, cur_md=CUR_MD)
SO_BODY=[
 ('p',f'The **Massif Flamestretch\u00ae Sock System** pairs a low-profile wool inner sock by Darn Tough with a flame-resistant (FR) outer sock made from Massif\u2019s Flamestretch\u00ae brushed-back knit fleece with {KN}. Together they give comfort and support in normal and wet conditions: the inner sock manages moisture and stays warm when wet.'),
 ('b1','2-sock system: one pair of Darn Tough wool inner socks and one pair of Massif Flamestretch\u00ae fleece outer socks'),
 ('b1','All flat seam construction for comfort'),
 ('b1','Ultra-soft interior with exceptional wicking for moisture management'),
 ('b1',ASTM),
]+appr('Approved by AFSFC Cold Weather Gear (CWG)',NAV,USCG,AMD)+[
 ('b1','Sizes: S, M, L, XL by shoe size (men\u2019s US 5\u00bd-7\u00bd, 8-9\u00bd, 10-12, 12\u00bd-14\u00bd)'),
 ('b1','Color: Black (MSOX00001B-BLACK)'),
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'Wear the Flamestretch Sock System in cold or wet conditions, as part of Massif\u2019s Flamestretch layering with the Pullover, Pant, and Beanie. It is approved by NAVAIR for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel, by the U.S. Coast Guard, and by the Aviation Management Directorate, and Massif lists it as approved by AFSFC Cold Weather Gear. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
SO_D=dict(SO,tab='MSOX00001 - Flamestretch Sock System',tabh1='MSOX00001: Massif Flamestretch Sock System (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line; shoe sizes added from Massif\u2019s size chart.',
 var_intro=['No change: 4 variants (S Regular to XL Regular, Black), M304727-01 to -04, $90.10 / compare-at $97.97.'],
 variants=['Black: S, M, L, XL Regular, as now (M304727-01 to -04)'],
 notes=[
 'Approvals: our page and Massif\u2019s sock page list 3 (AFSFC Cold Weather Gear, Coast Guard, AMD). Massif\u2019s approvals page also names the Sock System on the NAVAIR SOASI list, so I added NAVAIR (same as the Flamestretch Uni). OK?',
 'Massif\u2019s approvals page does not name the socks on its AFSFC Cold Weather Gear list. I kept that approval because Massif\u2019s sock page lists it.',
 AMD_FIX1+' Also fixed the typo \u201cFlametretch\u201d (on both pages).',
 'Left out \u201cmerino\u201d: our subtitle says merino wool, but Massif\u2019s current page and tech sheet say \u201cwool\u201d. Massif\u2019s photo names the inner sock \u201cDarn Tough Micro Crew Lightweight Tactical Sock\u201d; it is not in Massif\u2019s text, so I left it out.',
 'Sizes: shoe sizes from Massif\u2019s chart (men\u2019s US). Women\u2019s US: S 7\u00bd-9\u00bd, M 10-11\u00bd, L 12-14.',
 'Weights: the variants are 4.8 lb each, which looks high for one pack of socks. I did not change them.',
 md_note(SO),
 'Photos: the current photo (500\u00d7400) is the same image as Massif\u2019s 1250\u00d71000 version. I suggest replacing it with the larger one (short alt text). OK?',
 ])

# ---------------- 4. Breeze Boxer Briefs ----------------
BB=dict(handle='massif-mund00001-flame-resistant-breeze-boxer-briefs',
 mfr=mfr1('Breeze Boxer Brief','breeze-boxer-briefs'),
 sheet=('Breeze Boxer Brief',M+'wp-content/uploads/2025/05/Breeze%E2%84%A2-Boxer-Brief-Tech-Sheet.pdf'),
 h1='Massif Breeze FR Boxer Briefs, Lightweight Flame-Resistant Underwear \u2013 MUND00001',
 sub='Flame-Resistant Micro-Mesh Boxer Brief with 6\u00bd\u201d Inseam and Four-Way Stretch, Made in the USA',
 cur_h1='Massif MUND00001 Breeze Boxer Briefs (FR)', cur_sub=None,
 mt='Massif Breeze Flame-Resistant Boxer Briefs - Anchortex',
 md='Massif Breeze Boxer Brief: lightweight flame-resistant underwear in a breathable four-way stretch micro-mesh, with a 6.5 inch inseam. Shop it at Anchortex, with GSA pricing.',
 cur_mt=None, cur_md=CUR_MD)
BB_BODY=[
 ('p','The **Massif Breeze\u2122 Boxer Brief** is lightweight flame-resistant (FR) underwear made in the USA from Massif\u2019s own micro-mesh knit fabric. It has a streamlined, athletic fit that is comfortable and supportive, and the soft four-way stretch fabric breathes well and wicks moisture.'),
 ('b1','Concealed elastic waistband boxer brief with 6\u00bd\u201d inseam'),
 ('b1','Front fly with contoured supportive pouch'),
 ('b1','All flat seam construction and leg gusset for comfort'),
 ('b1','Flame-resistant, lightweight, highly breathable, and moisture-wicking'),
 ('b1','4-way stretch proprietary Massif\u00ae micro-mesh knit fabric'),
 ('b1',ASTM),
]+appr(LOA,USCG)+[
 ('b1','Sizes: XS-2XL'),
 ('b1','Color: Tan 499 (MUND00001T-TAN499)'),
 ('b1',USA),('b1',CARE_B),
 ('h3','[H2] Applications'),
 ('p',f'Wear the Breeze Boxer Brief as your first layer under a flight suit, a combat uniform, or Massif base layers, so FR protection starts next to your skin. It has a USAF Letter of Approval for flame resistance and is approved by the U.S. Coast Guard. Pair it with the Cool Knit or HotJohns base layers for a full FR layering system. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
BB_D=dict(BB,tab='MUND00001 - Breeze Boxer Briefs',tabh1='MUND00001: Massif Breeze Boxer Briefs (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; approvals one per line.',
 var_intro=['No change: 6 variants (XS Regular to 2XL Regular, Tan 499), M304748-01 to -06, $51.10 / compare-at $55.49.'],
 variants=['Tan 499: XS to 2XL Regular, as now (M304748-01 to -06)'],
 notes=[
 'Approvals: the 2 on our page (USAF letter, Coast Guard) match Massif\u2019s boxer page and its approvals page.',
 'Color: our subtitle says MUND00001N-NVTAN-REG and the color line says \u201cTan499, Tan\u201d. Massif\u2019s website and your price list have one color, Tan 499 (MUND00001T-TAN499), so the new text has Tan 499 only. The variants are already Tan 499.',
 'Left out from our opening: \u201cextensively field-tested to prove it won\u2019t bunch, ride up, or chafe\u201d (old Massif text, not on Massif\u2019s current page or tech sheet) and Massif\u2019s line \u201cwe bet you\u2019ll wear it on your day off\u201d.',
 'Added from Massif\u2019s tech sheet and page: Made in the USA, Berry Amendment, care instructions.',
 'Weights: the variants are 3.36 lb (2XL 4.6 lb), which looks high for underwear. I did not change them.',
 md_note(BB),
 'Photos: 3 current photos (front 500\u00d7500, back and flat 1250\u00d71000). No change.',
 ])

# ---------------- 5/6. PCU Level 2 ----------------
PCU_SHEET=('PCU Level 2 Midweight Base Layer',M+'wp-content/uploads/2025/02/PCU-Level-2-Midweight-Base-Layer-Tech-Sheet.pdf')
CWG='Approved by AFSFC Cold Weather Gear (CWG)'
PCU_60='Left out: \u201cthe PCU system protects down to -60\u00b0\u201d (no unit given, and it is not on Massif\u2019s PCU Level 2 tech sheet).'
PQ=dict(handle='massif-msrt00025-pcu-level-2-quarter-zip-shirt-non-fr',
 mfr=mfr1('PCU Level 2 Pullover','pcu-level2-zipneck'), sheet=PCU_SHEET,
 h1='Massif PCU Level 2 Quarter Zip Pullover, Non-FR Midweight Base Layer \u2013 MSRT00025',
 sub='Protective Combat Uniform Level 2 Midweight Shirt in Polartec\u00ae Power Grid, Regular and Long, Made in the USA',
 cur_h1='Massif MSRT00025 PCU Level 2 Pullover Quarter Zip Shirt (Non-FR)', cur_sub=None,
 mt='Massif PCU Level 2 Quarter Zip Pullover, Non-FR - Anchortex',
 md='Massif PCU Level 2 Pullover: a non-FR midweight quarter zip base layer in Polartec Power Grid, the warm second layer of the PCU system. Shop it at Anchortex, with GSA pricing.',
 cur_mt=None, cur_md=CUR_MD)
PQ_BODY=[
 ('p','The **Massif PCU Level 2 Pullover** is the warm second layer in the Protective Combat Uniform (PCU) system, developed for Special Operators who work in extreme conditions. It is a midweight quarter zip base layer made in the USA from Polartec\u00ae Power Grid fabric, which wicks well, dries fast, and keeps you warm without weight. Its ergonomic shape and smart seam placement avoid pressure points from stacked seams. It is not flame resistant (non-FR).'),
 ('b1','Quarter-zip midweight knit shirt with inner storm fly and chin guard'),
 ('b1','Ergonomically shaped for an exceptional fit'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Smart seam integration helps alleviate chafing'),
 ('b1','Non-FR garment'),
]+appr(CWG)+[
 ('b1','Sizes: XS-2XL in Regular and Long'),
 ('b1','Color: Tan 499 (MSRT00025T-TN499)'),
 ('b1',USA),('b1',CARE_PCU),
 ('h3','[H2] Applications'),
 ('p',f'Wear the PCU Level 2 Pullover over a next-to-skin base layer when that layer is not warm enough, and under a shell in cold weather. It pairs with the PCU Level 2 Pant and is approved by AFSFC Cold Weather Gear. It is not flame resistant, so choose an FR layer such as the Massif Flamestretch Pullover when your job requires flame resistance. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
PQ_D=dict(PQ,tab='MSRT00025 - PCU Level 2 Pullover',tabh1='MSRT00025: Massif PCU Level 2 Pullover, Non-FR (Partial Rewrite)',version='Partial rewrite',
 vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept; non-FR stated clearly; care added from Massif\u2019s page.',
 var_intro=['No change: 12 variants (XS to 2XL in Regular and Long, Tan 499), M304734-01 to -12, $86.30 / compare-at $93.83.'],
 variants=['Tan 499, Regular: XS to 2XL, as now (M304734-01 to -06)','Tan 499, Long: XS to 2XL, as now (M304734-07 to -12)'],
 notes=[
 'Name: Massif calls it the PCU Level 2 Pullover; our title says \u201cQuarter Zip Shirt\u201d. The H1 uses both. URL unchanged.',
 'Fabric: our page says Polartec Power Dry. Massif\u2019s current pullover page and the PCU Level 2 tech sheet say Polartec Power Grid, so I used Power Grid.',
 PCU_60,
 'Approval: AFSFC Cold Weather Gear matches Massif\u2019s page and its approvals page (\u201cLevel 2 Pullover and Pant\u201d).',
 'Variants: the color option value is \u201cTan 499 - MSRT00025T-TN499\u201d (other Massif pages use \u201cTan 499\u201d). Left as is.',
 'Weights: the variants are 6.62 lb (XL and 2XL Long 7.62 lb), which looks high. I did not change them.',
 md_note(PQ),
 'Photos: 1 current photo (front, 1250\u00d71000). Massif has a back photo (1080\u00d71350). I suggest adding it with short alt text. OK?',
 ])

PP=dict(handle='massif-mpnt00030-pcu-level-2-pants-non-fr',
 mfr=mfr1('PCU Level 2 Pant','pcu-level2-pant'), sheet=PCU_SHEET,
 h1='Massif PCU Level 2 Pant, Non-FR Midweight Base Layer Bottom \u2013 MPNT00030',
 sub='Protective Combat Uniform Level 2 Midweight Pant in Polartec\u00ae Power Grid, Regular and Long, Made in the USA',
 cur_h1='Massif MPNT00030T PCU Level 2 Pants (Non-FR)', cur_sub=None,
 mt='Massif PCU Level 2 Pant, Non-FR Base Layer Bottom - Anchortex',
 md='Massif PCU Level 2 Pant: non-FR midweight base layer pants in Polartec Power Grid, the warm second layer of the PCU system, in Regular and Long. Shop them at Anchortex, with GSA pricing.',
 cur_mt=None, cur_md=CUR_MD)
PP_BODY=[
 ('p','The **Massif PCU Level 2 Pant** is the warm second layer in the Protective Combat Uniform (PCU) system, developed for Special Operators who work in extreme conditions. It is a midweight base layer pant made in the USA from Polartec\u00ae Power Grid fabric, which wicks well, dries fast, and keeps you warm without weight. Its ergonomic shape and smart seam placement avoid pressure points from stacked seams. It is not flame resistant (non-FR).'),
 ('b1','Midweight knit pants with exposed soft elastic waistband'),
 ('b1','Front fly opening'),
 ('b1','Crotch gusset allows for maximum range of motion'),
 ('b1','Ergonomically shaped for an exceptional fit'),
 ('b1','Flat seam construction for comfort'),
 ('b1','Smart seam integration helps alleviate chafing'),
 ('b1','Non-FR garment'),
]+appr(CWG)+[
 ('b1','Sizes: XS-2XL in Regular and Long'),
 ('b1','Color: Tan 499 (MPNT00030T-TN499)'),
 ('b1',USA),('b1',CARE_PCU),
 ('h3','[H2] Applications'),
 ('p',f'Wear the PCU Level 2 Pant over a next-to-skin base layer when that layer is not warm enough, and under shell pants in cold weather. It pairs with the PCU Level 2 Pullover and is approved by AFSFC Cold Weather Gear. It is not flame resistant, so choose an FR layer such as the Massif Flamestretch Pant when your job requires flame resistance. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT
PP_D=dict(PP,tab='MPNT00030 - PCU Level 2 Pant',tabh1='MPNT00030: Massif PCU Level 2 Pant, Non-FR (Partial Rewrite)',version='Partial rewrite',
 vnote=PQ_D['vnote'],
 var_intro=['No change in the text: 12 variants (XS to 2XL in Regular and Long, Tan 499), M304735-01 to -12, $90.50 / compare-at $98.37. See note 1 about the Length option.'],
 variants=['Tan 499, Regular: XS to 2XL (M304735-01 to -06)','Tan 499, Long: XS to 2XL (M304735-07 to -12)'],
 notes=[
 'Variants: the Length option does not match the size on 6 of the 12 variants: S Regular, L Regular, and 2XL Regular say \u201cLong\u201d, and XS Long, M Long, and XL Long say \u201cRegular\u201d. The size names already include Regular or Long, so the Length option is not needed. Can you fix it in your import (set Length to match, or remove the option)? I did not change it.',
 'Fabric: Massif\u2019s pant page says Polartec Power Dry, but the PCU Level 2 tech sheet (pullover and pant) says Polartec Power Grid. I used the tech sheet. OK?',
 PCU_60,
 'Approval: AFSFC Cold Weather Gear matches Massif\u2019s page and its approvals page (\u201cLevel 2 Pullover and Pant\u201d).',
 'Name: our title says \u201cMPNT00030T\u201d (T = Tan). The H1 uses the base part number MPNT00030, like the other pages. URL unchanged.',
 'Weights: the variants are 5.12 lb (XL and 2XL Long 6.12 lb), which looks high. I did not change them.',
 md_note(PP),
 'Photos: 1 current photo (front, 1250\u00d71000). Massif has a back photo (1080\u00d71350). I suggest adding it with short alt text. OK?',
 ])

APPS_START=APPS_START+('The Flamestretch Beanie','Wear the Cool Knit Skull Cap','Wear the Flamestretch Sock','Wear the Breeze','Wear the PCU Level 2')
def live_fill4(d):
    j=json.load(open(os.path.join(HERE,'live4',d['handle']+'.json')))['product']
    h=open(os.path.join(HERE,'live4',d['handle']+'.html'),encoding='utf-8').read()
    import html as H
    assert j['title']==d['cur_h1'],(j['title'],d['cur_h1'])
    t=re.search(r'<title>(.*?)</title>',h,re.S).group(1).strip()
    sub=re.search(r'<p class="product-subtitle__new mpn">(.*?)</p>',h,re.S)
    md=re.search(r'<meta name="description" content="([^"]*)"',h)
    d['cur_mt']=H.unescape(re.sub(r'\s+',' ',t))
    d['cur_sub']=re.sub(r'\s+',' ',H.unescape(re.sub(r'<[^>]+>','',sub.group(1)))).strip() if sub else '(none)'
    assert H.unescape(md.group(1)).strip()==d['cur_md']
ALL4=[(BE_D,BE_BODY),(SK_D,SK_BODY),(SO_D,SO_BODY),(BB_D,BB_BODY),(PQ_D,PQ_BODY),(PP_D,PP_BODY)]
for d,_ in ALL4: live_fill4(d)
PAGES4=[(d,content(d,b)) for d,b in ALL4]

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        i=int(sys.argv[2]); tab=sys.argv[3]
        R,text=build_nested(tab,PAGES4[i][1])
        json.dump(R,open(os.path.join(HERE,f'req4_{i}.json'),'w'),ensure_ascii=True)
        print('requests',len(R),'chars',len(text))
    elif len(sys.argv)>1 and sys.argv[1]=='show':
        for k,t in PAGES4[int(sys.argv[2])][1]: print(k,'|',t)
    else:
        PAGES2=PAGES4; checks2()
