# French Creek remaining 15 products (Dec 11, 2026), copy doc 1rpiuWlRP7MJxzDmoaxe7POyh5edsXuf8a1cm3gr2vO8.
# Uses the shared parts of pfc.py (FC_SERIES, FC_ABOUT, EXPLORE, PRIMARY) with Andrew's Dec 10 marks already applied there.
# Sources: live ANC pages (frenchcreek/live2, Dec 11), fcsafety.com product pages (frenchcreek/site2, Dec 11),
# R50 tech sheet (spec/r50.txt), MW50/MW100 tech sheet (spec/mw.txt), Tripod Systems flyer (spec/tripod_flyer.txt),
# WL-10 tech sheet (spec2/WL-10.txt), Ricky's "Keyword Research" tab (French Creek worksheet, Dec 7).
# Ricky's keyword rules applied: primary in the H1 or first sentence, one [H2] heading, one FAQ, the meta title and the meta description;
# every primary on its own page only; "as support only" keywords used ONCE in the body (never in H1, subtitle, headings, MT or MD).
# Run: python3 -I pfc2.py                      -> checks (new 15 pages + the 4 live pages for cannibalisation)
#      python3 -I pfc2.py build <i> <tabId>    -> req_fc2_<i>.json (i = 0..14, order of P2)
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'pfc.py')).read().split("if __name__")[0])
OLD_PAGES=PAGES
PRIMARY.update({'r50ss':'french creek r50ss','r50t':'french creek r50t','mw50g':'french creek mw50g','mw50ss':'french creek mw50ss',
 'mw50t':'french creek mw50t','mw100ss':'french creek mw100ss','mw100t':'french creek mw100t','s50ss7':'french creek s50ss-7',
 'r50sstp7':'french creek r50ss-tp7','s50ssm7':'french creek s50ss-m7'})
# Ricky: "<keyword> as support only" -> once in the body of that page only
SUPPORT={'r50ss':'confined space lifeline','r50t':'confined space lifeline','mw50g':'confined space winch','mw50ss':'confined space winch',
 'mw50t':'confined space winch','mw100ss':'confined space winch','mw100t':'confined space winch','s50ss7':'tripod rescue system',
 'r50sstp7':'7 foot tripod','s50ssm7':'confined space rescue kit'}

R50T_URL='https://fcsafety.com/wp-content/uploads/2023/07/R50-Self-Retracting-Lifelines-Techsheet-Tech-Sheet-2023.pdf'
MWT_URL='https://fcsafety.com/wp-content/uploads/2026/07/MW50-MW100-REV.pdf'
FLY_URL='https://cdn.shopify.com/s/files/1/2519/5508/files/Tripod-Systems-Flyer.pdf'
WLT_URL='https://fcsafety.com/wp-content/uploads/2025/11/WL-10.pdf'
R50S=('R50 tech sheet',R50T_URL); MWS=('MW50/MW100 tech sheet',MWT_URL); FLY=('Tripod Systems flyer',FLY_URL)
CUR_MD='Low prices and fast shipping on French Creek Productions confined space rescue and fall protection gear and other top workplace safety and PPE brands.'
ROPE={'G':('galvanized steel wire rope','4,200'),'SS':('stainless steel wire rope','3,600'),'T':('Technora® synthetic rope','5,600')}
CAP='130 to 310 lbs under ANSI, 350 lbs under OSHA'
CAPQ='130 to 310 lbs under ANSI and 350 lbs under OSHA. Which one applies depends on whether ANSI or OSHA rules cover your application.'

def r50_bullets(r):
    rope,ts=ROPE[r]
    rope_full=('3/16” braided Technora® synthetic rope' if r=='T' else '3/16” '+rope)
    return ['**Function:** 3-way device for fall arrest, raising, and lowering (rescue and retrieval)',
     f'**Lifeline:** 50 ft of {rope_full}, tensile strength {ts} lbs',
     '**Housing:** Cast aluminum, with an aluminum rope drum',
     '**Internal Parts:** Bronze brake pawls and a stainless steel main spring and fasteners',
     '**Braking:** Dual internal inertia braking system, internal energy absorption system, and a friction brake on the crank',
     '**Maximum Fall Arrest Force:** 900 lbs',
     '**Gear Ratio:** 5.1:1',
     f'**Capacity:** {CAP}',
     '**Snap Hook:** Load indicating, self-locking swivel snap hook with a visual impact indicator (alloy steel, ¾” gate)',
     '**Carabiner:** Alloy steel, 1” gate, 3,600 lb gate strength, 5,000 lb minimum tensile strength',
     '**Includes:** Steel mounting bracket for French Creek tripods, davits, and quadpods, a #45 split pulley, and a carabiner',
     '**Standards:** ANSI Z359.14-2021, OSHA 1926.502 and 1910.66']
def r50_models(r):
    m={'G':'**R50G:** 50 ft galvanized steel wire rope (tensile strength 4,200 lbs)','SS':'**R50SS:** 50 ft stainless steel wire rope (tensile strength 3,600 lbs)','T':'**R50T:** 50 ft Technora® synthetic rope (tensile strength 5,600 lbs)'}
    out=[m[r].replace(')',', this product)') if False else m[r].split(' (')[0]+' (this product)']+[m[k] for k in ('G','SS','T') if k!=r]
    if r=='SS': out.append('**Tripod Systems with the R50SS:** S50SS-7 (with a TP7 tripod), R50SS-TP7 (with a TP7 tripod and carry bag), and S50SS-M7 (with a TP7 tripod and MW50SS work winch)')
    else: out.append('**Tripod Systems:** French Creek tripod systems use the R50G or the R50SS; the R50T is sold on its own')
    return out
def mw_bullets(r,ft,std):
    rope,ts=ROPE[r]
    rope_full=('3/16” braided Technora® synthetic rope' if r=='T' else '3/16” '+rope)
    return [f'**Rope:** {ft} ft of {rope_full}, tensile strength {ts} lbs',
     '**Brake:** Friction brake that keeps the winch from free-wheeling under load',
     '**Housing and Gears:** Plated steel housing, drive gear, and non-drive gear',
     '**Gear Ratio:** 5.1:1',
     '**Capacity:** 350 lbs personnel or 500 lbs materials under OSHA, 130 to 310 lbs under ANSI',
     '**Snap Hook:** Swivel snap hook, plated alloy steel, ¾” gate, 3,600 lb gate strength, 5,000 lb minimum tensile strength',
     '**Carabiner:** Plated alloy steel, 1” gate, 3,600 lb gate strength, 5,000 lb minimum tensile strength',
     '**Split Pulley:** #45 split pulley with a 2⅜” aluminum sheave and a stainless steel axle',
     '**Mounting:** Bracket fits French Creek tripods, davit systems, and quadpods',
     f'**Standards:** {std}']
def mw_models(r,ft):
    names={'G':'galvanized steel wire rope','SS':'stainless steel wire rope','T':'Technora® synthetic rope'}
    me=f'MW{ft}{r}'
    out=[f'**{me}:** {ft} ft of {names[r]} (this product)']
    oth=[f'MW{ft}{k}' for k in ('G','SS','T') if k!=r]
    out.append(f'**{oth[0]} / {oth[1]}:** {ft} ft of '+' or '.join(names[k] for k in ('G','SS','T') if k!=r))
    o2=50 if ft==100 else 100
    out.append(f'**MW{o2}G / MW{o2}SS / MW{o2}T:** The same winch with {o2} ft of rope')
    if me=='MW50G': out.append('**Kit with the MW50G:** S50G-M7 (TP7 tripod, R50G 3-way lifeline, and MW50G work winch)')
    if me=='MW50SS': out.append('**Kit with the MW50SS:** S50SS-M7 (TP7 tripod, R50SS 3-way lifeline, and MW50SS work winch)')
    return out
def kit_bullets(r,winch,bag):
    rope,ts=ROPE[r]; L='R50'+r
    inc=f'TP7 7 ft aluminum tripod, {L} 3-way rescue lifeline'+(f', and MW50{r} work winch' if winch else '')+(', and #204 carry bag' if bag else '')
    if not winch and not bag: inc=inc.replace(', R50',' and R50')
    if bag and not winch: inc=inc.replace(', and #204',', and #204')
    b=[f'**{"Set" if bag else "Kit" if winch else "System"} Includes:** {inc}',
     '**Tripod:** 7 ft, with telescoping and locking aluminum legs, a safety chain, non-slip rubber safety shoes, and 2 attachment points on the steel head',
     '**Tripod Strength:** Designed to withstand 5,000 lbs of vertical load',
     '**System Weight Capacity:** 350 lbs',
     f'**3-Way Rescue Lifeline ({L}):** Self-retracting lifeline that arrests a fall and switches to retrieval mode to raise or lower the worker, with a cast aluminum housing, dual internal inertia braking system, and a friction brake that stops the crank from free-wheeling']
    if winch: b.append(f'**Work Winch (MW50{r}):** Steel frame and drum, with a friction brake that keeps the winch from free-wheeling under load')
    b.append(f'**Rope:** 50 ft of 3/16” {rope} on '+('both the lifeline and the winch' if winch else 'the lifeline')+f' (tensile strength {ts} lbs)')
    b.append('**Gear Ratio:** 5.1:1'+(' on the lifeline and the winch' if winch else ''))
    b.append('**Hardware:** '+('The lifeline and the winch each come' if winch else 'The lifeline comes')+' with a mounting bracket for French Creek tripods, a #45 split pulley, and a carabiner')
    if bag: b.append('**Carry Bag:** #204 bag with a handle and zipper closure')
    b.append(f'**User Capacity:** {CAP}')
    b.append('**Standards:** OSHA 1926.502 and 1910.66, ANSI Z359.1-2007, and ANSI Z359.14-2021 (lifeline)')
    return b
