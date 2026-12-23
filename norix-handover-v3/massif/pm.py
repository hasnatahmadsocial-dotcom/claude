# Massif samples (Dec 23, 2026): approach tab + 2 products x (partial, full) rewrite.
# COPY doc 13YRu3vn4Y__qxT8uU2GYYAM_3sx3wMqTX9hR8uwD2Ns ("Copy of Massif PDP Optimization").
# Andrew's MAIN doc = 13tbGzFdHGklylGlVKi11PnqUq1pabgEycBn1QyWpZYY: never write there without Zeemal's OK.
# Sources: massif/site (massif.com product pages, FAQ, military approvals, our story), massif/spec (tech sheets),
# massif/pricelist (2027 dealer price list, "our SKU" + Andrew notes), massif/live (Anchortex JSON/pages, collections),
# massif/chat/conversation.txt (agreed approach + About Massif final text), massif/doc/massif_dec23.txt (Andrew's notes).
# Run: python3 -I pm.py               -> checks
#      python3 -I pm.py build <i> <tabId> -> req_m<i>.json  (0 approach, 1 pant partial, 2 pant full, 3 cool knit partial, 4 cool knit full)
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
A='https://www.anchortex.com/products/'
C='https://www.anchortex.com/collections/'
MAS=C+'massif'
BASE=C+'military-and-security-base-layer-undergarments'
SHP=C+'military-tactical-clothing-shirts-and-pants'
OUT=C+'military-outerwear'
GSA='https://www.anchortex.com/pages/gsa-contract'
M='https://www.massif.com/'

ABOUT=[('h3','[H2] About Massif'),
 ('p','Massif specializes in high-performance flame-resistant (FR) clothing designed for military personnel, aviation crews and professionals working in demanding environments. Made in the USA, Massif apparel combines advanced fabric technology with durability, comfort and freedom of movement.'),
 ('p',f'Anchortex supplies a wide selection of [Massif military clothing and flame-resistant apparel]({MAS}), including base layers, combat uniforms, flight suits, outerwear and accessories. Many of these products are available through our [GSA contract]({GSA}). Military and government buyers are encouraged to contact us for a GSA quote.')]
HDR=('p','Headings marked [H2] should be set as H2 on the page.')

