# Drifire Defense (Dec 29, 2026): Approach, Color Check, Competitor Research, Questions + 2 sample pages.
# COPY doc 1ElP6WnzrpOyBxIwfPLqJs4LtU9kBhGK5dJQW8F_M8Ik ("Copy Drifire PDP Optimization"); Andrew's MAIN doc
# 1UoRt8wDKaGQYOLpBddy8SnsQb8u_l2sZPpLqpGdX9Sw is never written without Zeemal's OK.
# Sources: drifire/site/pages (thinknsa.com Drifire Defense product pages), drifire/spec (spec sheets),
# drifire/live (Anchortex JSON/pages), drifire/comp (OpticsPlanet, CampSaver, Mil-Bar),
# worksheet Drifire_Worksheet + DRIFIRE 2027 price list PDF (both LOCAL ONLY, not in git: prices).
# Run: python3 -I pd.py                 -> checks
#      python3 -I pd.py build <i> <tabId> -> req_d<i>.json
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
A='https://www.anchortex.com/products/'
C='https://www.anchortex.com/collections/'
DRI=C+'drifire-performance'
BASE=C+'military-and-security-base-layer-undergarments'
SHP=C+'military-tactical-clothing-shirts-and-pants'
OUT=C+'military-outerwear'
N='https://www.thinknsa.com/drifire-defense/'
HDR=('p','Headings marked [H2] should be set as H2 on the page.')
MTO_TERMS='MTO items are non-cancellable and non-returnable. Estimated lead time is given at the time of order (usually 4-8 weeks)'

ABOUT=[('h3','[H2] About Drifire Defense'),
 ('p','Drifire Defense makes flame-resistant (FR) clothing for the U.S. military, from base layers and fleece to combat uniforms and flight suits. Its garments are made in the USA with Berry-compliant materials and combine permanent flame resistance with moisture management and odor control. Drifire is part of the National Safety Apparel (NSA) family of personal protective equipment (PPE) brands.'),
 ('p',f'Anchortex carries a wide selection of [Drifire Defense military apparel]({DRI}), including base layers, combat shirts and pants, flight suits, and outerwear.')]