USES_TRIPOD=[('p','Typical uses include:'),
  ('b1','**Water, sewer, and utility crews:** Manhole and vault entries'),
  ('b1','**Industrial maintenance:** Tank, pit, and silo entries'),
  ('b1','**Construction:** Shafts and below-grade structures'),
  ('b1','**Fire departments and rescue teams:** Non-entry rescue from vertical confined spaces'),EXPLORE]
USES_WET=[('p','Typical uses include:'),
  ('b1','**Sewer and wastewater:** Manholes and wet wells'),
  ('b1','**Water utilities:** Vaults, valve pits, and tanks'),
  ('b1','**Industrial plants:** Tanks and vessels used for liquids or chemicals'),
  ('b1','**Rescue teams:** Non-entry rescue and retrieval at wet sites'),EXPLORE]
USES_LINE=[('p','Typical uses include:'),
  ('b1','**Manholes and sewers:** Entries by water, sewer, and public works crews'),
  ('b1','**Tanks and vessels:** Cleaning, inspection, and repair'),
  ('b1','**Utility vaults:** Electrical, gas, and telecom vaults'),
  ('b1','**Rescue teams:** Non-entry rescue and retrieval'),EXPLORE]
USES_WINCH=[('p','Typical uses include:'),
  ('b1','**Utilities and public works:** Manhole and vault entries'),
  ('b1','**Industrial maintenance:** Tanks and pits, including lowering tools and materials'),
  ('b1','**Rescue teams:** A second line on a tripod rescue setup'),EXPLORE]
FAQ=lambda *qa: [('h3','[H2] Frequently Asked Questions')]+[x for q,a in qa for x in (('p',f'**{q}**'),('p',a))]
KWN=lambda s: 'Keywords: '+s

P2=[]
def add2(**k): P2.append(k)

# 1 WL-10 ---------------------------------------------------------------
add2(key='wl',tab='WL-10 - French Creek Flexible Web Access Ladder',
 short='WL-10: French Creek Flexible Web Access Ladder',
 handle='french-creek-wl-flexible-web-access-ladder',
 src=[FCS+'wl-10-flexible-access-rescue-ladder/'], specs=[('WL-10 tech sheet',WLT_URL)],
 primary='web access ladder',
 kw='Primary: web access ladder (not indexed). Secondary: flexible access ladder (not indexed). Ricky\'s note: write for the product.',
 kwlist=['web access ladder','flexible access ladder','310 lbs','fiberglass rungs'],
 h1='French Creek Flexible Web Access Ladder – WL-10',
 cur_h1='FC Safety WL-10 Flexible Web Access Ladder',
 sub='10-Foot Polyester Webbing Ladder with Fiberglass Rungs for Confined Space Access and Rescue',
 cur_sub='French Creek Production WL-10, WL-20, WL-30, WL-40, WL-50 Flexible Web Access Ladder',
 intro=['The **French Creek WL-10** is a 10 ft web access ladder made of high strength polyester webbing and round fiberglass rungs. It is used as part of a confined space access, rescue, and recovery system, and it comes with 2 self-locking carabiners.',
  'French Creek calls it a flexible access ladder. The 1¼” fiberglass rungs are 12” wide, and the ladder has a total working weight capacity of 310 lbs. For a longer drop, several ladders can be joined together with carabiners, or a longer or custom length can be ordered.'],
 bullets=['**Length:** 10 ft',
  '**Webbing:** 1¾” polyester, minimum tensile strength 6,000 lbs',
  '**Rungs:** 1¼” diameter fluted fiberglass reinforced plastic tubing, 12” wide',
  '**Rung Pins:** 18-8 stainless steel spring pins',
  '**Carabiners:** 2 self-locking #354-4 carabiners, plated alloy steel, 1” gate, 5,000 lb minimum tensile strength',
  '**Capacity:** Total working weight of 310 lbs',
  '**Weight:** 9.9 lbs',
  '**Joining:** Multiple ladders can be joined together with carabiners'],
 models=['**WL-10:** 10 ft flexible web ladder (this product)',
  '**Longer Lengths:** French Creek also makes longer and custom-length web ladders, such as the 50 ft WL-50 and the 100 ft WL-100. Contact Anchortex for other lengths'],
 apps=[('h3','[H2] Where a Web Access Ladder Is Used'),
  ('p','A flexible ladder gives a worker or rescuer a way to climb into and out of a vertical opening.')]+[
  ('p','Typical uses include:'),
  ('b1','**Utilities and public works:** Manholes and underground vaults'),
  ('b1','**Industrial plants:** Tanks and pits'),
  ('b1','**Rescue teams:** Access during confined space rescue and recovery'),EXPLORE],
 faq=FAQ(('What is a web access ladder?','It is a flexible ladder made of webbing with rigid rungs. The French Creek WL-10 uses high strength polyester webbing and 1¼” round fiberglass rungs, and it is used for confined space access, rescue, and recovery.'),
  ('How much weight does the ladder hold?','French Creek rates it for a total working weight of 310 lbs.'),
  ('Can I make the ladder longer?','Yes. Several WL-10 ladders can be joined together with carabiners, or you can order a longer or custom length from French Creek through Anchortex.')),
 mt='French Creek Flexible Web Access Ladder - WL-10 at Anchortex',
 cur_mt='French Creek WL Flexible Web Access Ladder | Anchortex',
 md='French Creek WL-10 is a 10 ft flexible web access ladder with polyester webbing, fiberglass rungs, and a 310 lb working capacity for confined space access and rescue. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "web access ladder" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. The secondary "flexible access ladder" (French Creek\'s own product name) is in the second paragraph. Ricky\'s note says to write for the product, so the copy follows the French Creek WL-10 page and tech sheet.'),
  'Research: search results for this term are mostly OSHA shipyard pages about access to confined spaces. Our current page is the only product page that comes up.',
  'Brand name: the current product title starts with "FC Safety". The other French Creek pages and the retailers use "French Creek", so the H1 does too. Should the title stay "FC Safety"?',
  'Weight: French Creek lists an item weight of 9.9 lbs, which I added as a bullet. The variant shipping weight is 8 lbs. Should it be 9.9?',
  'Lengths: the current subtitle lists WL-10, WL-20, WL-30, WL-40, and WL-50, but the page sells only the WL-10. French Creek names WL-50 and WL-100 as examples of longer lengths, so I listed those with "Contact Anchortex for other lengths". OK?',
  'Standards: the WL-10 tech sheet lists none, so none are given.',
  'Price: $374.96, compare-at $394.70 (= worksheet 2026 price list MSRP). No change.',
  'Images: the page already has the French Creek WL-10 photo (425×1361) and an older photo (400×600). French Creek has no other WL-10 photo.'])

# 2 R50SS ---------------------------------------------------------------
add2(key='r50ss',tab='R50SS - French Creek 3-Way Lifeline, Stainless',
 short='R50SS: French Creek 3-Way Rescue Lifeline with Stainless Steel Rope',
 handle='french-creek-r50ss-r50-series-lifeline-w-50-feet-stainless-steel-rope',
 src=[FCS+'self-retracting-lifeline-r50ss/'], specs=[R50S],
 primary='french creek r50ss',
 kw='Primary: french creek r50ss (model term, volume not checked). Support only: confined space lifeline (20/mo, the R50G primary). Ricky\'s note: stainless version of the R50G.',
 kwlist=['french creek r50ss','confined space lifeline','stainless steel wire rope','wet or corrosive'],
 h1='French Creek 3-Way Rescue Lifeline with 50 Ft Stainless Steel Rope – R50SS',
 cur_h1='French Creek R50SS R50 Series Lifeline with 50 Feet Stainless Steel Rope',
 sub='R50 Series Self-Retracting Lifeline with Stainless Steel Wire Rope for Fall Arrest, Rescue, and Retrieval',
 cur_sub='French Creek Production R50SS',
 intro=['The **French Creek R50SS** is the stainless steel version of the R50 series 3-way rescue lifeline, with 50 ft of 3/16” stainless steel wire rope for wet or corrosive sites. Like the galvanized R50G, it arrests a fall, then switches to retrieval mode so the attendant can raise or lower the worker to safety.',
  'This confined space lifeline mounts on a French Creek tripod, davit, or quadpod with its steel bracket. A dual internal inertia braking system locks the line in a fall, a friction brake keeps the crank handle from free-wheeling under load, and the load indicating swivel snap hook shows when the unit has arrested a fall. A #45 split pulley and carabiner are included.'],
 bullets=r50_bullets('SS'), models=r50_models('SS'),
 apps=[('h3','[H2] Where the French Creek R50SS Is Used'),
  ('p','The stainless steel lifeline is chosen for sites where the rope is exposed to water or corrosive conditions.')]+USES_WET,
 faq=FAQ(('Why choose the French Creek R50SS instead of the R50G?','Choose the R50SS when the lifeline will see water or corrosive conditions. Its stainless steel wire rope has a tensile strength of 3,600 lbs, while the galvanized steel rope on the R50G is rated 4,200 lbs. Otherwise the two units are the same.'),
  ('What is the weight capacity?',CAPQ),
  ('What does the lifeline mount on?','Its steel bracket fits French Creek tripods, davit systems, and quadpods. At Anchortex it pairs with the French Creek TP7 and TP9 aluminum tripods.')),
 mt='French Creek R50SS 3-Way Rescue Lifeline at Anchortex',
 cur_mt='French Creek R50SS R50 Series Lifeline with 50 Feet Stainless Steel Rope | Anchortex',
 md='French Creek R50SS is a 3-way rescue lifeline with 50 ft of stainless steel wire rope for wet or corrosive sites. It arrests a fall, then raises or lowers the worker. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek r50ss" is in the first sentence, a heading, an FAQ, the meta title, and the meta description. The H1 keeps our format with the model number at the end, so the model term is not repeated in the H1. "Confined space lifeline" is the R50G primary, so it is used once in the body only, as Ricky\'s "support only" note says. The copy is written for wet or corrosive sites, as Ricky asked.'),
  'Capacity: the French Creek R50SS web page lists 310 lbs. The R50 tech sheet lists 130 to 310 lbs under ANSI and 350 lbs under OSHA, which matches your answer on the R50G tab, so I used that.',
  'Rope strength: stainless steel wire rope is rated 3,600 lbs, lower than galvanized (4,200 lbs), per the R50 tech sheet. The FAQ says this plainly.',
  'Current description: the first sentence is repeated as the first bullet, it says "FcP", and it ends with the old "About French Creek Productions" text. All replaced.',
  'Price: $2,203.24, compare-at $2,319.20 (= worksheet 2026 price list MSRP). No change.',
  'Images: one small image (200×300, an R50G photo). French Creek\'s R50SS page also shows the R50G photo, 408×900, which is below your 500×500 minimum, so I have no new photo to add.'])