# ---------------- approach / suggestions tab ----------------
APPROACH=[
 ('h1','Massif Sample Pages: Partial vs Full Rewrite'),
 ('p','You asked for a couple of samples of both partial and full rewrites, and for suggestions. I did 2 products, each written both ways, so you can compare them side by side:'),
 ('b1','MPNT00069O / M304760: 2-Piece Flight Suit Pant (V2), Military. This is the page you named, and your price list adds women\u2019s fit variants to it.'),
 ('b1','MSRT00009 / M304721: Cool Knit T-Shirt. A base layer, also getting women\u2019s fit variants from the price list.'),
 ('p','The H1, subtitle, meta title, and meta description are the same in both versions of a product. Only the description body is different.'),
 ('h2','What Each Version Does'),
 ('p','**Partial rewrite (selective optimization)**'),
 ('b1','New H1, subtitle, meta title, and meta description'),
 ('b1','New opening paragraph (our current one is Massif\u2019s text word for word)'),
 ('b1','Massif\u2019s feature bullets kept as plain bullets; only errors fixed, approvals on one line, and the fabric and flame-resistance spec added'),
 ('b1','Women\u2019s fit and the new colors from the price list added to the sizes and colors bullets'),
 ('b1','New Applications section and the standard About Massif section'),
 ('b1','HTML cleaned: no font code, no empty lines or extra line breaks'),
 ('p','**Full rewrite**'),
 ('b1','Everything in the partial rewrite'),
 ('b1','Opening rewritten as 2 short paragraphs that describe the men\u2019s and women\u2019s fit as one product'),
 ('b1','Bullets rewritten in plain language and grouped under short H2s: Features, Fabric and Approvals, Sizes, Colors, and Care'),
 ('b1','Care instructions and the Berry Amendment line from Massif\u2019s tech sheet added'),
 ('b1','A short FAQ (2 or 3 questions)'),
 ('h2','My Recommendation'),
 ('p','I would use the partial rewrite on most Massif pages. Massif\u2019s feature bullets are accurate and match its tech sheets, so rewriting them adds work and the risk of changing a technical detail, without much SEO gain. The new opening, H1, metas, and Applications section are where the page gains the most.'),
 ('p','Merging men\u2019s and women\u2019s fit does not need a full rewrite. As the partial samples show, it only changes the opening sentence and the sizes and colors bullets.'),
 ('p','I would do a full rewrite only where the current page is thin or has wrong information, or where a page combines several products and Massif\u2019s bullets no longer fit.'),
 ('h2','Collections'),
 ('p','Yes, I think the group makes sense: one brand page (Massif) plus 3 type pages (Military Base Layer, Military Shirts and Pants, Military Outerwear). That matches how buyers shop: by brand, or by the layer they need. The 3 type pages also hold Drifire, UJF, Propper, and Tru-Spec products, so their copy should stay brand-neutral.'),
 ('p','The collections exist today ([Massif]('+MAS+') 34 products, [Military & Security - Base Layer Undergarments]('+BASE+') 82, [Military Tactical Clothing - Shirts and Pants]('+SHP+') 52, [Military Clothing - Outerwear]('+OUT+') 36). Some Massif products sit in a collection that does not fit them. My suggestions:'),
 ('b1','2-Piece Flight Suit Pant V2 and V3: only in Outerwear. Move them to Shirts and Pants (the matching flight suit jackets are already there).'),
 ('b1','Non-FR Quarter Zip Combat Shirt: in Outerwear and Shirts and Pants. Shirts and Pants only.'),
 ('b1','Flamestretch Union Suit: in Base Layer and Shirts and Pants. Base Layer only.'),
 ('b1','Elements jackets (Tactical, NAVAIR, CWAS, First Responder) and the 2 flight suit jackets: in Outerwear and Shirts and Pants. The Elements jackets are outer jackets, so Outerwear only. The flight suit jackets can stay in both.'),
 ('b1','Cold Weather Flight Gloves: in none of the 3 type collections. Add to Outerwear, with the beanie and skull cap that are already there.'),
 ('p','These are collection settings only. They do not change any product page.'),
 ('h2','Notes and Questions'),
 ('n1','Prices: Massif\u2019s website still shows $422.54 for the flight pant and $95.83 for the Cool Knit T-Shirt, the same as our compare-at prices. The 2027 price list has higher MSRPs ($443.67 and $98.70), so I think it takes effect in 2027. 25 of our 34 Massif pages have a compare-at below the 2027 MSRP. I did not change any prices. Should we update compare-at prices when the 2027 list starts?'),
 ('n1','Variants: I followed your note: base SKU without -01 (M304760, M304721) on the new women\u2019s variants, same price for all sizes. The existing Cool Knit variants already have M304721-01 to -14; I left those as they are.'),
 ('n1','Keywords: there is no keyword research from Ricky for Massif yet. ChatGPT\u2019s keyword list has no search volumes, so I used Massif\u2019s product names and plain search terms (flight suit pant, FR flight pants, FR base layer, FR t-shirt). Will Ricky send keywords for Massif?'),
 ('n1','About Massif: I used the final text you agreed with ChatGPT, with links to the Massif collection and our GSA contract page (/pages/gsa-contract). The GSA link is not a collection link; I think it is fine here because you asked for it.'),
 ('n1','Made in the USA: confirmed on Massif\u2019s FAQ ("Every fabric and garment are designed, prototyped, and manufactured in the United States") and on its tech sheets ("100% Made in the USA", "Berry Amendment Compliant").'),
 ('n1','HTML errors found on the 2 sample pages (fixed in both versions): flight pant = empty paragraph after the opening, font-size span on "Approvals:", extra <br> line breaks; Cool Knit = empty paragraph, the About Massif text wrapped in leftover <div> code from another site, and an approval line with repeated text.'),
]