# ---------------- 0. approach ----------------
APPROACH=[
 ('h1','Drifire Defense: Approach and Suggestions'),
 ('p','In Tab 1 you asked for 3 things: a color and part number check against the 2027 price list, competitor research, and a suggested approach for Stock/MTO variants. The first 2 have their own tabs. This tab has my Stock/MTO suggestion and how I would do the pages. I also made 2 sample pages:'),
 ('b1','DF4-505TS Ultra-Light Short Sleeve Tee: a base layer where every variant is made to order (your Stock? column), and the 2027 price list adds Black.'),
 ('b1','PHX1-7129-450 1-Piece Flight Suit (NAVAIR): 3 options (color, size, length) with a mix of stock and MTO sizes.'),
 ('p','Both samples are partial rewrites, the way you chose for Massif: new H1, subtitle, metas, opening, Applications, and About section, with Drifire\u2019s feature bullets kept and corrected where they are wrong or out of date.'),
 ('h2','Stock and Made to Order (MTO): My Suggestion'),
 ('p','Today our Drifire pages show MTO in 3 different ways:'),
 ('b1','In the color name, for example \u201cTan 499 (MTO)\u201d or \u201cOCP (MTO)\u201d (20 of our 42 Drifire pages).'),
 ('b1','In the size name: \u201c2XL (MTO)\u201d on the DF2-762-SB sports bra and \u201c2XL - MTO\u201d on the DF4-505LP long johns.'),
 ('b1','Only in the description, for example \u201cStock: Coyote Brown, Tan 499, Navy Blue, Marine Olive / MTO: Black\u201d (DF4-505TS) or \u201cSome sizes are MTO\u201d (PHX1-7129-450).'),
 ('p','A label on the color does not work when only some sizes are MTO. On the 1-piece flight suit, for example, Sage 40 Regular is in stock, Sage 48 Regular is MTO, and every Tan size is MTO.'),
 ('p','**My suggestion: Color / Size / Availability**'),
 ('b1','Option 1, Color: plain color names, with no (MTO).'),
 ('b1','Option 2, Size: size and length together, written out: \u201cMedium Regular\u201d, \u201cMedium Tall\u201d, \u201c40 Regular\u201d, \u201c40 Long\u201d. This frees the third dropdown, as you suggested.'),
 ('b1','Option 3, Availability: \u201cIn Stock\u201d or \u201cMade to Order (4-8 weeks)\u201d. Each color and size has only one of the two, so once the buyer picks a color and size, the one that exists is selected.'),
 ('b1','The Availability value appears in the cart, on the order, and on the invoice (like the OCP reminder on Massif orders), so the buyer and customer service can see that the item is made to order and cannot be cancelled or returned.'),
 ('b1','When Drifire moves a size between stock and MTO, only that variant\u2019s Availability value changes in your import. SKUs, prices, and URLs stay the same.'),
 ('p','I would use it on every Drifire page, also where everything is MTO (like the DF4-505TS) or everything is in stock (like the DF2-246FDS flight deck jersey), so all Drifire pages work the same way. One thing to test first: some themes show color and size combinations that do not exist as \u201cUnavailable\u201d in the dropdown. I suggest trying it on one product before the full import.'),
 ('p','**Your two size ideas**'),
 ('b1','\u201cSM Reg\u201d / \u201cSM Tall\u201d: yes, I think buyers understand size and length together. I would write it out (\u201cSmall Regular\u201d, \u201cSmall Tall\u201d), as our DF2-802SJ and DF2-802SP Soft Shell pages already do. \u201cSM\u201d, \u201cMD\u201d, and \u201cLG\u201d are Drifire\u2019s part number codes, and some buyers may not read them as sizes.'),
 ('b1','Part number as the size (\u201cDF2-246FDS-DB-SMT\u201d): I don\u2019t think buyers would understand it. It packs color, size, and length into one code, and the color is already chosen in the first dropdown. I would keep the part number pattern in the description instead, as Drifire does (for example \u201cCoyote Brown (DF4-505TS-CB)\u201d), and in your MPN column for the import.'),
 ('h2','Other Variant Clean-Up I Found'),
 ('b1','2 pages list the same sizes twice: \u201cSmall, Medium, Large\u201d and \u201cS, M, L\u201d (DF4-550VCP V2 Combat Pants and DF2-CR-550CS Crye Combat Shirt).'),
 ('b1','Size names are mixed across the brand: 13 pages use \u201cS, M, L\u201d and 19 use \u201cSmall, Medium, Large\u201d (2 pages have both). With the Size option above they would all match.'),
 ('b1','DF2-CR-550CP Crye Combat Pants: waist \u201c44 (fits 43-35)\u201d should be \u201c44 (fits 43-45)\u201d, and the inseam values are written 3 different ways.'),
 ('b1','Color typos: \u201cNWUII\u201d (DF2-CR-550CS) and \u201cMWUIII\u201d (DF2-CR-550FS) should be \u201cNWUIII\u201d.'),
 ('h2','Partial or Full Rewrite'),
 ('p','I would use the partial rewrite, as on Massif. Most of our Drifire bullets match Drifire\u2019s current pages. The problems are specific and can be fixed one by one: old stock and color lists in the bullets, \u201cdries four times faster than cotton\u201d on 13 pages where Drifire says three times, wrong part numbers on the V2 Combat Pants (see Color and Part Number Check), and the same meta description on 41 of 42 pages (\u201cLow prices and fast shipping on Drifire Defense flame resistant for military professionals.\u201d).'),
 ('h2','Collections'),
 ('p',f'Our Drifire pages are in the brand collection [DriFire Defense Military Apparel]({DRI}) (42 products) and in the same 3 type collections as Massif ([Military & Security - Base Layer Undergarments]({BASE}), [Military Tactical Clothing - Shirts and Pants]({SHP}), [Military Clothing - Outerwear]({OUT})). That group works for Drifire too. Two small things on the brand collection: its title spells \u201cDriFire\u201d (Drifire writes DRIFIRE or Drifire), and its description is about Drifire workwear, which is the separate Drifire Industrial line. I can rewrite it if you want.'),
 ('h2','Notes'),
 ('n1','Prices: the 2027 MSRPs are higher than our compare-at prices (DF4-505TS $82.00 vs $78.00, PHX1-7129-450 $960.00 vs $912.00). Your worksheet has the 2027 MSRP column, so I did not change any prices in the samples.'),
 ('n1','About Drifire Defense: I used the NSA line the way you approved it for Gemtor (\u201cpart of the National Safety Apparel (NSA) family of\u2026 brands\u201d). Drifire\u2019s website is now part of thinknsa.com.'),
 ('n1','Keywords: there is no keyword research from Ricky for Drifire (same as Massif), so I used Drifire\u2019s product names and plain search terms (FR t-shirt, FR base layer, flight suit, NAVAIR).'),
]