# 3 R50T ----------------------------------------------------------------
add2(key='r50t',tab='R50T - French Creek 3-Way Lifeline, Technora',
 short='R50T: French Creek 3-Way Rescue Lifeline with Technora® Rope',
 handle='french-creek-r50t-r50-series-lifeline-w-50-feet-technora-rope',
 src=[FCS+'self-retracting-lifelines-r50t/'], specs=[R50S],
 primary='french creek r50t',
 kw='Primary: french creek r50t (model term, volume not checked). Support only: confined space lifeline (20/mo, the R50G primary). Ricky\'s note: Technora version of the R50G.',
 kwlist=['french creek r50t','confined space lifeline','technora','5,600 lbs'],
 h1='French Creek 3-Way Rescue Lifeline with 50 Ft Technora® Rope – R50T',
 cur_h1='French Creek R50T R50 Series Lifeline with 50 Feet Technora Rope',
 sub='R50 Series Self-Retracting Lifeline with Braided Technora® Synthetic Rope for Fall Arrest, Rescue, and Retrieval',
 cur_sub='French Creek Production R50T',
 intro=['The **French Creek R50T** is the R50 series 3-way rescue lifeline with 50 ft of 3/16” braided Technora® synthetic rope. Of the three R50 rope options, Technora® has the highest tensile strength, 5,600 lbs.',
  'Like the R50G and R50SS, this confined space lifeline arrests a fall, then switches to retrieval mode so the attendant can raise or lower the worker with the crank. It mounts on a French Creek tripod, davit, or quadpod with its steel bracket, and a #45 split pulley and carabiner are included. A load indicating swivel snap hook shows when the unit has arrested a fall.'],
 bullets=r50_bullets('T'), models=r50_models('T'),
 apps=[('h3','[H2] Where the French Creek R50T Is Used'),
  ('p','A 3-way lifeline is the main safety line for a worker going into a vertical confined space, and the line the attendant uses to bring them out.')]+USES_LINE,
 faq=FAQ(('Why choose the French Creek R50T?','Choose it if you want a synthetic rope instead of wire rope. Its braided Technora® rope has a tensile strength of 5,600 lbs, compared with 4,200 lbs for the galvanized steel R50G and 3,600 lbs for the stainless steel R50SS.'),
  ('What is the weight capacity?',CAPQ),
  ('What does the lifeline mount on?','Its steel bracket fits French Creek tripods, davit systems, and quadpods. At Anchortex it pairs with the French Creek TP7 and TP9 aluminum tripods.')),
 mt='French Creek R50T 3-Way Lifeline with Technora Rope at Anchortex',
 cur_mt='French Creek R50T R50 Series Lifeline with 50 Feet Technora Rope | Anchortex',
 md='French Creek R50T is a 3-way rescue lifeline with 50 ft of braided Technora synthetic rope, rated 5,600 lbs. It arrests a fall, then raises or lowers the worker. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek r50t" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). "Confined space lifeline" (R50G primary) is used once in the body only, as support.'),
  'Technora®: Ricky\'s MW100T note asks to mention light weight or non-conductive rope only if the product copy confirms it. French Creek does not say either, so the copy only gives the 5,600 lb tensile strength from the R50 tech sheet. Meta title and description use "Technora" without the ® sign.',
  'Capacity: the French Creek R50T web page lists 130 to 310 lbs under ANSI and 310 lbs under OSHA. The R50 tech sheet says 350 lbs under OSHA, which matches your answer on the R50G tab, so I used the tech sheet.',
  'Left out: the R50T web page also says "Class 1 SRL". The R50G and R50SS pages and the tech sheet do not, so I did not add it.',
  'Price: $2,203.24, compare-at $2,319.20 (= worksheet 2026 price list MSRP). No change.',
  'Images: one small image (200×300, an R50G photo). French Creek has an R50T photo, but it is 408×900, below your 500×500 minimum.'])

# 4-6 MW50 --------------------------------------------------------------
STD50='OSHA 1926.502 and 1910.66, ANSI Z359.1-2007'
STD100='OSHA 1926.502 and 1910.66, ANSI Z359.1'
add2(key='mw50g',tab='MW50G - French Creek Work Winch, 50 Ft Galvanized',
 short='MW50G: French Creek Work Winch with 50 Ft Galvanized Steel Rope',
 handle='french-creek-mw50g-mw-series-winch-w-50-foot-galvanized-steel-rope',
 src=[FCS+'mw50g/'], specs=[MWS],
 primary='french creek mw50g',
 kw='Primary: french creek mw50g (model term, volume not checked). Support only: confined space winch (100/mo, the MW100G primary). Ricky\'s note: 50 ft version of the MW100G; other MW winches lead with the model and rope type.',
 kwlist=['french creek mw50g','confined space winch','work winch','galvanized steel wire rope'],
 h1='French Creek Work Winch with 50 Ft Galvanized Steel Rope – MW50G',
 cur_h1='French Creek MW50G MW Series Winch with 50 Foot Galvanized Steel Rope',
 sub='MW Series Winch with a Friction Brake for Raising and Lowering on a French Creek Tripod, Davit, or Quadpod',
 cur_sub='French Creek Production MW50G',
 intro=['The **French Creek MW50G** is an MW series work winch with 50 ft of 3/16” galvanized steel wire rope. It mounts on a French Creek tripod, davit, or quadpod and gives the crew a line for raising and lowering, and its friction brake keeps the winch from free-wheeling under load.',
  'This confined space winch has a plated steel housing and gears and a 5.1:1 gear ratio, and it comes with a mounting bracket, a #45 split pulley, a carabiner, and a swivel snap hook. It is the winch in the French Creek S50G-M7 kit, where it works next to an R50G 3-way rescue lifeline.'],
 bullets=mw_bullets('G',50,STD50), models=mw_models('G',50),
 apps=[('h3','[H2] Where the French Creek MW50G Is Used'),
  ('p','The winch gives a tripod a dedicated line for raising and lowering a worker or equipment.')]+USES_WINCH,
 faq=FAQ(('What is the capacity of the French Creek MW50G?','350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.'),
  ('What does the winch mount on?','Its bracket fits French Creek tripods, davit systems, and quadpods. At Anchortex it pairs with the TP7 and TP9 aluminum tripods.'),
  ('Should I choose 50 ft or 100 ft of rope?','Choose by the depth of the space. The MW50G carries 50 ft of rope, and the MW100G carries 100 ft for deeper entries.')),
 mt='French Creek MW50G Winch with Galvanized Rope at Anchortex',
 cur_mt='French Creek MW50G MW Series Winch with 50 Foot Galvanized Steel Rope | Anchortex',
 md='French Creek MW50G is a work winch with 50 ft of galvanized steel wire rope and a friction brake for raising and lowering on a tripod, davit, or quadpod. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek mw50g" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). The meta title and description lead with the model and rope type, as Ricky asked. "Confined space winch" is the MW100G primary, so it is used once in the body only, as support.'),
  'Name: French Creek calls it a "Material Work Winch". I called it a "work winch", as on the S50G-M7 page (your answer there: yes).',
  'Capacity and standards: from the MW50/MW100 tech sheet (350 lbs personnel or 500 lbs materials under OSHA, 130 to 310 lbs under ANSI) and the French Creek MW50G page (OSHA, ANSI Z359.1-2007).',
  'Price: $818.11, compare-at $861.17 (= worksheet 2026 price list MSRP). No change.',
  'Images: one small image (200×300). French Creek has an MW50G photo, 600×554 (winch mounted on a tripod leg). Add it?'])