# ---------------- product helpers ----------------
def head(d):
    it=[('h1',d['tabh1']),
        ('p',f"Product URL: [{A}{d['handle']}]({A}{d['handle']})"),
        ('p',f"Manufacturer pages: "+', '.join(f'[{t}]({u})' for t,u in d['mfr'])),
        ('p',f"Tech sheet: [{d['sheet'][0]}]({d['sheet'][1]})"),
        ('p',f"Version: **{d['version']}**. {d['vnote']}"),
        ('h2','Recommended H1 and Subtitle'),
        ('p','**H1:** '+d['h1']),
        ('p','**Subtitle:** '+d['sub']),
        ('p','Current H1: '+d['cur_h1']),
        ('p','Current subtitle: '+d['cur_sub']),
        ('h2','Revised Product Description'),HDR]
    return it
def tail(d):
    it=[('h2','Meta Title and Description'),
        ('p','**Meta title:** '+d['mt']),
        ('p','**Meta description:** '+d['md']),
        ('p','Current meta title: '+d['cur_mt']),
        ('p','Current meta description: '+d['cur_md']),
        ('h2','Variants')]
    it+=[('p',x) for x in d['var_intro']]
    it+=[('b1',x) for x in d['variants']]
    it+=[('h2','Notes and Questions')]+[('n1',x) for x in d['notes']]
    return it
def content(d,body): return head(d)+body+tail(d)

# ---------------- flight suit pant ----------------
PANT=dict(handle='massif-mpnt00069o-2-piece-flight-suit-pant-v2-military-fr',
 mfr=[('Men\u2019s fit (V2, OCP)',M+'product/2-piece-flight-suit-pant-v2-military-fr/'),('Women\u2019s fit',M+'product/2-piece-flight-suit-pant-v2-military-womens-fit-fr/'),('Military approvals',M+'military-approvals/')],
 sheet=('Massif 2-Piece Flight Suit, Military (men\u2019s fit)',M+'wp-content/uploads/2025/03/Massif-2-Piece-Flight-Suit-%E2%80%94-Military-Tech-Sheet.pdf'),
 h1='Massif Military FR Flight Suit Pant V2, Men\u2019s and Women\u2019s Fit \u2013 MPNT00069O / MPNT00084',
 sub='Flame-Resistant Sigma 4 Star\u2122 Ripstop Flight Pant for Military Aircrew, Made in the USA',
 cur_h1='Massif MPNT00069O 2-Piece Flight Suit Pant (V2) - Military (FR)',
 cur_sub='Massif MPNT00069O-OCPV2 2-Piece Flight Suit Pant (V2) - Military (FR)',
 mt='Massif FR Flight Suit Pant V2, Military - Anchortex',
 md='Massif 2-Piece Flight Suit Pant V2: flame-resistant Sigma 4 Star ripstop with Kevlar and Nomex, in men\u2019s and women\u2019s fit. Shop it at Anchortex, with GSA pricing for buyers.',
 cur_mt='Massif MPNT00069O-OCPV2 2-Piece Flight Suit Pant (V2) - Military (FR) | Anchortex',
 cur_md='Government and GSA pricing on Massif high performace tactical uniforms and apparel for U.S. military and tactical operators.',
 primary=['flight suit pant','fr'],
)
PANT_INTRO_P=('p','The **Massif 2-Piece Flight Suit Pant (V2), Military** is a flame-resistant (FR) flight pant made in the USA from Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. Its patented 3-point attachment system connects it to the matching Massif 2-Piece Flight Suit Jacket, for flexibility while keeping coverage during flash fire events. Mesh-lined pockets help reduce heat stress and dry quickly. It is available in men\u2019s and women\u2019s fit.')
PANT_APPS=[('h3','[H2] Applications'),
 ('p',f'The flight suit pant is approved for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers under NAVAIR, and it is approved by AFSOC, the U.S. Coast Guard, and CBP Air and Marine Operations. Wear it with the matching Massif 2-Piece Flight Suit Jacket to keep coverage during flash fire events. Explore more [Military Tactical Clothing: Shirts and Pants]({SHP}) at Anchortex.')]