# ---------------- 1. color + part number check ----------------
COLOR=[
 ('h1','Color and Part Number Check (2027 Price List)'),
 ('p','I compared the colors and part numbers (MPN column) on Drifire_Worksheet (40 products, 986 rows) with \u201cDRIFIRE 2027 Prices - recd 2026-12-15\u201d and with Drifire\u2019s website. All MSRPs that are filled in on the worksheet match the price list, including the 10% upcharges. 90 rows still have no MSRP (mostly Tall rows).'),
 ('h2','MPN Changes (an Update, Not a New Product)'),
 ('b1','DF2-762-SB Women\u2019s Sports Bra (your example 1): Desert Sand (DF2-762-SB-DS) is replaced by Tan 499 (DF2-762-SB-TN) and Coyote Brown (DF2-762-SB-CB). Our page has only Desert Sand (5 variants). Suggested update: rename Desert Sand to Tan 499 and add 5 Coyote Brown variants. 2027 MSRP $93.00.'),
 ('b1','DF2-762-BS Women\u2019s Boy Shorts: the same change. Desert Sand (DF2-762-BS-DS) is replaced by Tan 499 and Coyote Brown. Our page has only Desert Sand. 2027 MSRP $74.00.'),
 ('b1','DF4-550VCP V2 Combat Pants: the worksheet MPN column uses DF4-550VFP, which is the V2 Field Pant (MSRP $836.00), and most of the MSRP cells show the field pant price ($836.00 / $919.60). The Combat Pant is DF4-550VCP, MSRP $1,011.00. Same product, so the MPNs and MSRPs on these 30 rows need updating.'),
 ('h2','New Colors on the 2027 Price List (Not on Our Pages)'),
 ('b1','DF4-505TS Short Sleeve Tee: Black (BK). Our description already says \u201cMTO: Black\u201d, but there is no Black variant.'),
 ('b1','DF4-505LS Long Sleeve Tee, DF4-505LP Long John Pant, DF4-505BB Boxer Brief: Navy Blue (NB), Marine Olive (MO), Black (BK).'),
 ('b1','DF4-505TSW Women\u2019s Short Sleeve Tee, DF4-505LSW Women\u2019s Long Sleeve Tee: Navy Blue, Marine Olive, Black.'),
 ('b1','DF2-550CS Combat Shirt and DF2-550CP Combat Pant: NWUIII (N3).'),
 ('b1','DF2-CR-550CP Crye Combat Pant: NWUIII (N3) and NATO Woodland (NW).'),
 ('b1','DF2-CR-550FS Crye Field Shirt: Woodland MARPAT (WM).'),
 ('p','The price list also has Crye combat elbow pads (DF2-CR-550CS-PADS) and knee pads (DF2-CR-550FP-KNEEPAD). They are separate items, not colors, and we don\u2019t sell them.'),
 ('h2','On Our Pages but Not on the 2027 Price List'),
 ('b1','DF4-550VCS V2 Combat Shirt and DF4-550VCP V2 Combat Pants: MultiCam. The price list lists OCP only, with the note \u201cMulticam available upon request, contact customer service or your BDM for more information.\u201d'),
 ('b1','DF2-245LS Heavyweight Long Sleeve Shirt and DF2-245LP Heavyweight Long John Pant: not on the 2027 price list at all (both still have a page on Drifire\u2019s website).'),
 ('b1','DF2-762-SB and DF2-762-BS: Desert Sand (see MPN Changes above).'),
 ('h2','Color Names to Fix'),
 ('b1','DF2-CR-550CS: \u201cNWUII (MTO)\u201d should be NWUIII.'),
 ('b1','DF2-CR-550FS: \u201cMWUIII (MTO)\u201d should be NWUIII.'),
 ('b1','\u201cMarine Olive Drab\u201d (our DF4-505TS page, the worksheet, and Drifire\u2019s website) vs \u201cMarine Olive\u201d (price list): same color. I would keep Marine Olive Drab, as Drifire\u2019s website writes it.'),
 ('h2','Worksheet Rows Where the Color and MPN Do Not Match'),
 ('b1','DF2-762HNG Hot Weather Neck Gaiter: row 257 \u201cTan 499\u201d has MPN DF2-762HNG-BK, and row 259 \u201cBlack\u201d has DF2-762HNG-TN.'),
 ('b1','DF2-762CNG Cold Weather Neck Gaiter: row 255 \u201cTan 499 (MTO)\u201d has DF2-762CNG-CB, and row 256 \u201cCoyote Brown (MTO)\u201d has DF2-762CNG-TN.'),
 ('b1','DF2-MIL-762-PBB Prime Boxer Brief: the \u201cTan 499 (MTO)\u201d rows have -CB part numbers and the \u201cCoyote Brown (MTO)\u201d rows have -TN (all 20 rows).'),
 ('p','Our live pages use the same color names as the worksheet, so either the MPN or the color name is swapped on these rows. Please check which one is right before the import.'),
 ('h2','Stock (S Column on the Price List)'),
 ('p','The price list marks stock items with an S: all DF2-246FDS flight deck jerseys, the PHX1 1-piece flight suit in Sage, the PHX2 flight suit jacket and pant in Sage (men\u2019s and women\u2019s), the PHX4 V2 flight suit jacket and pant in OCP (men\u2019s and women\u2019s), and the Crye pads. Two differences with your Stock? column:'),
 ('b1','The price list marks a whole color as stock (for example PHX1 Sage), but your worksheet marks only some sizes as STOCK (PHX1 Sage: 9 of 33 sizes; PHX2 jacket Sage: 14 of 15). The samples follow your worksheet, since it has the size detail.'),
 ('b1','DF4-505TS: our description says Coyote Brown, Tan 499, Navy Blue, and Marine Olive are in stock, but your worksheet says MTO for every variant and the price list has no S. The sample page follows your worksheet.'),
]