add2(key='mw50ss',tab='MW50SS - French Creek Work Winch, 50 Ft Stainless',
 short='MW50SS: French Creek Work Winch with 50 Ft Stainless Steel Rope',
 handle='french-creek-mw50ss-mw-series-winch-50-stainless-steel-rope',
 src=[FCS+'mw50ss/'], specs=[MWS],
 primary='french creek mw50ss',
 kw='Primary: french creek mw50ss (model term, volume not checked). Support only: confined space winch (100/mo, the MW100G primary). Ricky\'s note: 50 ft stainless version.',
 kwlist=['french creek mw50ss','confined space winch','stainless steel wire rope','wet or corrosive'],
 h1='French Creek Work Winch with 50 Ft Stainless Steel Rope – MW50SS',
 cur_h1='French Creek MW50SS MW Series Winch - 50\' Stainless Steel Rope',
 sub='MW Series Winch with Stainless Steel Wire Rope and a Friction Brake for Wet or Corrosive Sites',
 cur_sub='French Creek Production MW50SS',
 intro=['The **French Creek MW50SS** is an MW series work winch with 50 ft of 3/16” stainless steel wire rope, for wet or corrosive sites. It mounts on a French Creek tripod, davit, or quadpod and gives the crew a line for raising and lowering, and its friction brake keeps the winch from free-wheeling under load.',
  'This confined space winch has a plated steel housing and gears and a 5.1:1 gear ratio, and it comes with a mounting bracket, a #45 split pulley, a carabiner, and a swivel snap hook. It is the winch in the S50SS-M7 kit, next to an R50SS 3-way rescue lifeline.'],
 bullets=mw_bullets('SS',50,STD50), models=mw_models('SS',50),
 apps=[('h3','[H2] Where the French Creek MW50SS Is Used'),
  ('p','The stainless steel winch is chosen for sites where the rope is exposed to water or corrosive conditions.')]+USES_WET,
 faq=FAQ(('Why choose the French Creek MW50SS instead of the MW50G?','Choose the MW50SS when the rope will see water or corrosive conditions. Its stainless steel wire rope has a tensile strength of 3,600 lbs, while the galvanized steel rope on the MW50G is rated 4,200 lbs. Otherwise the two winches are the same.'),
  ('What is the capacity of the winch?','350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.'),
  ('What does the winch mount on?','Its bracket fits French Creek tripods, davit systems, and quadpods. At Anchortex it pairs with the TP7 and TP9 aluminum tripods.')),
 mt='French Creek MW50SS Winch with Stainless Rope at Anchortex',
 cur_mt='French Creek MW50SS MW Series Winch - 50\' Stainless Steel Rope | Anchortex',
 md='French Creek MW50SS is a work winch with 50 ft of stainless steel wire rope for wet or corrosive sites, with a friction brake for raising and lowering on a tripod. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek mw50ss" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). Meta title and description lead with the model and rope type. "Confined space winch" (MW100G primary) is used once in the body only, as support. Written for wet or corrosive sites.'),
  'Current description: the last bullet says "Includes 50 feet of galvanized steel wire rope", which is wrong for this stainless steel model. Fixed.',
  'Kit: the French Creek Tripod Systems flyer lists the MW50SS as the winch in the S50SS-M7 (your note: "SS" means stainless steel for both ropes).',
  'Price: $899.12, compare-at $946.44 (= worksheet 2026 price list MSRP). No change.',
  'Images: one small image (200×300, the MW50G photo). French Creek has an MW50SS photo, 600×554. Add it?'])

add2(key='mw50t',tab='MW50T - French Creek Work Winch, 50 Ft Technora',
 short='MW50T: French Creek Work Winch with 50 Ft Technora® Rope',
 handle='french-creek-mw50t-mw-series-winch-50-technora-rope',
 src=[FCS+'mw50t/'], specs=[MWS],
 primary='french creek mw50t',
 kw='Primary: french creek mw50t (model term, volume not checked). Support only: confined space winch (100/mo, the MW100G primary). Ricky\'s note: 50 ft Technora version.',
 kwlist=['french creek mw50t','confined space winch','technora','5,600 lbs'],
 h1='French Creek Work Winch with 50 Ft Technora® Rope – MW50T',
 cur_h1='French Creek MW50T MW Series Winch - 50\' Technora Rope',
 sub='MW Series Winch with Braided Technora® Synthetic Rope and a Friction Brake for Raising and Lowering',
 cur_sub='French Creek Production MW50T',
 intro=['The **French Creek MW50T** is an MW series work winch with 50 ft of 3/16” braided Technora® synthetic rope. Of the three MW rope options, Technora® has the highest tensile strength, 5,600 lbs.',
  'This confined space winch mounts on a French Creek tripod, davit, or quadpod, and its friction brake keeps it from free-wheeling under load. It has a plated steel housing and gears and a 5.1:1 gear ratio, and it comes with a mounting bracket, a #45 split pulley, a carabiner, and a swivel snap hook.'],
 bullets=mw_bullets('T',50,STD50), models=mw_models('T',50),
 apps=[('h3','[H2] Where the French Creek MW50T Is Used'),
  ('p','The winch gives a tripod a dedicated line for raising and lowering a worker or equipment.')]+USES_WINCH,
 faq=FAQ(('Why choose the French Creek MW50T?','Choose it if you want a synthetic rope instead of wire rope. Its braided Technora® rope has a tensile strength of 5,600 lbs, compared with 4,200 lbs for the galvanized steel MW50G and 3,600 lbs for the stainless steel MW50SS.'),
  ('What is the capacity of the winch?','350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.'),
  ('What does the winch mount on?','Its bracket fits French Creek tripods, davit systems, and quadpods. At Anchortex it pairs with the TP7 and TP9 aluminum tripods.')),
 mt='French Creek MW50T Winch with Technora Rope at Anchortex',
 cur_mt='French Creek MW50T MW Series Winch - 50\' Technora Rope | Anchortex',
 md='French Creek MW50T is a work winch with 50 ft of braided Technora synthetic rope, rated 5,600 lbs, and a friction brake for raising and lowering on a tripod. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek mw50t" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). Meta title and description lead with the model and rope type. "Confined space winch" (MW100G primary) is used once in the body only, as support.'),
  'Technora®: French Creek does not say the rope is light weight or non-conductive, so the copy only gives the 5,600 lb tensile strength (MW50/MW100 tech sheet), as Ricky\'s MW100T note asks.',
  'Price: $899.12, compare-at $946.44 (= worksheet 2026 price list MSRP). No change.',
  'Images: one small image (200×300, the MW50G photo). French Creek has an MW50T photo, 600×554. Add it?'])

# 7-9 MW100 -------------------------------------------------------------
MW100_PRICE='Price: the worksheet has no MSRP for the MW100 winches (#N/A). The page is $%s, compare-at $%s, which is %s the MW50%s ($%s / $%s). Shouldn\'t the 100 ft winch cost more than the 50 ft one? Please check with French Creek.'
add2(key='mw100g',tab='MW100G - French Creek Confined Space Winch, 100 Ft',
 short='MW100G: French Creek Confined Space Winch with 100 Ft Galvanized Steel Rope',
 handle='french-creek-mw100g-mw-series-winch-w-100-feet-galvanized-steel-rope',
 src=[], src_note='French Creek has no web page for the MW100 winches; the MW50/MW100 tech sheet covers them. Closest page: [https://fcsafety.com/product/mw50g/](https://fcsafety.com/product/mw50g/)',
 specs=[MWS],
 primary='confined space winch',
 kw='Primary: confined space winch (100/mo, KD0). Ricky\'s note: best winch term in the set; used on this page only. Other MW winches lead with the model and rope type.',
 kwlist=['confined space winch','work winch','galvanized steel wire rope','100 ft'],
 h1='French Creek Confined Space Winch with 100 Ft Galvanized Steel Rope – MW100G',
 cur_h1='French Creek MW100G MW Series Winch with 100 Feet Galvanized Steel Rope',
 sub='MW Series Work Winch with a Friction Brake for Raising and Lowering in Deep Vertical Spaces',
 cur_sub='French Creek Production MW100G',
 intro=['The **French Creek MW100G** is a confined space winch with 100 ft of 3/16” galvanized steel wire rope, twice the rope of the 50 ft MW50G. It mounts on a French Creek tripod, davit, or quadpod and gives the crew a line for raising and lowering a worker or materials.',
  'A friction brake keeps the winch from free-wheeling under load. The MW series winch has a plated steel housing and gears and a 5.1:1 gear ratio, and it comes with a mounting bracket, a #45 split pulley, a carabiner, and a swivel snap hook.'],
 bullets=mw_bullets('G',100,STD100), models=mw_models('G',100),
 apps=[('h3','[H2] Confined Space Winch Uses'),
  ('p','A winch on a tripod gives the attendant a dedicated line for raising and lowering. The 100 ft rope suits deeper vertical spaces.')]+USES_WINCH,
 faq=FAQ(('What is a confined space winch used for?','It mounts on a tripod, davit, or quadpod over the opening and raises and lowers a worker or materials with a hand crank. The MW100G carries 100 ft of galvanized steel wire rope.'),
  ('What is the capacity of the MW100G?','350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.'),
  ('Should I choose 50 ft or 100 ft of rope?','Choose by the depth of the space. The MW100G carries 100 ft of rope for deeper entries, and the MW50G carries 50 ft.')),
 mt='French Creek Confined Space Winch - MW100G at Anchortex',
 cur_mt='French Creek MW100G MW Series Winch with 100 Feet Galvanized Steel Rope | Anchortex',
 md='French Creek MW100G is a confined space winch with 100 ft of galvanized steel wire rope and a friction brake for raising and lowering on a tripod, davit, or quadpod. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "confined space winch" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. As Ricky noted, it is the main keyword on this page only; the other 5 MW pages lead with their model and rope type and use it once in the body as support.'),
  'Research: the results for "confined space winch" are manufacturer pages (3M DBI-SALA, Honeywell Miller, MSA, Safewaze), mostly 60 to 65 ft personnel winches. None show French Creek.',
  'Source: French Creek has no web page for the MW100 winches. The specs come from the MW50/MW100 tech sheet, which lists the MW100G, MW100SS, and MW100T. Standards are from the tech sheet (ANSI Z359.1, OSHA 1926.502 and 1910.66).',
  MW100_PRICE%('802.75','845.00','less than','G','818.11','861.17'),
  'Images: one small image (200×300, the MW50G photo). French Creek has no MW100 photo. The 600×554 MW50G photo shows the same winch model with the shorter rope. Use it?'])