PANT_PARTIAL=[PANT_INTRO_P,
 ('b1','Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1','All fabrics pass the ASTM D6413/F2302 performance specification for flame resistance'),
 ('b1','Flight Suit Pants with patented 3-point attachment system integrates with corresponding Massif\u00ae Flight Suit Jacket'),
 ('b1','Contoured waistband with integrated elastic for adaptive fit'),
 ('b1','Reinforced secure belt loops for superior durability'),
 ('b1','Extended fly zipper for bladder relief in flight'),
 ('b1','Slot-button waistband closure for enhanced durability'),
 ('b1','Bias-cut gusset for maximum range of motion'),
 ('b1','Articulated knees'),
 ('b1','Snap closure Knife Pocket with webbing reinforced liner'),
 ('b1','Zipper closure Dual Entry\u2122 Cargo Pockets with bellows'),
 ('b1','Mesh hand and cargo pocket bags for ventilation and drainage'),
 ('b1','Zipper closure calf pockets with bellows'),
 ('b1','Zippered leg gussets for donning and doffing over boots'),
 ('b1','Approvals: AFSOC approved; approved by NAVAIR State of the Art Survival Items (SOASI) for helicopter, fixed-wing (non-ejection seat) aircrew as well as flight deck personnel/maintainers; U.S. Coast Guard approved; approved for CBP Air and Marine Operations (AMO)'),
 ('b1','Sizes: XS-3XL in Short (30\u201d inseam), Regular (32\u201d), and Long (34\u201d), men\u2019s and women\u2019s fit'),
 ('b1','Colors: men\u2019s fit OCP (MPNT00069O); women\u2019s fit OCP, Sage Green, and NAVAIR Tan (MPNT00084)'),
 ('b1','OCP is restricted to U.S. military customers'),
]+PANT_APPS+ABOUT
PANT_FULL=[
 ('p','The **Massif 2-Piece Flight Suit Pant (V2), Military** is a flame-resistant (FR) flight pant for military pilots and aircrew. It is made in the USA from Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber, and Massif developed it with feedback from users across several service branches and aircraft platforms.'),
 ('p','A patented 3-point attachment system connects the pant to the matching Massif 2-Piece Flight Suit Jacket, so you can move freely while staying covered during a flash fire. Mesh-lined pockets help reduce heat stress and dry quickly. The pant comes in a men\u2019s fit (OCP) and a women\u2019s fit (OCP, Sage Green, and NAVAIR Tan).'),
 ('h3','[H2] Features'),
 ('b1','Patented 3-point attachment system that connects to the matching Massif Flight Suit Jacket'),
 ('b1','Contoured waistband with built-in elastic and a slot-button closure'),
 ('b1','Reinforced belt loops'),
 ('b1','Extended fly zipper for bladder relief in flight'),
 ('b1','Bias-cut gusset and articulated knees for range of motion'),
 ('b1','Zippered Dual Entry\u2122 cargo pockets with bellows'),
 ('b1','Zippered calf pockets with bellows'),
 ('b1','Snap-closure knife pocket with a webbing-reinforced liner'),
 ('b1','Mesh hand and cargo pocket bags for ventilation and drainage'),
 ('b1','Zippered leg gussets for putting the pant on and taking it off over boots'),
 ('h3','[H2] Fabric and Approvals'),
 ('b1','Sigma 4 Star\u2122 ripstop fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber'),
 ('b1','All fabrics pass the ASTM D6413/F2302 performance specification for flame resistance'),
 ('b1','USAF authorized Safe-to-Fly (StF); the women\u2019s fit has interim Safe-to-Fly approval'),
 ('b1','AFSOC approved'),
 ('b1','Approved by NAVAIR State of the Art Survival Items (SOASI) for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers'),
 ('b1','U.S. Coast Guard approved'),
 ('b1','Approved for CBP Air and Marine Operations (AMO)'),
 ('b1','Made in the USA and Berry Amendment compliant'),
 ('h3','[H2] Sizes, Colors, and Care'),
 ('b1','Men\u2019s fit: OCP (MPNT00069O)'),
 ('b1','Women\u2019s fit: OCP, Sage Green, and NAVAIR Tan (MPNT00084)'),
 ('b1','Sizes XS-3XL, each in Short (30\u201d inseam), Regular (32\u201d), and Long (34\u201d)'),
 ('b1','Men\u2019s and women\u2019s fit use separate Massif size charts. Size up if you are between measurements.'),
 ('b1','OCP is restricted to U.S. military customers'),
 ('b1','Care: turn inside out, machine wash cold, tumble dry low; no chlorine bleach, fabric softener, or starch; do not dry clean'),
]+PANT_APPS+[
 ('h3','[H2] Frequently Asked Questions'),
 ('p','**Who can buy the OCP color?**'),
 ('p','Massif restricts the OCP pattern to U.S. military customers.'),
 ('p','**Is the jacket included?**'),
 ('p','No. The pant is sold on its own. It connects to the matching Massif 2-Piece Flight Suit Jacket, which is sold separately.'),
 ('p','**What is the difference between the men\u2019s and women\u2019s fit?**'),
 ('p','Both use the same fabric and features. The women\u2019s fit is cut to Massif\u2019s women\u2019s size chart.'),
]+ABOUT
PANT_VAR=dict(
 var_intro=['From your price list note "add variants for M304760". Options: Fit, Color, Size. 84 variants in total, all SKU M304760 (base SKU, as you said), all $388.70 / compare-at $422.54, 2 lb (as now).'],
 variants=['Men\u2019s, OCP: 21 sizes (XS-3XL in Short, Regular, Long), as now (MPNT00069O-OCPV2)',
  'Women\u2019s, OCP: 21 sizes (MPNT00084O-OCPV2)',
  'Women\u2019s, Sage Green: 21 sizes (MPNT00084S-SAGRNV2)',
  'Women\u2019s, NAVAIR Tan: 21 sizes (MPNT00084N-NVTANV2)'])