# ---------------- 2. competitor research ----------------
COMP=[
 ('h1','Competitor Research: Drifire Defense'),
 ('p','I looked at who sells the same Drifire Defense products online, and how they show sizes, colors, and made-to-order items. Prices are what the pages showed on Dec 29, 2026.'),
 ('h2','Who Sells Drifire Defense'),
 ('b1','**OpticsPlanet** (and CampSaver, which shows the same catalog and prices): the largest Drifire Defense catalog I found. One page per product with Color, Size, and Body Length (Regular, Long, Short) selectors, Drifire\u2019s feature bullets, a spec table, and a list of \u201cUnavailable & Discontinued Models\u201d. DF4-505TS: list $82.00 (the 2027 MSRP), on sale $42.50 to $79.99, with Black and 3XL. PHX1-7129-450 Sage 42 Regular: list $960.00 (the 2027 MSRP), sale $609.99.'),
 ('b1','**Mil-Bar** (military supply store): Drifire combat shirts with options Color, Size (SM, MD, LG, XL, 2X), and \u201cBranch\u201d (used for Long, Regular, Short). Every Drifire page starts with a note that the item is made to order, may take longer to deliver, and has a 15% restocking charge on returns. DF2-7129-CS-450 NAVAIR Combat Shirt: $526.90 Regular, $579.59 Long or Short (ours: $383.20 / $421.52).'),
 ('b1','**ADS Inc.** and **Fisher Scientific**: Drifire catalogs for government buyers. Their pages did not load for me (blocked), so I could not compare them.'),
 ('b1','**eBay and Walmart sellers**: DF4-505TS at $62.40 and PHX1-7129-450 Tan Long at $802.56. These match our prices exactly, so they may be our own marketplace listings.'),
 ('h2','What Their Pages Do'),
 ('b1','All of them use Drifire\u2019s text word for word, the same bullets as ours. None has its own opening, an Applications section, or an FAQ.'),
 ('b1','Made to order: Mil-Bar puts one note on every page. OpticsPlanet shows some sizes as unavailable and never says which are made to order. We put MTO in the color name, the size name, or the text. Nobody shows stock or MTO per size, so the Availability option would make our pages clearer than any competitor\u2019s.'),
 ('b1','Sizes: OpticsPlanet writes sizes out (Small, Medium) with a separate Body Length selector. Mil-Bar uses Drifire\u2019s codes (SM, MD, 2X).'),
 ('b1','Names: OpticsPlanet calls the flight suit \u201cDRIFIRE FORTREX FR 1-Piece 27P Flight Duty Uniform - NAVAIR - Men\u2019s\u201d, so \u201c27-P\u201d and \u201cflight duty uniform\u201d are in its title. Our sample subtitle has both.'),
 ('h2','Our Position'),
 ('b1','Our prices are 80% of the old MSRP. That is lower than Mil-Bar and OpticsPlanet\u2019s regular prices, but OpticsPlanet\u2019s sale prices are lower on some items (DF4-505TS clearance $42.50, PHX1 Sage 42 Regular $609.99 vs our $729.60).'),
 ('b1','Our weak points are the same Drifire text as everyone else, the same meta description on 41 pages, and MTO shown in 3 different ways.'),
 ('h2','What I Would Take From This'),
 ('b1','Use the Availability option (see Approach and Suggestions).'),
 ('b1','Keep Drifire\u2019s feature bullets, and add our own opening, the part number for each color, an Applications section, and the About Drifire Defense section.'),
 ('b1','Keep one short line with the MTO terms (non-cancellable, non-returnable, usually 4-8 weeks) on every page that has MTO variants.'),
]

# ---------------- 3. questions ----------------
QUESTIONS=[
 ('h1','Questions and Missing Information'),
 ('h2','Questions for You'),
 ('n1','Availability: do you like Color / Size / Availability (size and length together, \u201cIn Stock\u201d or \u201cMade to Order (4-8 weeks)\u201d as the third option)? Should we test it on one product first?'),
 ('n1','Size names: written out (\u201cSmall Regular\u201d, \u201c40 Long\u201d) on all Drifire pages?'),
 ('n1','New colors from the 2027 price list (Color and Part Number Check tab): add them all as variants? Same SKU pattern as now?'),
 ('n1','DF2-762-SB and DF2-762-BS: update both pages from Desert Sand to Tan 499 + Coyote Brown (same page and URL)?'),
 ('n1','DF4-550VCP V2 Combat Pants: change the worksheet MPNs from DF4-550VFP to DF4-550VCP and the MSRP to $1,011.00?'),
 ('n1','MultiCam on the V2 Combat Shirt and Pants (\u201cavailable upon request\u201d on the price list): keep as MTO, or remove?'),
 ('n1','DF2-245LS and DF2-245LP are not on the 2027 price list. Discontinued? Keep, draft, or redirect?'),
 ('n1','DF4-505TS 3XL: Drifire\u2019s website lists SM-3X and the price list has a 3X upcharge, but our page stops at 2XL. Add 3XL?'),
 ('n1','Worksheet rows where the color and MPN do not match (DF2-762HNG, DF2-762CNG, DF2-MIL-762-PBB): which one is right?'),
 ('n1','Is Drifire on our GSA contract? If yes, I would add the GSA line to About Drifire Defense, as on Massif.'),
 ('n1','DF2-802SJ Soft Shell Jacket and DF2-802SP Soft Shell Pant are live (OCP only) but not on the worksheet. The price list also has them in Sage. Are they part of this project?'),
 ('n1','DF4-505TS: our page has \u201cUSMC Certification Number: MODFRN-OD21-001105-13709\u201d. It is not on Drifire\u2019s current page or spec sheet (OpticsPlanet and CampSaver still show it). Keep it?'),
 ('h2','Missing Information'),
 ('b1','The xlsx price list in Tab 1 (\u201cDRIFIRE and WT 2027 Price List - recd 2026-12-28.xlsx\u201d) is not shared with us. I used the PDF from Dec 15. If the xlsx is newer or different, please share it.'),
 ('b1','Lead time: our pages say \u201cusually 4-8 weeks\u201d. Drifire\u2019s website and price list don\u2019t give a lead time. OK to keep 4-8 weeks?'),
 ('b1','Photos: Drifire\u2019s website has 5 photos for most products, but none for the new colors (for example DF4-505TS Black). We may need to ask Drifire for them.'),
 ('b1','No keyword research from Ricky for Drifire.'),
]