add2(key='mw100ss',tab='MW100SS - French Creek Winch, 100 Ft Stainless',
 short='MW100SS: French Creek Work Winch with 100 Ft Stainless Steel Rope',
 handle='french-creek-mw100ss-mw-series-winch-w-100-feet-stainless-steel-rope',
 src=[], src_note='French Creek has no web page for the MW100 winches; the MW50/MW100 tech sheet covers them. Closest page: [https://fcsafety.com/product/mw50ss/](https://fcsafety.com/product/mw50ss/)',
 specs=[MWS],
 primary='french creek mw100ss',
 kw='Primary: french creek mw100ss (model term, volume not checked). Support only: confined space winch (100/mo, the MW100G primary). Ricky\'s note: stainless version of the MW100G; write for corrosive or wet sites.',
 kwlist=['french creek mw100ss','confined space winch','stainless steel wire rope','wet or corrosive'],
 h1='French Creek Work Winch with 100 Ft Stainless Steel Rope – MW100SS',
 cur_h1='French Creek MW100SS MW Series Winch with 100 Feet Stainless Steel Rope',
 sub='MW Series Winch with 100 Ft of Stainless Steel Wire Rope for Deep Entries at Wet or Corrosive Sites',
 cur_sub='French Creek Production MW100SS Winch with 100 Feet Stainless Steel Rope',
 intro=['The **French Creek MW100SS** is an MW series work winch with 100 ft of 3/16” stainless steel wire rope, for deeper entries at wet or corrosive sites. It mounts on a French Creek tripod, davit, or quadpod and gives the crew a line for raising and lowering.',
  'This confined space winch has a friction brake that keeps it from free-wheeling under load, a plated steel housing and gears, and a 5.1:1 gear ratio. It comes with a mounting bracket, a #45 split pulley, a carabiner, and a swivel snap hook.'],
 bullets=mw_bullets('SS',100,STD100), models=mw_models('SS',100),
 apps=[('h3','[H2] Where the French Creek MW100SS Is Used'),
  ('p','The stainless steel winch is chosen for deep spaces where the rope is exposed to water or corrosive conditions.')]+USES_WET,
 faq=FAQ(('Why choose the French Creek MW100SS instead of the MW100G?','Choose the MW100SS when the rope will see water or corrosive conditions. Its stainless steel wire rope has a tensile strength of 3,600 lbs, while the galvanized steel rope on the MW100G is rated 4,200 lbs. Otherwise the two winches are the same.'),
  ('What is the capacity of the winch?','350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.'),
  ('Should I choose 50 ft or 100 ft of rope?','Choose by the depth of the space. The MW100SS carries 100 ft of rope, and the MW50SS carries 50 ft.')),
 mt='French Creek MW100SS Winch with Stainless Rope at Anchortex',
 cur_mt='French Creek MW100SS MW Series Winch with 100 Feet Stainless Steel Rope | Anchortex',
 md='French Creek MW100SS is a work winch with 100 ft of stainless steel wire rope for deep entries at wet or corrosive sites, with a friction brake for raising and lowering. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek mw100ss" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). Meta title and description lead with the model and rope type. "Confined space winch" (MW100G primary) is used once in the body only, as support. Written for wet or corrosive sites, as Ricky asked.'),
  'Source: French Creek has no web page for the MW100 winches; specs are from the MW50/MW100 tech sheet.',
  MW100_PRICE%('874.95','921.00','less than','SS','899.12','946.44'),
  'Images: one small image (200×300, the MW50G photo). French Creek has no MW100 photo; the 600×554 MW50SS photo shows the same winch model. Use it?'])

add2(key='mw100t',tab='MW100T - French Creek Work Winch, 100 Ft Technora',
 short='MW100T: French Creek Work Winch with 100 Ft Technora® Rope',
 handle='french-creek-mw100t-mw-series-winch-w-100-feet-technora-rope',
 src=[], src_note='French Creek has no web page for the MW100 winches; the MW50/MW100 tech sheet covers them. Closest page: [https://fcsafety.com/product/mw50t/](https://fcsafety.com/product/mw50t/)',
 specs=[MWS],
 primary='french creek mw100t',
 kw='Primary: french creek mw100t (model term, volume not checked). Support only: confined space winch (100/mo, the MW100G primary). Ricky\'s note: Technora rope version; write for what the rope is good for (light weight, non-conductive), if the product copy confirms it.',
 kwlist=['french creek mw100t','confined space winch','technora','5,600 lbs'],
 h1='French Creek Work Winch with 100 Ft Technora® Rope – MW100T',
 cur_h1='French Creek MW100T MW Series Winch with 100 Feet Technora Rope',
 sub='MW Series Winch with 100 Ft of Braided Technora® Synthetic Rope and a Friction Brake',
 cur_sub='French Creek Production MW100T',
 intro=['The **French Creek MW100T** is an MW series work winch with 100 ft of 3/16” braided Technora® synthetic rope. Of the three MW rope options, Technora® has the highest tensile strength, 5,600 lbs.',
  'This confined space winch mounts on a French Creek tripod, davit, or quadpod for raising and lowering, and its friction brake keeps it from free-wheeling under load. It has a plated steel housing and gears and a 5.1:1 gear ratio, and it comes with a mounting bracket, a #45 split pulley, a carabiner, and a swivel snap hook.'],
 bullets=mw_bullets('T',100,STD100), models=mw_models('T',100),
 apps=[('h3','[H2] Where the French Creek MW100T Is Used'),
  ('p','A winch on a tripod gives the attendant a dedicated line for raising and lowering. The 100 ft rope suits deeper vertical spaces.')]+USES_WINCH,
 faq=FAQ(('Why choose the French Creek MW100T?','Choose it if you want a synthetic rope instead of wire rope. Its braided Technora® rope has a tensile strength of 5,600 lbs, compared with 4,200 lbs for the galvanized steel MW100G and 3,600 lbs for the stainless steel MW100SS.'),
  ('What is the capacity of the winch?','350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.'),
  ('Should I choose 50 ft or 100 ft of rope?','Choose by the depth of the space. The MW100T carries 100 ft of rope, and the MW50T carries 50 ft.')),
 mt='French Creek MW100T Winch with Technora Rope at Anchortex',
 cur_mt='French Creek MW100T MW Series Winch with 100 Feet Technora Rope | Anchortex',
 md='French Creek MW100T is a work winch with 100 ft of braided Technora synthetic rope, rated 5,600 lbs, and a friction brake for raising and lowering on a tripod. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek mw100t" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). Meta title and description lead with the model and rope type. "Confined space winch" (MW100G primary) is used once in the body only, as support.'),
  'Technora®: Ricky asked to mention light weight or non-conductive rope only if the product copy confirms it. French Creek does not say either (the tech sheet gives only the 5,600 lb tensile strength), so I left both out.',
  'Source: French Creek has no web page for the MW100 winches; specs are from the MW50/MW100 tech sheet.',
  MW100_PRICE%('874.95','921.00','less than','T','899.12','946.44'),
  'Images: one small image (200×300, the MW50G photo). French Creek has no MW100 photo; the 600×554 MW50T photo shows the same winch model. Use it?'])

# 10 TP9 ----------------------------------------------------------------
add2(key='tp9',tab='TP9 - French Creek 9-Foot Rescue Tripod',
 short='TP9: French Creek 9-Foot Aluminum Confined Space Rescue Tripod',
 handle='french-creek-tp9-9-foot-confined-space-rescue-tripod',
 src=[FCS+'tp9/'], specs=[FLY],
 primary='confined space rescue tripod',
 kw='Primary: confined space rescue tripod (150/mo, KD0). Ricky\'s note: 9 ft version of the TP7; use 9 foot in the title.',
 kwlist=['confined space rescue tripod','9 foot','5,000 lbs','350 lbs'],
 h1='French Creek 9-Foot Aluminum Confined Space Rescue Tripod – TP9',
 cur_h1='French Creek TP9 9-Foot Confined Space Rescue Tripod',
 sub='Taller Portable Tripod with Telescoping Aluminum Legs and a 2-Point Steel Head for Entry and Rescue',
 cur_sub='French Creek Production TP9 Confined Space Rescue 9\' Tripod',
 intro=['The **French Creek TP9** is a 9-foot aluminum confined space rescue tripod that stands over a manhole, tank, or vault opening. It gives more height above the opening than the 7 ft TP7, which helps when a worker has to be lifted over a raised rim or hatch.',
  'The tripod is designed to withstand 5,000 lbs of vertical load and has a weight capacity of 350 lbs. Its aluminum legs telescope and lock, a safety chain is included, and non-slip rubber safety shoes grip the ground. The steel head has 2 attachment points, so it can hold a 3-way rescue lifeline and a work winch together. It is lightweight and portable, and one person can set it up quickly.'],
 bullets=['**Height:** 9 ft',
  '**Legs:** Aluminum, telescoping and locking, with a safety chain',
  '**Head:** Steel head with 2 attachment points for lifelines',
  '**Feet:** Non-slip rubber safety shoes',
  '**Vertical Load:** Designed to withstand 5,000 lbs of vertical load',
  '**Weight Capacity:** 350 lbs',
  '**Setup:** Lightweight and portable, with quick single-person setup',
  '**Standards:** OSHA and ANSI Z359.1-2007'],
 models=['**TP9:** 9 ft aluminum tripod (this product)',
  '**TP7:** 7 ft aluminum tripod (shorter version)',
  '**Sold Separately:** R50 series 3-way rescue lifelines and MW series work winches'],
 apps=[('h3','[H2] Confined Space Rescue Tripod Uses'),
  ('p','A tripod puts the anchor point directly above a vertical opening, where a worker is lowered in and brought back out.'),
  ('p','Typical uses include:'),
  ('b1','**Utilities and public works:** Manholes, sewer lines, and water and electrical vaults'),
  ('b1','**Industrial plants and refineries:** Tanks, pits, and silos, including openings with a raised rim or hatch'),
  ('b1','**Construction:** Shafts and below-grade vaults on job sites'),
  ('b1','**Fire and rescue teams:** Non-entry rescue from vertical confined spaces'),
  EXPLORE],
 faq=FAQ(('When do I need a 9 ft confined space rescue tripod?','Choose the TP9 when you need more height above the opening, for example to lift a worker over a raised rim or hatch. Where overhead room is limited, the 7 ft TP7 fits better. Both have the same 2-point head.'),
  ('What mounts on the TP9?','A 3-way rescue lifeline, a work winch, or both. French Creek R50 series lifelines and MW series winches come with brackets that fit French Creek tripods.'),
  ('What else do I need with the tripod?','Add a 3-way rescue lifeline such as the French Creek R50G for fall protection and retrieval, and a work winch such as the MW50G or MW100G if you need a second line.')),
 mt='French Creek 9-Foot Confined Space Rescue Tripod at Anchortex',
 cur_mt='French Creek TP9 9-Foot Confined Space Rescue Tripod | Anchortex',
 md='French Creek TP9 is a 9 ft aluminum confined space rescue tripod with telescoping legs, a 2-point steel head, and a 350 lb weight capacity for entry and rescue. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "confined space rescue tripod" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. "9-Foot" is in the H1 and meta title, as Ricky asked. "Confined space tripod" is the TP7 primary, so it is not used here as a phrase.'),
  'Research: the results for this term are 3M DBI-SALA and Honeywell Miller 9 ft tripods and tripod kits, plus the CMC Triskelion.',
  'Meta title: "French Creek 9-Foot Confined Space Rescue Tripod - TP9 at Anchortex" would be 69 characters, so the model number is left out of the meta title. It is in the H1 and the meta description.',
  'Specs: same as the TP7 except the 9 ft height (French Creek TP9 page: 9 ft, 350 lbs, OSHA, ANSI Z359.1-2007; flyer: 5,000 lbs vertical load).',
  'Current description: the first bullet is repeated as the last bullet, and the subtitle says "9\' Tripod". Both fixed.',
  'Price: $660.38, compare-at $695.14 (= worksheet 2026 price list MSRP). No change.',
  'Images: the current image is the TP7 photo (195×260). French Creek has a TP9 photo, 600×859. Add it?'])