PANT_NOTES_COMMON=[
 'Colors: the men\u2019s Sage Green and NAVAIR Tan pants are on our V3 page (M304759, MPNT00069 V3). Your price list puts the women\u2019s Sage Green and NAVAIR Tan on this V2 page (M304760). I followed the price list. Another option: put the women\u2019s Sage Green and NAVAIR Tan on the V3 page, so each page has the same colors for men and women. Which do you prefer?',
 'Approvals: Massif\u2019s V2 product page lists AFSOC, NAVAIR SOASI, U.S. Coast Guard, and CBP AMO (the same as our page, so they are verified). Massif\u2019s women\u2019s fit page lists no approvals; its approvals page gives the women\u2019s 2-piece flight suit interim Safe-to-Fly. I wrote the approvals for the product as a whole. Is that OK, or should I say which fit each approval covers?',
 'First bullet fixed: our page says "Constructed with Dupont Kevlar and Nomex brand fiber \u2013 the first flame-resistant fiber selected for use in military uniforms". That sentence is from Massif\u2019s Cool Knit page, not the flight pant. Massif names the pant fabric Sigma 4 Star ripstop, so I used that.',
 'Variant names: the current color value is "OCP (MPNT00069O-OCPV2)". I suggest plain color names (OCP, Sage Green, NAVAIR Tan) with the part numbers in the description. OK?',
 'Collections: this page is only in Military Clothing - Outerwear. I linked Military Tactical Clothing - Shirts and Pants in Applications and suggest moving it there (see the Approach tab).',
 f'Meta description is {len(PANT["md"])} characters with the Anchortex sentence (the brand + product first rule we use now). The current one is a general Massif text with a typo ("performace").',
 'Photos: the 3 current photos are 351\u00d7750 and 600\u00d7750 (below the 500\u00d7500 minimum in one direction for the first 2). Massif\u2019s women\u2019s fit page has photos; I can add them (500\u00d7500 or larger, short alt text) once you approve the variants.',
]