# ---------------- product helpers (same layout as Massif) ----------------
def head(d):
    return [('h1',d['tabh1']),
        ('p',f"Product URL: [{A}{d['handle']}]({A}{d['handle']})"),
        ('p',f"Manufacturer page: [{d['mfr'][0]}]({d['mfr'][1]})"),
        ('p',f"Spec sheet: [{d['sheet'][0]}]({d['sheet'][1]})"),
        ('p',f"Version: **{d['version']}**. {d['vnote']}"),
        ('h2','Recommended H1 and Subtitle'),
        ('p','**H1:** '+d['h1']),
        ('p','**Subtitle:** '+d['sub']),
        ('p','Current H1: '+d['cur_h1']),
        ('p','Current subtitle: '+d['cur_sub']),
        ('h2','Revised Product Description'),HDR]
def tail(d):
    it=[('h2','Meta Title and Description'),
        ('p','**Meta title:** '+d['mt']),
        ('p','**Meta description:** '+d['md']),
        ('p','Current meta title: '+d['cur_mt']),
        ('p','Current meta description: '+d['cur_md']),
        ('h2','Variants')]
    it+=[('p',x) for x in d['var_intro']]+[('b1',x) for x in d['variants']]
    it+=[('h2','Notes and Questions')]+[('n1',x) for x in d['notes']]
    return it
CUR_MD='Low prices and fast shipping on Drifire Defense flame resistant for military professionals.'

# ---------------- 4. DF4-505TS ----------------
TS=dict(tab='DF4-505TS - Ultra-Light Short Sleeve Tee',
 tabh1='DF4-505TS: Drifire Defense Ultra-Light Short Sleeve Tee (Partial Rewrite)',
 handle='drifire-df4-505ts-flame-resistant-ultra-lightweight-short-sleeve-tee',
 mfr=('DRIFIRE Advanced Ultra-Light Short Sleeve Tee',N+'product/DF4-505TS-_%20_-_%20_'),
 sheet=('DRIFIRE Advanced Tee (12.2024)','https://images.salsify.com/image/upload/s--nBL8eQZo--/oekbpvun8eips3mrz7fu.pdf'),
 version='Partial rewrite',
 vnote='New H1, subtitle, metas, opening, Applications, and About Drifire Defense; Drifire\u2019s feature bullets kept and corrected; part number per color; stock line updated to your worksheet.',
 h1='Drifire Defense Advanced Ultra-Light FR Short Sleeve Tee \u2013 DF4-505TS',
 sub='Relaxed Fit Flame-Resistant Base Layer T-Shirt (FR-L1), Made in the USA',
 cur_h1='Drifire Defense DF4-505TS Flame Resistant Ultra Lightweight Short Sleeve Tee',
 cur_sub='Drifire Military FR DF4-505TS Ultra Lightweight Layer 1 Short Sleeve T-Shirt',
 mt='Drifire DF4-505TS Ultra-Light FR Short Sleeve Tee - Anchortex',
 md='Drifire Defense DF4-505TS Advanced Ultra-Light Short Sleeve Tee: a relaxed fit FR base layer T-shirt in a soft 4.5 oz. knit, made in the USA. Shop it at Anchortex.',
 cur_mt='Drifire DF4-505TS Flame Resistant Ultra Lightweight Short Sleeve Tee | Anchortex',
 cur_md=CUR_MD,
 var_intro=['Now: 20 variants, Color \u00d7 Size (4 colors, Small to 2XL), SKUs D300479-02 to -35, $62.40 / compare-at $78.00 (2XL $68.64 / $85.80), 2 lb. Proposed:'],
 variants=['Color: Coyote Brown, Tan 499, Navy Blue, Marine Olive Drab (as now), plus Black (new, 2027 price list, 5 variants, SKUs from your import)',
  'Size: Small, Medium, Large, XL, 2XL (as now)',
  'Availability (new option): \u201cMade to Order (4-8 weeks)\u201d on all 25 variants, from your Stock? column',
  'Prices: your worksheet has the 2027 MSRP ($82.00, 2XL $90.20). I did not change prices.'],
 notes=[
  'Stock: our description says \u201cStock: Coyote Brown, Tan 499, Navy Blue, Marine Olive / MTO: Black\u201d, but your worksheet says MTO for every variant and the price list has no S mark for this tee. The new text says all colors and sizes are made to order.',
  'Black: on the 2027 price list (DF4-505TS-BK) and in our current description, but not a variant. Drifire\u2019s website still lists only 4 colors and has no Black photo. Add 5 Black variants?',
  'Sizes: our description says \u201cSmall - 2XL Regular, Tall\u201d, but there are no Tall variants, and Drifire lists SM-3X with no Tall. I removed \u201cTall\u201d. 3XL is on the Questions tab.',
  'Bullets: \u201cDropped, flatlock seams\u201d is now Drifire\u2019s \u201cDropped shoulder, flatlock seams\u201d. Added from Drifire\u2019s page: layer rating FR-L1 and the care instructions. Drifire writes \u201cASTM 1506\u201d; the standard is ASTM F1506, so I used that.',
  'USMC certification number: kept from our page, but it is not on Drifire\u2019s current page or spec sheet (see Questions).',
  'Name: Drifire\u2019s website calls it the \u201cAdvanced Ultra-Light Short Sleeve Tee\u201d, and the price list adds \u201cRelaxed Fit\u201d (the DF4-303TS is the Athletic Fit version). The H1 uses Drifire\u2019s name. URL unchanged.',
  'Left out: the long opening paragraph (repeated claims and broken word formatting in the HTML, for example \u201cMOISTURE MANAGEMEN\u201d + \u201cT\u201d in separate tags).',
  'Photos: 5 now (4 colors at 700\u00d7700, plus a 419\u00d7548 photo). No change.',
 ])