# 11 S50G-7 -------------------------------------------------------------
add2(key='s50g7',tab='S50G-7 - French Creek Tripod Rescue System',
 short='S50G-7: French Creek Tripod Rescue System with Aluminum Tripod and 3-Way Lifeline',
 handle='french-creek-s50g-7-7-foot-tripod-w-rescue-lifeline-w-50-feet-galvanized-rope',
 src=[FCS+'s50g-7/'], specs=[R50S,FLY],
 primary='tripod rescue system',
 kw='Primary: tripod rescue system (70/mo, KD0). Ricky\'s note: tripod plus rescue lifeline, no winch.',
 kwlist=['tripod rescue system','3-way rescue lifeline','galvanized steel wire rope','no winch'],
 h1='French Creek Tripod Rescue System with Aluminum Tripod and 3-Way Lifeline – S50G-7',
 cur_h1='French Creek S50G-7 7 Foot Tripod with Rescue Lifeline with 50 Feet Galvanized Rope',
 sub='TP7 7 Ft Aluminum Tripod and R50G 3-Way Rescue Lifeline with 50 Ft of Galvanized Steel Wire Rope',
 cur_sub='French Creek Production S50G-7',
 intro=['The **French Creek S50G-7** is a tripod rescue system that pairs a TP7 7 ft aluminum tripod with an R50G 3-way rescue lifeline. The lifeline protects the entrant from a fall and lets the attendant raise or lower them, using 50 ft of 3/16” galvanized steel wire rope. It does not include a winch.'],
 bullets=kit_bullets('G',False,False),
 models=['**S50G-7:** Galvanized steel wire rope (this product)',
  '**S50SS-7:** Stainless steel wire rope',
  '**With a Carry Bag:** R50G-TP7 (the same tripod and lifeline with a #204 carry bag)',
  '**With a Winch:** S50G-M7 (adds an MW50G work winch)',
  '**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches'],
 apps=[('h3','[H2] Where a Tripod Rescue System Is Used'),
  ('p','A tripod and a 3-way lifeline are the basic setup for non-entry rescue from a vertical confined space: the attendant brings the worker out without anyone else going in.')]+USES_TRIPOD,
 faq=FAQ(('What is included in this tripod rescue system?','A TP7 7 ft aluminum tripod and an R50G 3-way rescue lifeline with 50 ft of galvanized steel wire rope, a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('What is the difference between the S50G-7 and the R50G-TP7?','Both have the same TP7 tripod and R50G lifeline. The R50G-TP7 adds a #204 carry bag.'),
  ('Do I need a winch as well?','The 3-way lifeline raises and lowers the worker on its own. If you want a separate line for raising and lowering, the S50G-M7 adds an MW50G work winch.')),
 mt='French Creek Tripod Rescue System - S50G-7 at Anchortex',
 cur_mt='French Creek S50G-7 7 Foot Tripod with Rescue Lifeline with 50 Feet Galvanized Rope | Anchortex',
 md='French Creek S50G-7 is a tripod rescue system with a TP7 7 ft aluminum tripod and an R50G 3-way rescue lifeline with 50 ft of galvanized steel wire rope. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "tripod rescue system" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. "7 foot tripod" is the R50G-TP7 primary, so this page says "7 ft aluminum tripod" instead.'),
  'Research: the results for this term are CMC, 3M DBI-SALA, Honeywell Miller, and FallTech tripods and kits. Most kits include a winch, so the copy says plainly that this one does not.',
  'Standards: same as the S50G-M7 (your answer there: add ANSI Z359.14-2021 for the lifeline).',
  'Current description: says "confined space safety kit", "FcP", and "TP Series", and repeats the separate TP7 and R50G pages. Replaced.',
  'Price: $2,316.79, compare-at $2,438.73 (= worksheet MSRP from customer service). No change.',
  'Images: one small image (191×300). French Creek has an S50G-7 photo, 600×859 (tripod with the R50G mounted). Add it?'])

# 12 S50SS-7 ------------------------------------------------------------
add2(key='s50ss7',tab='S50SS-7 - French Creek Tripod, Stainless Lifeline',
 short='S50SS-7: French Creek Tripod and 3-Way Rescue Lifeline with Stainless Steel Rope',
 handle='french-creek-s50ss-7-7-foot-tripod-w-rescue-lifeline-w-50-feet-stainless-rope',
 src=[], src_note='French Creek has no web page for the S50SS-7; the Tripod Systems flyer lists it. Galvanized version: [https://fcsafety.com/product/s50g-7/](https://fcsafety.com/product/s50g-7/)',
 specs=[R50S,FLY],
 primary='french creek s50ss-7',
 kw='Primary: french creek s50ss-7 (model term, volume not checked). Support only: tripod rescue system (70/mo, the S50G-7 primary). Ricky\'s note: stainless version of the S50G-7.',
 kwlist=['french creek s50ss-7','tripod rescue system','stainless steel wire rope','wet or corrosive'],
 h1='French Creek Tripod and 3-Way Rescue Lifeline with 50 Ft Stainless Steel Rope – S50SS-7',
 cur_h1='French Creek S50SS-7 7 Foot Tripod with Rescue Lifeline with 50 Feet Stainless Rope',
 sub='TP7 7 Ft Aluminum Tripod and R50SS 3-Way Rescue Lifeline for Wet or Corrosive Sites',
 cur_sub='French Creek Production S50SS-7',
 intro=['The **French Creek S50SS-7** is the stainless steel version of the S50G-7: a TP7 7 ft aluminum tripod with an R50SS 3-way rescue lifeline carrying 50 ft of 3/16” stainless steel wire rope, for wet or corrosive sites. Like the galvanized model, this tripod rescue system does not include a winch.'],
 bullets=kit_bullets('SS',False,False),
 models=['**S50SS-7:** Stainless steel wire rope (this product)',
  '**S50G-7:** Galvanized steel wire rope',
  '**With a Carry Bag:** R50SS-TP7 (the same tripod and lifeline with a #204 carry bag)',
  '**With a Winch:** S50SS-M7 (adds an MW50SS work winch)',
  '**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches'],
 apps=[('h3','[H2] Where the French Creek S50SS-7 Is Used'),
  ('p','The stainless steel lifeline is chosen for sites where the rope is exposed to water or corrosive conditions. The attendant can bring a worker out of the space without anyone else going in.')]+USES_WET,
 faq=FAQ(('What is the difference between the French Creek S50SS-7 and the S50G-7?','The tripod is the same. The S50SS-7 has the R50SS lifeline with stainless steel wire rope (tensile strength 3,600 lbs) for wet or corrosive sites, and the S50G-7 has the R50G with galvanized steel wire rope (4,200 lbs).'),
  ('What is included?','A TP7 7 ft aluminum tripod and an R50SS 3-way rescue lifeline with 50 ft of stainless steel wire rope, a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('Do I need a winch as well?','The 3-way lifeline raises and lowers the worker on its own. If you want a separate line, the S50SS-M7 adds an MW50SS work winch.')),
 mt='French Creek S50SS-7 Tripod and Stainless Lifeline at Anchortex',
 cur_mt='French Creek S50SS-7 7 Foot Tripod with Rescue Lifeline with 50 Feet Stainless Rope | Anchortex',
 md='French Creek S50SS-7 pairs a TP7 7 ft aluminum tripod with an R50SS 3-way rescue lifeline with 50 ft of stainless steel wire rope for wet or corrosive sites. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek s50ss-7" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). "Tripod rescue system" (S50G-7 primary) is used once in the body only, as support. Written for wet or corrosive sites.'),
  'Source: French Creek has no web page for the S50SS-7. The Tripod Systems flyer lists it as a TP7 tripod and an R50SS rescue unit. Specs are from the S50G-7 page and the R50 tech sheet.',
  'Price: $2,484.69, compare-at $2,615.46 (= worksheet MSRP from customer service). No change.',
  'Images: one small image (191×300). French Creek has no S50SS-7 photo; the S50G-7 photo (600×859) shows the same tripod and lifeline. Use it?'])