# ---------------- cool knit t-shirt ----------------
CK=dict(handle='massif-msrt00009-flame-resistant-cool-knit-short-sleeve-t-shirt',
 mfr=[('Men\u2019s fit',M+'product/cool-knit-t-shirt/'),('Women\u2019s fit',M+'product/cool-knit-t-womens-fit/'),('Military approvals',M+'military-approvals/')],
 sheet=('Cool Knit Lightweight Base Layers',M+'wp-content/uploads/2025/02/Cool-Knit-Lightweight-Base-Layer-Tech-Sheet.pdf'),
 h1='Massif Cool Knit FR T-Shirt, Men\u2019s and Women\u2019s Fit \u2013 MSRT00009 / MSRT00055',
 sub='Lightweight Flame-Resistant Base Layer T-Shirt with Kevlar\u00ae and Nomex\u00ae, Made in the USA',
 cur_h1='Massif MSRT00009 Cool Knit T-Shirt (FR)',
 cur_sub='Massif MSRT00009B-BLACK-REG, MSRT00009T-TN499-REG Massif Cool Knit Flame Resistant Short Sleeve T-Shirt - Lightweight Baselayer Shirt',
 mt='Massif Cool Knit FR T-Shirt Base Layer - Anchortex',
 md='Massif Cool Knit FR T-Shirt: a lightweight flame-resistant base layer with Kevlar and Nomex, in men\u2019s and women\u2019s fit. Shop it at Anchortex, with GSA pricing for buyers.',
 cur_mt='Massif MSRT00009 Flame Resistant Cool Knit Short Sleeve T-Shirt | Anchortex',
 cur_md='Government and GSA pricing on Massif high performace tactical uniforms and apparel for U.S. military and tactical operators.',
 primary=['fr t-shirt','base layer'],
)
CK_APPS=[('h3','[H2] Applications'),
 ('p',f'The Cool Knit T-Shirt is worn as the first layer under a flight suit or uniform, in warm environments and during strenuous activity. It is approved for helicopter and fixed-wing (non-ejection seat) aircrew and flight deck personnel under NAVAIR, and by the U.S. Army, U.S. Air Force, U.S. Coast Guard, CBP Air and Marine Operations, the DEA, and the Aviation Management Directorate. Explore more [Military and Security Base Layers]({BASE}) at Anchortex.')]
CK_PARTIAL=[
 ('p','The **Massif Cool Knit T-Shirt** is a lightweight flame-resistant (FR) base layer made in the USA from Massif\u2019s Cool Knit\u00ae fabric with DuPont\u2122 Kevlar\u00ae and Nomex\u00ae brand fiber. It wicks sweat away from your skin to keep you cool and prevent saturation, has four-way stretch for a trim fit that keeps its shape, and packs down small. It is available in men\u2019s and women\u2019s fit.'),
 ('b1','Short-sleeved Baselayer with a high neckline for protection'),
 ('b1','Flat seam construction with narrow collar for comfort'),
 ('b1','Underarm gussets for maximum range of motion'),
 ('b1','Highly compressible for easy stowage'),
 ('b1','Exceptional wicking for warm environments and strenuous activity'),
 ('b1','Rolled forward shoulder seams to alleviate chafing'),
 ('b1','All fabrics pass the ASTM D6413/F2302 performance specification for flame resistance'),
 ('b1','Approvals: approved by U.S. Army, Army National Guard; Safe-to-Fly (StF) approved by U.S. Air Force, Air National Guard; USAF Letter of Approval Flame-Resistant Certification; approved by NAVAIR State of the Art Survival Items (SOASI) for helicopter, fixed-wing (non-ejection seat) aircrew as well as flight deck personnel/maintainers; U.S. Coast Guard approved; National Business Center, Aviation Management Directorate (AMD) approved for wear under a flight suit or under the yellow shirt and green pants; approved for CBP Air and Marine Operations (AMO); DEA approved'),
 ('b1','Sizes: XS-3XL, men\u2019s and women\u2019s fit'),
 ('b1','Colors: men\u2019s fit Black and Tan 499 (MSRT00009); women\u2019s fit Black (MSRT00055)'),
]+CK_APPS+ABOUT
CK_FULL=[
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
 ('b1','All fabrics pass the ASTM D6413/F2302 performance specification for flame resistance'),
 ('b1','Approved by the U.S. Army and Army National Guard'),
 ('b1','Safe-to-Fly (StF) approved by the U.S. Air Force and Air National Guard, with a USAF Letter of Approval for flame-resistant certification'),
 ('b1','Approved by NAVAIR State of the Art Survival Items (SOASI) for helicopter and fixed-wing (non-ejection seat) aircrew and for flight deck personnel and maintainers'),
 ('b1','U.S. Coast Guard approved'),
 ('b1','Approved by the Aviation Management Directorate (AMD) for wear under a flight suit or under the yellow shirt and green pants'),
 ('b1','Approved for CBP Air and Marine Operations (AMO) and by the DEA'),
 ('b1','Made in the USA and Berry Amendment compliant'),
 ('h3','[H2] Sizes, Colors, and Care'),
 ('b1','Men\u2019s fit: Black and Tan 499 (MSRT00009)'),
 ('b1','Women\u2019s fit: Black (MSRT00055)'),
 ('b1','Sizes XS-3XL. Men\u2019s and women\u2019s fit use separate Massif size charts. Size up if you are between measurements.'),
 ('b1','Care: machine wash cold, tumble dry low; no bleach or liquid softener; do not dry clean'),
]+CK_APPS+[
 ('h3','[H2] Frequently Asked Questions'),
 ('p','**What is the difference between the Cool Knit T-Shirt and the Cool Knit Crew?**'),
 ('p','The T-Shirt has short sleeves and shoulder seams rolled forward. The Crew has long sleeves and shoulder seams rolled backward. Both are made from the same Cool Knit fabric.'),
 ('p','**Is there a women\u2019s version?**'),
 ('p','Yes. The women\u2019s fit has the same fabric and features and is cut to Massif\u2019s women\u2019s size chart. It comes in Black.'),
]+ABOUT
CK_VAR=dict(
 var_intro=['From your price list note "add variants" (MSRT00055B-BLACK). Options: Fit, Color, Size. 21 variants in total, all $88.20 / compare-at $95.83, 2 lb (as now).'],
 variants=['Men\u2019s, Black: 7 sizes XS-3XL, as now (M304721-01 to -07)',
  'Men\u2019s, Tan 499: 7 sizes XS-3XL, as now (M304721-08 to -14)',
  'Women\u2019s, Black: 7 sizes XS-3XL, new, SKU M304721 (base SKU, as you said)'])