TS_BODY=[
 ('p','The **Drifire Defense Advanced Ultra-Light Short Sleeve Tee (DF4-505TS)** is a relaxed fit flame-resistant (FR) base layer T-shirt, made in the USA from a soft 4.5 oz. knit. It is a layer 1 (FR-L1) garment, worn next to skin under Drifire combat shirts, flight suits, and other FR uniforms. Its flame resistance is inherent and permanent, and the fabric manages moisture and controls odor.'),
 ('b1','Ultra-lightweight 4.5 oz. knit fabric'),
 ('b1','Ultra-lightweight, soft FR fabric reduces chafing and maximizes comfort'),
 ('b1','Inherent and permanent flame resistance, moisture management, and odor control'),
 ('b1','Dropped shoulder, flatlock seams for no-rub comfort'),
 ('b1','Ribbed collar maintains shape'),
 ('b1','Dries up to three times faster than cotton'),
 ('b1','Perfect base layer for other DRIFIRE garments'),
 ('b1','Layer rating: FR-L1'),
 ('b1','FR compliance per ASTM F1506'),
 ('b1','Coyote Brown (DF4-505TS-CB) is Safe to Fly'),
 ('b1','USMC Certification Number: MODFRN-OD21-001105-13709'),
 ('b1','Sizes: Small to 2XL'),
 ('b1','Colors: Coyote Brown (DF4-505TS-CB), Tan 499 (DF4-505TS-TN), Navy Blue (DF4-505TS-NB), Marine Olive Drab (DF4-505TS-MO), Black (DF4-505TS-BK)'),
 ('b1','All colors and sizes are made to order (MTO). '+MTO_TERMS),
 ('b1','Care: machine wash warm, tumble dry low. Do not use chlorine bleach or fabric softeners, and do not iron or starch.'),
 ('b1','Made in the USA, Berry Amendment compliant'),
 ('h3','[H2] Applications'),
 ('p',f'The DF4-505TS is the first layer of a Drifire FR layering system. Wear it next to skin under a combat shirt, flight suit, or other FR uniform, in place of a regular T-shirt. The Coyote Brown color is Safe to Fly. It is made for military personnel, and it is also worn by law enforcement and public safety teams who need an FR base layer. Explore more [Military & Security Base Layers]({BASE}) at Anchortex.'),
]+ABOUT