# 13 R50G-TP7 -----------------------------------------------------------
add2(key='r50gtp7',tab='R50G-TP7 - French Creek 7-Foot Tripod Rescue Set',
 short='R50G-TP7: French Creek 7-Foot Tripod with 3-Way Rescue Lifeline and Carry Bag',
 handle='french-creek-r50g-tp7-7-foot-tripod-w-rescue-lifeline-bag-w-50-feet-galvanized-steel-rope',
 src=[FCS+'r50g-tp7/'], specs=[R50S,FLY],
 primary='7 foot tripod',
 kw='Primary: 7 foot tripod (10/mo). Ricky\'s note: check the results page, 7 foot tripod also brings up camera tripods; pair it with rescue or confined space in the copy.',
 kwlist=['7 foot tripod','confined space rescue','carry bag','3-way rescue lifeline'],
 h1='French Creek 7-Foot Tripod with 3-Way Rescue Lifeline and Carry Bag – R50G-TP7',
 cur_h1='French Creek R50G-TP7 7 Foot Tripod with Rescue Lifeline & Bag with 50 Feet Galvanized Steel Rope',
 sub='Confined Space Rescue Set: TP7 Aluminum Tripod, R50G 3-Way Lifeline with 50 Ft of Galvanized Steel Rope, and #204 Carry Bag',
 cur_sub='French Creek Production R50G-TP7',
 intro=['The **French Creek R50G-TP7** pairs a TP7 7-foot tripod for confined space rescue with an R50G 3-way rescue lifeline and a #204 carry bag. The lifeline arrests a fall, then lets the attendant raise or lower the worker with 50 ft of 3/16” galvanized steel wire rope.'],
 bullets=kit_bullets('G',False,True),
 models=['**R50G-TP7:** Galvanized steel wire rope (this product)',
  '**R50SS-TP7:** Stainless steel wire rope',
  '**Without the Bag:** S50G-7 (the same tripod and lifeline)',
  '**With a Winch:** S50G-M7 (TP7 tripod, R50G lifeline, and MW50G work winch)',
  '**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches'],
 apps=[('h3','[H2] Where a 7 Foot Tripod Rescue Set Is Used'),
  ('p','The set is ready for non-entry rescue from a vertical confined space: the attendant brings the worker out without anyone else going in.')]+USES_TRIPOD,
 faq=FAQ(('What comes with this 7 foot tripod set?','A TP7 7 ft aluminum tripod, an R50G 3-way rescue lifeline with 50 ft of galvanized steel wire rope, and a #204 carry bag. The lifeline comes with a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('What is the difference between the R50G-TP7 and the S50G-7?','Both have the same TP7 tripod and R50G lifeline. The R50G-TP7 adds the #204 carry bag.'),
  ('What is the weight capacity?','The system has a weight capacity of 350 lbs. The R50G lifeline is rated 130 to 310 lbs under ANSI and 350 lbs under OSHA.')),
 mt='French Creek 7-Foot Tripod Rescue Set - R50G-TP7 at Anchortex',
 cur_mt='French Creek R50G-TP7 7 Foot Tripod with Rescue Lifeline & Bag with 50 Feet Galvanized Steel Rope | Anchortex',
 md='French Creek R50G-TP7 is a 7-foot tripod rescue set with an R50G 3-way lifeline, 50 ft of galvanized steel rope, and a #204 carry bag for confined space entry. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "7 foot tripod" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. Every time, it sits next to "rescue" or "confined space rescue", as Ricky asked.'),
  'Research: the results for "7 foot tripod" mix camera and light-stand tripods (Ulanzi, iFootage, LumiQuest) with confined space tripods (3M DBI-SALA, Honeywell Miller, Gemtor, PIP, Ironwear).',
  'Carry bag: French Creek calls the #204 a "Winch Carry Bag" on its own page and a "Tripod Carry Bag" on the R50G-TP7 page, and our current page says "Hard bottom winch carry bag". French Creek lists only "handle & zipper closure", so the copy says only that. Do you know what the bag is meant to hold?',
  'Standards: French Creek R50G-TP7 page (OSHA 1926.502, 1910.66, ANSI Z359.1-2007) plus ANSI Z359.14-2021 for the lifeline (your answer on the S50G-M7 tab).',
  'Price: $2,375.00, compare-at $2,500.00 (= worksheet MSRP from customer service). No change.',
  'Images: one small image (191×300). French Creek has an R50G-TP7 photo, 600×859 (tripod with the lifeline and the bag). Add it?'])

# 14 R50SS-TP7 ----------------------------------------------------------
add2(key='r50sstp7',tab='R50SS-TP7 - French Creek Tripod Set, Stainless',
 short='R50SS-TP7: French Creek Tripod with Stainless Steel 3-Way Lifeline and Carry Bag',
 handle='french-creek-r50ss-tp7-7-foot-tripod-w-rescue-lifeline-bag-w-50-feet-stainless-steel-rope',
 src=[], src_note='French Creek has no web page for the R50SS-TP7; the Tripod Systems flyer lists it. Galvanized version: [https://fcsafety.com/product/r50g-tp7/](https://fcsafety.com/product/r50g-tp7/)',
 specs=[R50S,FLY],
 primary='french creek r50ss-tp7',
 kw='Primary: french creek r50ss-tp7 (model term, volume not checked). Support only: 7 foot tripod (10/mo, the R50G-TP7 primary). Ricky\'s note: stainless version of the R50G-TP7.',
 kwlist=['french creek r50ss-tp7','7 foot tripod','stainless steel wire rope','carry bag'],
 h1='French Creek Tripod with Stainless Steel 3-Way Rescue Lifeline and Carry Bag – R50SS-TP7',
 cur_h1='French Creek R50SS-TP7 7 Foot Tripod with Rescue Lifeline & Bag with 50 Feet Stainless Steel Rope',
 sub='TP7 Aluminum Tripod, R50SS 3-Way Lifeline with 50 Ft of Stainless Steel Rope, and #204 Carry Bag for Wet or Corrosive Sites',
 cur_sub='French Creek Production R50SS-TP7',
 intro=['The **French Creek R50SS-TP7** is the stainless steel version of the R50G-TP7: a TP7 aluminum tripod, an R50SS 3-way rescue lifeline with 50 ft of 3/16” stainless steel wire rope, and a #204 carry bag. The 7-foot tripod stands over the opening, and the stainless steel lifeline suits wet or corrosive sites.'],
 bullets=kit_bullets('SS',False,True),
 models=['**R50SS-TP7:** Stainless steel wire rope (this product)',
  '**R50G-TP7:** Galvanized steel wire rope',
  '**Without the Bag:** S50SS-7 (the same tripod and lifeline)',
  '**With a Winch:** S50SS-M7 (TP7 tripod, R50SS lifeline, and MW50SS work winch)',
  '**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches'],
 apps=[('h3','[H2] Where the French Creek R50SS-TP7 Is Used'),
  ('p','The stainless steel lifeline is chosen for sites where the rope is exposed to water or corrosive conditions. The attendant can bring a worker out of the space without anyone else going in.')]+USES_WET,
 faq=FAQ(('What is the difference between the French Creek R50SS-TP7 and the R50G-TP7?','The tripod and carry bag are the same. The R50SS-TP7 has the R50SS lifeline with stainless steel wire rope (tensile strength 3,600 lbs) for wet or corrosive sites, and the R50G-TP7 has the R50G with galvanized steel wire rope (4,200 lbs).'),
  ('What is included?','A TP7 7 ft aluminum tripod, an R50SS 3-way rescue lifeline with 50 ft of stainless steel wire rope, and a #204 carry bag. The lifeline comes with a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('What is the weight capacity?','The system has a weight capacity of 350 lbs. The R50SS lifeline is rated 130 to 310 lbs under ANSI and 350 lbs under OSHA.')),
 mt='French Creek R50SS-TP7 Tripod and Stainless Lifeline at Anchortex',
 cur_mt='French Creek R50SS-TP7 7 Foot Tripod with Rescue Lifeline & Bag with 50 Feet Stainless Steel Rope | Anchortex',
 md='French Creek R50SS-TP7 pairs a TP7 aluminum tripod with an R50SS 3-way rescue lifeline with 50 ft of stainless steel wire rope and a #204 carry bag for wet sites. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek r50ss-tp7" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). "7 foot tripod" (R50G-TP7 primary) is used once in the body only, as support.'),
  'Source: French Creek has no web page for the R50SS-TP7. The Tripod Systems flyer lists it as a TP7 tripod, an R50SS rescue unit, and a #204 carry bag. Specs are from the R50G-TP7 page and the R50 tech sheet.',
  'Carry bag: same question as on the R50G-TP7 tab (winch bag or tripod bag). The copy says only "handle and zipper closure".',
  'Price: $2,541.25, compare-at $2,675.00 (= worksheet MSRP from customer service). No change.',
  'Images: one small image (191×300). French Creek has no R50SS-TP7 photo; the R50G-TP7 photo (600×859) shows the same set. Use it?'])