CK_NOTES_COMMON=[
 'Approvals: all 8 approvals on our page are on Massif\u2019s Cool Knit page and its approvals page, so they are verified. Massif\u2019s women\u2019s fit page shows only Safe-to-Fly; its approvals page names men\u2019s and women\u2019s Cool Knit only for the DEA. I wrote the approvals for the product as a whole. Is that OK?',
 'Fixed: the AMD approval line repeats "for wear under a flight suit or under the yellow shirt and green pants" twice on our page. Also removed the en dashes in "U.S. Army \u2013 Army National Guard" (our no-dash rule).',
 'Women\u2019s colors: the price list has the women\u2019s T-Shirt in Black only (MSRT00055B). Massif\u2019s website also shows Black only. Tan 499 is men\u2019s only.',
 'Size option: the current size values say "XS Regular" etc. Cool Knit has only one length, so I suggest XS, S, M... without "Regular". OK?',
 f'Meta description is {len(CK["md"])} characters with the Anchortex sentence. The current one is the general Massif text with a typo ("performace").',
 'Photos: 2 current photos (Tan 499, Black, 1250\u00d71000). Massif\u2019s women\u2019s fit page has photos; I can add them (500\u00d7500 or larger, short alt text) once you approve the variants.',
]

PANT_P=dict(PANT,tab='MPNT00069O - Flight Pant V2 (Partial)',tabh1='MPNT00069O: Massif 2-Piece Flight Suit Pant V2, Military (Partial Rewrite)',version='Partial rewrite',vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept with errors fixed; women\u2019s fit added.',**PANT_VAR,notes=PANT_NOTES_COMMON)
PANT_F=dict(PANT,tab='MPNT00069O - Flight Pant V2 (Full)',tabh1='MPNT00069O: Massif 2-Piece Flight Suit Pant V2, Military (Full Rewrite)',version='Full rewrite',vnote='Everything rewritten in plain language, grouped under short H2s, with care, Berry Amendment, and a short FAQ. H1, subtitle, and metas are the same as the partial version.',**PANT_VAR,notes=PANT_NOTES_COMMON)
CK_P=dict(CK,tab='MSRT00009 - Cool Knit T-Shirt (Partial)',tabh1='MSRT00009: Massif Cool Knit T-Shirt (Partial Rewrite)',version='Partial rewrite',vnote='New opening, H1, subtitle, metas, Applications and About Massif; Massif\u2019s bullets kept with errors fixed; women\u2019s fit added.',**CK_VAR,notes=CK_NOTES_COMMON)
CK_F=dict(CK,tab='MSRT00009 - Cool Knit T-Shirt (Full)',tabh1='MSRT00009: Massif Cool Knit T-Shirt (Full Rewrite)',version='Full rewrite',vnote='Everything rewritten in plain language, grouped under short H2s, with care, Berry Amendment, and a short FAQ. H1, subtitle, and metas are the same as the partial version.',**CK_VAR,notes=CK_NOTES_COMMON)

PAGES=[(dict(tab='Approach and Suggestions'),APPROACH),
 (PANT_P,content(PANT_P,PANT_PARTIAL)),(PANT_F,content(PANT_F,PANT_FULL)),
 (CK_P,content(CK_P,CK_PARTIAL)),(CK_F,content(CK_F,CK_FULL))]

def plain(s): return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('**','')
def checks():
    bad=0
    for d,items in PAGES:
        t=d['tab'];assert len(t)<=50,(t,len(t))
        txt=[plain(m) for k,m in items]
        for k,m in items:
            p=plain(m)
            if '\u2014' in p: print('EM DASH',t,p[:60]);bad+=1
            if '  ' in p or p!=p.strip(): print('SPACES',t,p[:60]);bad+=1
            if k=='h3' and p.startswith('[H2]') and p not in ('[H2] Applications','[H2] About Massif','[H2] Features','[H2] Fabric and Approvals','[H2] Sizes, Colors, and Care','[H2] Frequently Asked Questions'): print('H2?',t,p);bad+=1
            for u in re.findall(r'\]\(([^)]+)\)',m):
                if u.startswith('https://www.anchortex.com/') and not (u.startswith(C) or u.startswith(A) or u==GSA): print('LINK',t,u);bad+=1
            if "'" in p: print('STRAIGHT APOS',t,p[:60]);bad+=1
        if 'h1' in d:
            # en dash only in H1 before models; nowhere in body
            body=[plain(m) for k,m in items]
            start=next(i for i,(k,m) in enumerate(items) if m.startswith('Headings marked'))
            end=next(i for i,(k,m) in enumerate(items) if m=='Meta Title and Description')
            for k,m in items[start:end]:
                if '\u2013' in plain(m): print('EN DASH in body',t,plain(m)[:60]);bad+=1
            assert d['h1'].count('\u2013')==1
            print(f"{t}: H1 {len(d['h1'])} | sub {len(d['sub'])} | MT {len(d['mt'])} | MD {len(d['md'])}")
            if not 50<=len(d['mt'])<=65: print('  MT length!');bad+=1
            if not 140<=len(d['md'])<=195: print('  MD length!');bad+=1
            words=sum(len(plain(m).split()) for k,m in items[start+1:end] if k!='h3')
            apps=[plain(m) for k,m in items if k=='p' and m.startswith(('The flight suit pant is approved','The Cool Knit T-Shirt is worn'))]
            print(f'  body words {words} | Applications words {len(apps[0].split())}')
            if not 50<=len(apps[0].split())<=90: print('  APPS length!');bad+=1
    print('ISSUES',bad)
    return bad

if __name__=='__main__':
    sys.path.insert(0,os.path.join(HERE,'..','scripts','doc-builder'))
    if len(sys.argv)>1 and sys.argv[1]=='build':
        from build3 import build
        i=int(sys.argv[2]);tab=sys.argv[3]
        R,text=build(tab,PAGES[i][1])
        json.dump(R,open(os.path.join(HERE,f'req_m{i}.json'),'w'),ensure_ascii=True)
        print('requests',len(R),'chars',len(text))
    else:
        checks()