# ---------------- 5. PHX1-7129-450 ----------------
FS=dict(tab='PHX1-7129-450 - 1-Piece Flight Suit (NAVAIR)',
 tabh1='PHX1-7129-450: Drifire Defense FORTREX FR 1-Piece Flight Suit, NAVAIR (Partial Rewrite)',
 handle='drifire-phx1-7129-450-fortrex-fr-navair-flight-suit',
 mfr=('DRIFIRE FORTREX 1-Piece Flight Suit (NAVAIR)',N+'product/PHX1-7129-450-_%20_-_%20_%20_'),
 sheet=('DRIFIRE FORTREX FR Flight Suit (10.2024)','https://images.salsify.com/image/upload/s--FJWYZU1f--/qxx4ik7qdqt4ohhe7hm6.pdf'),
 version='Partial rewrite',
 vnote='New H1, subtitle, metas, opening, Applications, and About Drifire Defense; Drifire\u2019s feature bullets kept and corrected; sizes fixed; stock shown by the new Availability option.',
 h1='Drifire Defense FORTREX FR 1-Piece Flight Suit, NAVAIR \u2013 PHX1-7129-450',
 sub='NAVAIR-Approved 27-P Flame-Resistant Flight Duty Uniform in Sage or Tan, Made in the USA',
 cur_h1='Drifire Defense PHX1-7129-450 FORTREX FR NAVAIR 1-Piece Flight Suit',
 cur_sub='Drifire Military FR PHX1-7129-450 FORTREX NAVAIR Flightsuit 1-Piece Flight Duty Uniform',
 mt='Drifire PHX1-7129-450 FORTREX FR NAVAIR Flight Suit - Anchortex',
 md='Drifire Defense PHX1-7129-450 FORTREX FR 1-Piece Flight Suit: a NAVAIR-approved 27-P flight duty uniform in Sage or Tan, sizes 32 to 52, made in the USA. Shop it at Anchortex.',
 cur_mt='Drifire PHX1-7129-450 FORTREX FR NAVAIR Flight Suit | Anchortex',
 cur_md=CUR_MD,
 var_intro=['Now: 66 variants, Color \u00d7 Size \u00d7 Length (Sage and Tan; 32 to 52; Regular, Long, Short), SKU D304510 on every variant, 2 lb. Prices: $729.60 / $912.00 (Regular 32-46), $802.56 / $1,003.20 (Long and Short 32-46, Regular 48-52), $882.82 / $1,103.52 (Long and Short 48-52). Proposed (still 66 variants):'],
 variants=['Color: Sage, Tan (as now)',
  'Size: size and length together, 33 values: \u201c32 Short\u201d, \u201c32 Regular\u201d, \u201c32 Long\u201d \u2026 \u201c52 Long\u201d',
  'Availability (new option): \u201cIn Stock\u201d on the 9 Sage sizes marked STOCK on your worksheet (38, 40, 42, 44, 46 Regular and 40, 42, 44, 46 Long); \u201cMade to Order (4-8 weeks)\u201d on the other 57',
  'SKUs and prices unchanged. Your worksheet has the 2027 MSRP ($960.00 / $1,056.00 / $1,161.60).'],
 notes=[
  'Sizes: our description says 30-52, but the variants and Drifire\u2019s page are 32-52. Fixed to 32 to 52.',
  'Our page says \u201cDries four times faster than cotton\u201d; Drifire says three times. Fixed (13 of our Drifire pages say four times).',
  'Left out: \u201cTwice the durability of competitors\u2019 fabrics\u201d (your rule on comparisons with other brands), and \u201cDropped seams for no-rub comfort\u201d and \u201cWicking and fast drying\u201d, which are not on Drifire\u2019s page for this suit. Added from Drifire: layer rating FR-L4, patent number, and the care instructions.',
  'Stock: the price list marks Sage as a stock color, and your worksheet has 9 Sage sizes as STOCK and the rest MTO. I followed your worksheet.',
  'The bullet about stock and MTO no longer lists sizes. The Availability option shows it for each size, so the description doesn\u2019t need updating when stock changes.',
  'Name: Drifire calls it the \u201cDRIFIRE FORTREX 1-Piece Flight Suit (NAVAIR)\u201d. OpticsPlanet uses \u201c27P Flight Duty Uniform\u201d, so the subtitle has \u201c27-P\u201d and \u201cflight duty uniform\u201d. URL unchanged.',
  'Photos: 2 now (Tan, Sage, 700\u00d7700). Drifire\u2019s page has 5 photos. I can add the ones we don\u2019t have (at least 500\u00d7500, short alt text) if you want.',
 ])