# 15 S50SS-M7 -----------------------------------------------------------
add2(key='s50ssm7',tab='S50SS-M7 - French Creek Rescue System, Stainless',
 short='S50SS-M7: French Creek Confined Space System with Tripod, Stainless 3-Way Lifeline, and Winch',
 handle='french-creek-s50ss-m7-confined-space-rescue-system-w-tripod-rescue-lifeline-winch',
 src=[], src_note='French Creek has no web page for the S50SS-M7; the Tripod Systems flyer lists it. Galvanized version: [https://fcsafety.com/product/s50g-m7/](https://fcsafety.com/product/s50g-m7/)',
 specs=[R50S,MWS,FLY],
 primary='french creek s50ss-m7',
 kw='Primary: french creek s50ss-m7 (model term, volume not checked). Support only: confined space rescue kit (150/mo, the S50G-M7 primary). Ricky\'s note: stainless version of the S50G-M7.',
 kwlist=['french creek s50ss-m7','confined space rescue kit','stainless steel wire rope','work winch'],
 h1='French Creek Confined Space System with Tripod, Stainless 3-Way Lifeline, and Winch – S50SS-M7',
 cur_h1='French Creek S50SS-M7 Confined Space Rescue System with Tripod, Rescue Lifeline & Winch',
 sub='TP7 7-Foot Aluminum Tripod, R50SS 3-Way Rescue Lifeline, and MW50SS Work Winch with Stainless Steel Rope',
 cur_sub='French Creek Production S50SS-M7',
 intro=['The **French Creek S50SS-M7** is the stainless steel version of the S50G-M7: a TP7 7 ft aluminum tripod, an R50SS 3-way rescue lifeline, and an MW50SS work winch, with 50 ft of 3/16” stainless steel wire rope on both lines. It is a complete confined space rescue kit for wet or corrosive sites. The lifeline protects the entrant from a fall and lets the attendant raise or lower them, and the winch adds a dedicated second line for raising and lowering.'],
 bullets=kit_bullets('SS',True,False),
 models=['**S50SS-M7:** Stainless steel wire rope on the lifeline and the winch (this product)',
  '**S50G-M7:** Galvanized steel wire rope on the lifeline and the winch',
  '**Without the Winch:** S50SS-7 (tripod and 3-way lifeline) and R50SS-TP7 (tripod, 3-way lifeline, and carry bag)',
  '**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches'],
 apps=[('h3','[H2] Where the French Creek S50SS-M7 Is Used'),
  ('p','The stainless steel system is chosen for sites where the ropes are exposed to water or corrosive conditions. It is set up for non-entry rescue: the attendant brings the worker out without anyone else going in.')]+USES_WET,
 faq=FAQ(('What is the difference between the French Creek S50SS-M7 and the S50G-M7?','The tripod is the same. The S50SS-M7 has the R50SS lifeline and the MW50SS winch with stainless steel wire rope (tensile strength 3,600 lbs) for wet or corrosive sites. The S50G-M7 has the R50G and MW50G with galvanized steel wire rope (4,200 lbs).'),
  ('What is included?','A TP7 7 ft aluminum tripod, an R50SS 3-way rescue lifeline, and an MW50SS work winch, each line with 50 ft of stainless steel wire rope. The lifeline and winch each come with a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('Why does the system include a winch as well?','The MW50SS gives the tripod a dedicated second line for raising and lowering. French Creek rates the MW winches for 350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.')),
 mt='French Creek S50SS-M7 Stainless Rescue System at Anchortex',
 cur_mt='French Creek S50SS-M7 Confined Space Rescue System with Tripod, Rescue Lifeline & Winch | Anchortex',
 md='French Creek S50SS-M7 has a TP7 aluminum tripod, an R50SS 3-way rescue lifeline, and an MW50SS winch, with 50 ft of stainless steel rope on both lines for wet sites. Shop Anchortex.',
 cur_md=CUR_MD,
 notes=[KWN('Ricky\'s primary "french creek s50ss-m7" is in the first sentence, a heading, an FAQ, the meta title, and the meta description (the H1 ends with the model number). "Confined space rescue kit" (S50G-M7 primary) is used once in the body only, as support.'),
  'Contents: the French Creek Tripod Systems flyer lists the S50SS-M7 as a TP7 tripod, an R50SS rescue unit, and an MW50SS work winch, which matches your note ("SS" means stainless steel for both ropes). Our current page is wrong: the intro says R50G lifeline and MW50G winch, and the winch section says galvanized rope. Fixed.',
  'Source: French Creek has no web page for the S50SS-M7. Specs are from the S50G-M7 page, the R50 and MW50/MW100 tech sheets, and the flyer. Standards as on the S50G-M7 (your answer there: add ANSI Z359.14-2021).',
  'Price: $3,261.20, compare-at $3,432.84 (= worksheet MSRP from customer service). No change.',
  'Images: one image (400×600). French Creek has no S50SS-M7 photo; the S50G-M7 photo (600×858) shows the same system. Use it?'])

def pcontent2(d):
    URL=A+d['handle']
    sp=', '.join(f'[{n}]({u})' for n,u in d['specs'])
    srcs=', '.join(f'[{u}]({u})' for u in d['src']) if d['src'] else d['src_note']
    p=[('h1',d['short']),('p',f"**Product URL:** [{URL}]({URL})"),('p',f"**Manufacturer page:** {srcs}"),
       ('p',f"**{'Spec sheets' if len(d['specs'])>1 else 'Spec sheet'}:** {sp}"),('p','**Keywords (Ricky\'s sheet):** '+d['kw']),
       ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {d['h1']}"),('p',f"**Current H1:** {d['cur_h1']}"),
       ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle:** {d['cur_sub']}"),
       ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    p.append(('p','**Available Models and Options**')); p+=[('b1',x) for x in d['models']]
    p+=d['apps']+d['faq']+FC_SERIES+FC_ABOUT
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}")]
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in d['notes']]
    return p
PAGES2=[(d,pcontent2(d)) for d in P2]

# keyword matching: lower case, no markup; hyphens become spaces EXCEPT inside model numbers (R50SS-TP7, S50G-7 keep the hyphen)
def kn(s):
    s=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('*','').replace('®','').lower()
    s=re.sub(r'(?<=\w)[-–](?=\w)',lambda m:m.group(0),s)
    toks=re.split(r'(\s+)',s); out=[]
    for t in toks:
        parts=re.split(r'[-–]',t)
        if len(parts)>1 and all(re.search(r'\d',x) for x in parts if x): out.append('-'.join(parts))
        else: out.append(' '.join(parts))
    return re.sub(r'\s+',' ',''.join(out))
def kcount(k,s): return len(re.findall(r'(?<![\w-])'+re.escape(kn(k))+r'(?![\w-])',kn(s)))
def visible(d,c):
    body=[t for k,t in c if k!='n1' and not t.startswith(('**Keywords','**Current','**Product URL','**Manufacturer','**Spec','**Collection URL','**Meta','Headings marked'))]
    return ' '.join(strip_links(t) for t in body)+' '+d['mt']+' '+d['md']
def checks2():
    allp=[(d,c,'new') for d,c in PAGES2]+[(d,c,'live') for d,c in OLD_PAGES]
    bad=0
    for d,c,kind in allp:
        e=[]; vis=visible(d,c)
        for kk,pk in PRIMARY.items():
            if kk==d['key']: continue
            n=kcount(pk,vis)
            if SUPPORT.get(d['key'])==pk:
                strong=' '.join([d.get('h1',''),d.get('sub',''),d['mt'],d['md'],' '.join(t for k,t in c if k=='h3')])
                if n!=1 or kcount(pk,strong): e.append(f'SUPPORT {pk!r} x{n}')
            elif n: e.append(f'CANNIBAL {pk!r} x{n}')
        if kind=='live':
            if e: bad+=1; print('LIVE',d['key'],e)
            continue
        s=json.dumps(c,ensure_ascii=False)
        if '—' in s: e.append('EMDASH')
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith('Shop Anchortex.') or not d['mt'].endswith(' at Anchortex'): e.append('ANCHORTEX')
        if not d['md'].startswith('French Creek '): e.append('MD brand first')
        if '–' in d['mt'] or '–' in d['md']: e.append('ENDASH in MT/MD')
        if d['h1'].count('–')!=1 or not d['h1'].startswith('French Creek '): e.append('H1')
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        if re.search(r'\binch',d['md']+d['mt']) or '”' in d['md']+d['mt']: e.append('INCH')
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if '–' in t and not (t.startswith(('**H1:**','**Current')) or re.match(r'\*\*[A-Z0-9][^*]* – [^*]*:\*\*',t)): e.append('ENDASH:'+t[:50])
            if re.search(r'\d"',t) and k!='n1': e.append('STRAIGHTQ:'+t[:50])
            if t.rstrip().endswith('.') and k=='b1': e.append('BULLETDOT:'+t[:40])
            if re.search(r'anchortex\.com/products/',t) and not t.startswith('**Product URL'): e.append('PRODUCTLINK:'+t[:40])
            if re.search(r'\bcorrectional|made in the us',t,re.I) and k!='n1' and 'About French Creek Safety' not in t and 'made in the US or assembled' not in t: e.append('ANDREW-RULE:'+t[:40])
        k=d['primary']
        first=d['intro'][0].split('. ')[0]
        heads=' '.join(t for kk,t in c if kk=='h3'); faq=' '.join(t for _,t in d['faq'])
        pl={'H1':kcount(k,d['h1'])>0,'first':kcount(k,first)>0,'heading':kcount(k,heads)>0,'FAQ':kcount(k,faq)>0,'MT':kcount(k,d['mt'])>0,'MD':kcount(k,d['md'])>0}
        if not((pl['H1'] or pl['first']) and pl['heading'] and pl['FAQ'] and pl['MT'] and pl['MD']): e.append('KW-PLACEMENT')
        if e: bad+=1
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok')
        print('   ',pl,{x:kcount(x,vis) for x in d['kwlist']})
    print('PROBLEMS',bad)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read())
        i=int(sys.argv[2]); tid=sys.argv[3]
        R,txt=build(tid,PAGES2[i][1]); out=os.path.join(HERE,f'req_fc2_{i}.json')
        json.dump(R,open(out,'w'),ensure_ascii=False); print(out,len(R),len(json.dumps(R)))
    else: checks2()