FS_BODY=[
 ('p','The **Drifire Defense FORTREX FR 1-Piece Flight Suit (PHX1-7129-450)** is a NAVAIR-approved flight suit in the 27-P design, made in the USA from 4.5 oz. DRIFIRE FORTREX\u00ae, Drifire\u2019s lightweight and durable flame-resistant (FR) fabric. Zippered pockets help prevent foreign object damage (FOD), and the fabric dries up to three times faster than cotton. It comes in Sage and Tan, in sizes 32 to 52 in Short, Regular, and Long.'),
 ('b1','27-P design'),
 ('b1','NAVAIR approved'),
 ('b1','Zippered pockets to prevent FOD hazard'),
 ('b1','Lightweight and durable 4.5 oz. DRIFIRE FORTREX\u00ae fabric'),
 ('b1','Inherent and permanent flame resistance, moisture management, and odor control'),
 ('b1','Dries up to three times faster than cotton'),
 ('b1','Excellent tensile and tear strengths'),
 ('b1','Cool, breathable FR fabric minimizes heat build up'),
 ('b1','Layer rating: FR-L4'),
 ('b1','Patent number: US 9745674'),
 ('b1','Sizes: 32 to 52 in Short, Regular, and Long'),
 ('b1','Colors: Sage (PHX1-7129-450-SG), Tan (PHX1-7129-450-TN)'),
 ('b1','Some sizes ship from stock and others are made to order (MTO); the Availability option shows which. '+MTO_TERMS),
 ('b1','Care: remove patches and empty the pockets, then wash inside out with hook and loop closed, by hand or machine in cold water with a mild detergent, and line dry. Do not use chlorine bleach or fabric softeners, and do not iron, dry clean, starch, or press.'),
 ('b1','Made in the USA, Berry Amendment compliant'),
 ('h3','[H2] Applications'),
 ('p',f'The PHX1-7129-450 is a one-piece flight duty uniform for aircrew who need a NAVAIR-approved flame-resistant flight suit. For a two-piece setup in the same Sage and Tan, Drifire makes the FORTREX FR Flight Suit Duty Jacket and Pants (NAVAIR), which work as a system with the FORTREX FR Combat Shirt (NAVAIR). Explore more [Military Tactical Clothing: Shirts and Pants]({SHP}) at Anchortex.'),
]+ABOUT

PAGES=[(dict(tab='Approach and Suggestions'),APPROACH),
 (dict(tab='Color and Part Number Check'),COLOR),
 (dict(tab='Competitor Research'),COMP),
 (dict(tab='Questions and Missing Information'),QUESTIONS),
 (TS,head(TS)+TS_BODY+tail(TS)),
 (FS,head(FS)+FS_BODY+tail(FS))]

def plain(s): return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('**','')
def checks():
    bad=0
    for d,items in PAGES:
        t=d['tab']
        if len(t)>50: print('TAB TITLE >50',t,len(t));bad+=1
        for k,m in items:
            p=plain(m)
            if '\u2014' in p: print('EM DASH',t,p[:60]);bad+=1
            if '  ' in p or p!=p.strip(): print('SPACES',t,p[:60]);bad+=1
            if "'" in p: print('STRAIGHT APOS',t,p[:60]);bad+=1
            if 'placeholder' in p.lower(): print('PLACEHOLDER WORD',t);bad+=1
            if k=='h3' and p.startswith('[H2]') and p not in ('[H2] Applications','[H2] About Drifire Defense'): print('H2?',t,p);bad+=1
            for u in re.findall(r'\]\(([^)]+)\)',m):
                if u.startswith('https://www.anchortex.com/') and not (u.startswith(C) or u.startswith(A)): print('LINK',t,u);bad+=1
            if re.search(r"\d+'|\d+\u2019 ",p): print('FEET MARK?',t,p[:60])
        if 'h1' in d:
            start=next(i for i,(k,m) in enumerate(items) if m.startswith('Headings marked'))
            end=next(i for i,(k,m) in enumerate(items) if m=='Meta Title and Description')
            for k,m in items[start:end]:
                if '\u2013' in plain(m): print('EN DASH in body',t,plain(m)[:60]);bad+=1
            if d['h1'].count('\u2013')!=1: print('H1 en dash',t);bad+=1
            if '\u2013' in d['mt'] or '\u2013' in d['md'] or '\u2013' in d['sub']: print('EN DASH in meta/sub',t);bad+=1
            print(f"{t}: H1 {len(d['h1'])} | sub {len(d['sub'])} | MT {len(d['mt'])} | MD {len(d['md'])}")
            if not 50<=len(d['mt'])<=65: print('  MT length!');bad+=1
            if not 140<=len(d['md'])<=195: print('  MD length!');bad+=1
            words=sum(len(plain(m).split()) for k,m in items[start+1:end] if k!='h3')
            apps=[plain(items[i+1][1]) for i,(k,m) in enumerate(items) if m=='[H2] Applications'][0]
            print(f'  body words {words} | Applications words {len(apps.split())}')
            if not 50<=len(apps.split())<=90: print('  APPS length!');bad+=1
        else:
            print(f'{t}: {len(items)} paragraphs')
    print('ISSUES',bad)
    return bad

if __name__=='__main__':
    sys.path.insert(0,os.path.join(HERE,'..','scripts','doc-builder'))
    if len(sys.argv)>1 and sys.argv[1]=='build':
        from build3 import build
        i=int(sys.argv[2]);tab=sys.argv[3]
        R,text=build(tab,PAGES[i][1])
        if i==0: R.insert(0,{'updateDocumentTabProperties':{'tabProperties':{'tabId':tab,'title':'Approach and Suggestions'},'fields':'title'}})
        json.dump(R,open(os.path.join(HERE,f'req_d{i}.json'),'w'),ensure_ascii=True)
        print('requests',len(R),'chars',len(text))
    else:
        checks()
