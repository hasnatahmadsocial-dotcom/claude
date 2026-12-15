# French Creek MERGED pages (Dec 15, 2026), copy doc 1rpiuWlRP7MJxzDmoaxe7POyh5edsXuf8a1cm3gr2vO8.
# Andrew Dec 15: "Good job with the French Creek merger analysis. Let's go ahead with this".
# His HL answers (main FC doc, Merge Research tab, export doc/main_fc_dec15.html):
#   handles: "Change handle and redirect. Recommend new handle where appropriate."
#   specs by variant: "indented bullets like Norix or Cortech" -> nested b2 bullets under the models
#   SKUs: "use one SKU for each of our PDPs -01, etc." -> base = SKU of the kept page + -01..
#   R50-TP7 title "...Tripod Set with 3-Way Rescue Lifeline and Carry Bag"; R50-TP7 + S50-M7: "include the -T option in the body"
# Rules kept from his earlier marks: weights out of the text (no current source), no Made in USA, no correctional lines,
#   capacity "310 per ANSI, 350 per OSHA", ANSI Z359.14-2021 on the lifeline, "work winch", "dedicated second line", About FC Safety = his text.
# "7-foot" before a noun, "7 ft" as a spec value, never 7' (answer to Andrew's question).
# Run: python3 -I pfc3.py                     -> checks
#      python3 -I pfc3.py build <i> <tabId>   -> req_fc3_<i>.json (i = 0..4: MW, R50, S50-7, R50-TP7, S50-M7)
import json,re,sys,os,glob
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'pfc2.py')).read().rsplit('\nif __name__',1)[0])

# live Dec 15 (live3): handle -> product
LIVE={}
for f in glob.glob(os.path.join(HERE,'live3','*.json')):
    p=json.load(open(f))['product']; LIVE[p['handle']]=p
def L(h): return LIVE[h]

# primaries after the merge (the merged-away pages are gone)
PRIMARY3={k:v for k,v in PRIMARY.items() if k not in('mw100g','r50g','r50gtp7','s50g7','s50gm7') and k not in SUPPORT}
PRIMARY3.update({'mw':'confined space winch','r50':'confined space lifeline','s507':'tripod rescue system',
 'r50tp7':'7 foot tripod','s50m7':'confined space rescue kit'})

M=[]
def addm(**k): M.append(k)

STD_KIT='**Standards:** OSHA 1926.502 and 1910.66, ANSI Z359.1-2007, and ANSI Z359.14-2021 (lifeline)'
def kit3(winch,bag):
    if winch: inc='TP7 7-foot aluminum tripod, R50 3-way rescue lifeline, and MW50 work winch'
    elif bag: inc='TP7 7-foot aluminum tripod, R50 3-way rescue lifeline, and #204 carry bag'
    else: inc='TP7 7-foot aluminum tripod and R50 3-way rescue lifeline'
    b=[f'**{"Kit" if winch else "Set" if bag else "System"} Includes:** {inc}',
     '**Tripod:** 7 ft, with telescoping and locking aluminum legs, a safety chain, non-slip rubber safety shoes, and 2 attachment points on the steel head',
     '**Tripod Strength:** Designed to withstand 5,000 lbs of vertical load',
     '**System Weight Capacity:** 350 lbs',
     '**3-Way Rescue Lifeline (R50G or R50SS):** Self-retracting lifeline that arrests a fall and switches to retrieval mode to raise or lower the worker, with a cast aluminum housing, dual internal inertia braking system, and a friction brake that stops the crank from free-wheeling']
    if winch: b.append('**Work Winch (MW50G or MW50SS):** Steel frame and drum, with a friction brake that keeps the winch from free-wheeling under load')
    b.append('**Rope:** 50 ft of 3/16” wire rope on '+('both the lifeline and the winch' if winch else 'the lifeline')+': galvanized steel (tensile strength 4,200 lbs) or stainless steel (tensile strength 3,600 lbs)')
    b.append('**Gear Ratio:** 5.1:1'+(' on the lifeline and the winch' if winch else ''))
    b.append('**Hardware:** '+('The lifeline and the winch each come' if winch else 'The lifeline comes')+' with a mounting bracket for French Creek tripods, a #45 split pulley, and a carabiner')
    if bag: b.append('**Carry Bag:** #204 bag with a handle and zipper closure')
    b.append(f'**User Capacity:** {CAP}')
    b.append(STD_KIT)
    return b

WEIGHT_NOTE=('Weight: French Creek does not publish a weight for {w}, so none is in the text (your rule: leave it out when there is no current source). '
 'The variant shipping weights stay as they are now ({cur}).')
PRICE_NOTE='Prices: unchanged, each variant keeps the price of its current page (your import of 12/9/2026).'
REDIR=('Merge: keep the {kept} page (product ID {pid}) and change its URL handle to {new} with "Create a URL redirect" ticked. '
 'Add the other {n} models as variants. The other {n} pages (listed at the top) then need to be deleted and redirected to the new URL.')

# 1 MW ------------------------------------------------------------------
addm(key='mw',tab='MW Series - French Creek Confined Space Winch',
 short='MW Series: French Creek Confined Space Winch (6 Models, Merged Page)',
 kept='french-creek-mw50g-mw-series-winch-w-50-foot-galvanized-steel-rope',
 handle='french-creek-mw-series-confined-space-winch',
 merged=[('MW50SS','french-creek-mw50ss-mw-series-winch-50-stainless-steel-rope'),('MW50T','french-creek-mw50t-mw-series-winch-50-technora-rope'),
  ('MW100G','french-creek-mw100g-mw-series-winch-w-100-feet-galvanized-steel-rope'),('MW100SS','french-creek-mw100ss-mw-series-winch-w-100-feet-stainless-steel-rope'),
  ('MW100T','french-creek-mw100t-mw-series-winch-w-100-feet-technora-rope')],
 variants=[('MW50G - 50 ft Galvanized','french-creek-mw50g-mw-series-winch-w-50-foot-galvanized-steel-rope'),
  ('MW50SS - 50 ft Stainless Steel','french-creek-mw50ss-mw-series-winch-50-stainless-steel-rope'),
  ('MW50T - 50 ft Technora','french-creek-mw50t-mw-series-winch-50-technora-rope'),
  ('MW100G - 100 ft Galvanized','french-creek-mw100g-mw-series-winch-w-100-feet-galvanized-steel-rope'),
  ('MW100SS - 100 ft Stainless Steel','french-creek-mw100ss-mw-series-winch-w-100-feet-stainless-steel-rope'),
  ('MW100T - 100 ft Technora','french-creek-mw100t-mw-series-winch-w-100-feet-technora-rope')],
 src=[FCS+'mw50g/',FCS+'mw50ss/',FCS+'mw50t/'], specs=[MWS],
 primary='confined space winch',
 kw='Primary: confined space winch (100/mo, KD0; was the MW100G primary). The model terms Ricky gave the other 5 winch pages (french creek mw50g, mw50ss, mw50t, mw100ss, mw100t) are now covered by the model names on this page.',
 kwlist=['confined space winch','work winch','mw50g','mw100t','technora'],
 h1='French Creek MW Series Confined Space Winch with 50 or 100 Ft Rope – MW50 / MW100',
 cur_h1='French Creek MW50G MW Series Winch with 50 Foot Galvanized Steel Rope',
 sub='MW Series Work Winch with a Friction Brake, in 50 Ft or 100 Ft Lengths with Galvanized Steel, Stainless Steel, or Technora® Rope',
 cur_sub='French Creek Production MW50G',
 intro=['The **French Creek MW Series** is a confined space winch that mounts on a French Creek tripod, davit, or quadpod and gives the crew a dedicated line for raising and lowering a worker or materials. It comes in 6 models: 50 ft or 100 ft of 3/16” rope, in galvanized steel, stainless steel, or braided Technora® synthetic rope.',
  'A friction brake keeps the winch from free-wheeling under load. The MW series has a plated steel housing and gears and a 5.1:1 gear ratio, and each winch comes with a mounting bracket, a #45 split pulley, a carabiner, and a swivel snap hook.'],
 bullets=['**Rope Length:** 50 ft (MW50 models) or 100 ft (MW100 models)',
  '**Rope Type:** 3/16” galvanized steel wire rope, stainless steel wire rope, or braided Technora® synthetic rope (tensile strength by model below)',
  '**Brake:** Friction brake that keeps the winch from free-wheeling under load',
  '**Housing and Gears:** Plated steel housing, drive gear, and non-drive gear',
  '**Gear Ratio:** 5.1:1',
  '**Capacity:** 350 lbs personnel or 500 lbs materials under OSHA, 130 to 310 lbs under ANSI',
  '**Snap Hook:** Swivel snap hook, plated alloy steel, ¾” gate, 3,600 lb gate strength, 5,000 lb minimum tensile strength',
  '**Carabiner:** Plated alloy steel, 1” gate, 3,600 lb gate strength, 5,000 lb minimum tensile strength',
  '**Split Pulley:** #45 split pulley with a 2⅜” aluminum sheave and a stainless steel axle',
  '**Mounting:** Bracket fits French Creek tripods, davit systems, and quadpods',
  '**Standards:** OSHA 1926.502 and 1910.66, ANSI Z359.1'],
 models=[('b1','**50 ft Models:**'),
  ('b2','**MW50G – Galvanized:** 50 ft of galvanized steel wire rope, tensile strength 4,200 lbs'),
  ('b2','**MW50SS – Stainless Steel:** 50 ft of stainless steel wire rope, tensile strength 3,600 lbs'),
  ('b2','**MW50T – Technora®:** 50 ft of braided Technora® synthetic rope, tensile strength 5,600 lbs'),
  ('b1','**100 ft Models:**'),
  ('b2','**MW100G – Galvanized:** 100 ft of galvanized steel wire rope, tensile strength 4,200 lbs'),
  ('b2','**MW100SS – Stainless Steel:** 100 ft of stainless steel wire rope, tensile strength 3,600 lbs'),
  ('b2','**MW100T – Technora®:** 100 ft of braided Technora® synthetic rope, tensile strength 5,600 lbs'),
  ('b1','**Kits with a Winch:** The S50-M7 kits pair an MW50G or MW50SS with a TP7 tripod and an R50 3-way rescue lifeline')],
 apps=[('h3','[H2] Confined Space Winch Applications'),
  ('p','A winch on a tripod gives the attendant a dedicated line for raising and lowering. The 100 ft models suit deeper vertical spaces.')]+USES_WINCH,
 faq=FAQ(('What is a confined space winch used for?','It mounts on a tripod, davit, or quadpod over the opening and raises and lowers a worker or materials with a hand crank. On a French Creek tripod it is often used next to an R50 3-way rescue lifeline, as a dedicated second line.'),
  ('What is the capacity of the MW series winch?','350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI. All 6 models have the same rating.'),
  ('Should I choose 50 ft or 100 ft of rope?','Choose by the depth of the space. The MW50 models carry 50 ft of rope, and the MW100 models carry 100 ft for deeper entries.'),
  ('Which rope type should I choose?','Galvanized steel wire rope is the standard choice. Stainless steel suits wet or corrosive sites, and Technora® synthetic rope has the highest tensile strength of the three, 5,600 lbs.')),
 mt='French Creek MW Series Confined Space Winch at Anchortex',
 cur_mt='French Creek MW50G MW Series Winch with 50 Foot Galvanized Steel Rope | Anchortex',
 md='French Creek MW Series is a confined space winch with a friction brake, in 50 or 100 ft lengths with galvanized steel, stainless steel, or Technora rope. Shop Anchortex.',
 cur_md=CUR_MD,
 extra=[KWN('Ricky\'s primary "confined space winch" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. It was the MW100G primary; now that the 6 winches share one page, it is used here only.'),
  WEIGHT_NOTE.format(w='the MW winches',cur='37 lbs on 5 pages, 6 lbs on the MW100SS')+' My Merge Research note gave 20 lbs (50 ft) and 30 lbs (100 ft); I checked again, and those numbers come from retailers, not from French Creek, so I did not use them.',
  'Standards: the MW50/MW100 tech sheet lists ANSI Z359.1 and OSHA 1926.502, 1910.66 for all 6 models, so I used that (the MW50G web page says ANSI Z359.1-2007).',
  'Prices: the MW100 winches are still priced lower than the MW50 winches (worksheet has no MW100 MSRP), as noted on the MW100 tabs.',
  'Images: the kept page has one small image (200×300). Add the French Creek MW50G, MW50SS, and MW50T photos (600×554 each; your "yes" on those tabs). French Creek has no MW100 photo.'])

# 2 R50 -----------------------------------------------------------------
addm(key='r50',tab='R50 Series - French Creek 3-Way Rescue Lifeline',
 short='R50 Series: French Creek 3-Way Rescue Lifeline (3 Models, Merged Page)',
 kept='french-creek-r50g-r50-series-lifeline-w-50-feet-galvanized-steel-rope',
 handle='french-creek-r50-series-3-way-rescue-lifeline',
 merged=[('R50SS','french-creek-r50ss-r50-series-lifeline-w-50-feet-stainless-steel-rope'),('R50T','french-creek-r50t-r50-series-lifeline-w-50-feet-technora-rope')],
 variants=[('R50G - Galvanized','french-creek-r50g-r50-series-lifeline-w-50-feet-galvanized-steel-rope'),
  ('R50SS - Stainless Steel','french-creek-r50ss-r50-series-lifeline-w-50-feet-stainless-steel-rope'),
  ('R50T - Technora','french-creek-r50t-r50-series-lifeline-w-50-feet-technora-rope')],
 src=[FCS+'self-retracting-lifelines-r50g/',FCS+'self-retracting-lifeline-r50ss/',FCS+'self-retracting-lifelines-r50t/'], specs=[R50S],
 primary='confined space lifeline',
 kw='Primary: confined space lifeline (20/mo, KD0). Secondary: rescue lifeline (10). Ricky\'s note: R50G was the top Shopping product ($3,189, Aug-Nov). The model terms for the R50SS and R50T pages are now covered by the model names on this page.',
 kwlist=['confined space lifeline','rescue lifeline','self-retracting lifeline','3-way','technora'],
 h1='French Creek R50 Series 3-Way Confined Space Lifeline – R50G / R50SS / R50T',
 cur_h1='French Creek R50G R50 Series Lifeline with 50 Feet Galvanized Steel Rope',
 sub='Self-Retracting Rescue Lifeline with 50 Ft of Galvanized Steel, Stainless Steel, or Technora® Rope That Arrests a Fall, Then Raises or Lowers the Worker',
 cur_sub='French Creek Production R50G',
 intro=['The **French Creek R50 Series** is a 3-way confined space lifeline: a self-retracting lifeline that arrests a fall, then switches to retrieval mode so the attendant can raise or lower the worker to safety. It mounts on a French Creek tripod, davit, or quadpod and carries 50 ft of 3/16” rope, in galvanized steel wire rope (R50G), stainless steel wire rope (R50SS), or braided Technora® synthetic rope (R50T).',
  'If the worker slips or falls, the dual internal inertia braking system locks the line, and the maximum fall arrest force is 900 lbs. A friction brake keeps the crank handle from free-wheeling under load, and the load indicating swivel snap hook shows when the unit has arrested a fall. The lightweight cast aluminum housing has a steel mounting bracket, and a #45 split pulley and carabiner are included.'],
 bullets=['**Function:** 3-way device for fall arrest, raising, and lowering (rescue and retrieval)',
  '**Lifeline:** 50 ft of 3/16” galvanized steel wire rope, stainless steel wire rope, or braided Technora® synthetic rope (tensile strength by model below)',
  '**Housing:** Cast aluminum, with an aluminum rope drum',
  '**Internal Parts:** Bronze brake pawls and a stainless steel main spring and fasteners',
  '**Braking:** Dual internal inertia braking system, internal energy absorption system, and a friction brake on the crank',
  '**Maximum Fall Arrest Force:** 900 lbs',
  '**Gear Ratio:** 5.1:1',
  f'**Capacity:** {CAP}',
  '**Snap Hook:** Load indicating, self-locking swivel snap hook with a visual impact indicator (alloy steel, ¾” gate)',
  '**Carabiner:** Alloy steel, 1” gate, 3,600 lb gate strength, 5,000 lb minimum tensile strength',
  '**Includes:** Steel mounting bracket for French Creek tripods, davits, and quadpods, a #45 split pulley, and a carabiner',
  '**Standards:** ANSI Z359.14-2021, OSHA 1926.502 and 1910.66'],
 models=[('b1','**Models:**'),
  ('b2','**R50G – Galvanized:** 50 ft of galvanized steel wire rope, tensile strength 4,200 lbs'),
  ('b2','**R50SS – Stainless Steel:** 50 ft of stainless steel wire rope, tensile strength 3,600 lbs, for wet or corrosive sites'),
  ('b2','**R50T – Technora®:** 50 ft of braided Technora® synthetic rope, tensile strength 5,600 lbs'),
  ('b1','**Tripod Systems:** The S50-7, R50-TP7, and S50-M7 tripod systems come with the R50G or the R50SS')],
 apps=[('h3','[H2] Confined Space Lifeline Applications'),
  ('p','A 3-way lifeline is the main safety line for a worker going into a vertical confined space, and the line the attendant uses to bring them out. The stainless steel R50SS is chosen where the rope is exposed to water or corrosive conditions.'),
  ('p','Typical uses include:'),
  ('b1','**Manholes and sewers:** Entries by water, sewer, and public works crews'),
  ('b1','**Tanks and vessels:** Cleaning, inspection, and repair'),
  ('b1','**Utility vaults:** Electrical, gas, and telecom vaults'),
  ('b1','**Silos, pits, and shafts:** Industrial plants and construction sites'),
  ('b1','**Rescue teams:** Non-entry rescue and retrieval'),
  EXPLORE],
 faq=FAQ(('What does 3-way mean on a confined space lifeline?','The R50 does three jobs. It works as a self-retracting lifeline that arrests a fall, it raises a worker, and it lowers a worker. After a fall, the attendant switches it to retrieval mode and uses the crank.'),
  ('What is the weight capacity of the R50 Series?',CAPQ),
  ('Which rope should I choose?','Galvanized steel wire rope (R50G) is used in the standard French Creek tripod systems. Stainless steel (R50SS) suits wet or corrosive sites, and Technora® synthetic rope (R50T) has the highest tensile strength of the three, 5,600 lbs.'),
  ('What does the rescue lifeline mount on?','Its steel bracket fits French Creek tripods, davit systems, and quadpods. At Anchortex it pairs with the French Creek TP7 and TP9 aluminum tripods.')),
 mt='French Creek R50 3-Way Confined Space Lifeline at Anchortex',
 cur_mt='French Creek R50G R50 Series Lifeline with 50 Feet Galvanized Steel Rope | Anchortex',
 md='French Creek R50 Series is a 3-way confined space lifeline with 50 ft of galvanized steel, stainless steel, or Technora rope. It arrests a fall, then raises or lowers the worker. Shop Anchortex.',
 cur_md=CUR_MD,
 extra=[KWN('Ricky\'s primary "confined space lifeline" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. The secondary "rescue lifeline" is in the subtitle and an FAQ.'),
  'Capacity: 130 to 310 lbs under ANSI and 350 lbs under OSHA (your answer and the R50 tech sheet). The French Creek R50T page says 310 lbs under OSHA; the tech sheet covers all 3 models, so I used it.',
  'Left out: "Class 1 SRL" (only on the R50T web page) and "Maximum fall dist. 545 inches" (unclear what it measures).',
  WEIGHT_NOTE.format(w='the R50 lifelines',cur='37 lbs placeholder on all 3 pages'),
  'R50T in the tripod systems: French Creek lists the systems with the R50G or R50SS only, so the Tripod Systems bullet names those two. The R50-TP7 and S50-M7 pages mention a Technora® version, as you asked.',
  'Images: the kept R50G page has 3 images. The French Creek R50SS and R50T photos are 408×900, below the 500×500 minimum, so I have no photo to add (your answer: "Add or replace if the new photo is better").'])

# 3 S50-7 ---------------------------------------------------------------
addm(key='s507',tab='S50-7 - French Creek Tripod Rescue System',
 short='S50-7: French Creek Tripod Rescue System (2 Models, Merged Page)',
 kept='french-creek-s50g-7-7-foot-tripod-w-rescue-lifeline-w-50-feet-galvanized-rope',
 handle='french-creek-s50-7-tripod-rescue-system',
 merged=[('S50SS-7','french-creek-s50ss-7-7-foot-tripod-w-rescue-lifeline-w-50-feet-stainless-rope')],
 variants=[('S50G-7 - Galvanized','french-creek-s50g-7-7-foot-tripod-w-rescue-lifeline-w-50-feet-galvanized-rope'),
  ('S50SS-7 - Stainless Steel','french-creek-s50ss-7-7-foot-tripod-w-rescue-lifeline-w-50-feet-stainless-rope')],
 src=[FCS+'s50g-7/'], specs=[R50S,FLY],
 primary='tripod rescue system',
 kw='Primary: tripod rescue system (70/mo, KD0). Ricky\'s note: tripod plus rescue lifeline, no winch. The model term for the S50SS-7 page is now covered by the model names on this page.',
 kwlist=['tripod rescue system','3-way rescue lifeline','stainless steel wire rope','no winch'],
 h1='French Creek S50-7 Tripod Rescue System with Aluminum Tripod and 3-Way Lifeline – S50G-7 / S50SS-7',
 cur_h1='French Creek S50G-7 7 Foot Tripod with Rescue Lifeline with 50 Feet Galvanized Rope',
 sub='TP7 7-Foot Aluminum Tripod and R50 3-Way Rescue Lifeline with 50 Ft of Galvanized or Stainless Steel Wire Rope',
 cur_sub='French Creek Production S50G-7',
 intro=['The **French Creek S50-7** is a tripod rescue system that pairs a TP7 7-foot aluminum tripod with an R50 3-way rescue lifeline. The lifeline protects the entrant from a fall and lets the attendant raise or lower them, using 50 ft of 3/16” wire rope: galvanized steel on the S50G-7, or stainless steel on the S50SS-7 for wet or corrosive sites. It does not include a winch.'],
 bullets=kit3(False,False),
 models=[('b1','**Models:**'),
  ('b2','**S50G-7 – Galvanized:** TP7 tripod and R50G lifeline with 50 ft of galvanized steel wire rope, tensile strength 4,200 lbs'),
  ('b2','**S50SS-7 – Stainless Steel:** TP7 tripod and R50SS lifeline with 50 ft of stainless steel wire rope, tensile strength 3,600 lbs'),
  ('b1','**With a Carry Bag:** R50-TP7 (the same tripod and lifeline with a #204 carry bag)'),
  ('b1','**With a Winch:** S50-M7 (adds an MW50 work winch)'),
  ('b1','**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches')],
 apps=[('h3','[H2] Tripod Rescue System Applications'),
  ('p','A tripod and a 3-way lifeline are the basic setup for non-entry rescue from a vertical confined space: the attendant brings the worker out without anyone else going in.')]+USES_TRIPOD,
 faq=FAQ(('What is included in this tripod rescue system?','A TP7 7-foot aluminum tripod and an R50 3-way rescue lifeline with 50 ft of wire rope, a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('What is the difference between the S50G-7 and the S50SS-7?','The tripod is the same. The S50G-7 has the R50G lifeline with galvanized steel wire rope (tensile strength 4,200 lbs), and the S50SS-7 has the R50SS with stainless steel wire rope (3,600 lbs) for wet or corrosive sites.'),
  ('What is the difference between the S50-7 and the R50-TP7?','Both have the same TP7 tripod and R50 lifeline. The R50-TP7 adds a #204 carry bag.'),
  ('Do I need a winch as well?','The 3-way lifeline raises and lowers the worker on its own. If you want a dedicated second line for raising and lowering, the S50-M7 adds an MW50 work winch.')),
 mt='French Creek S50-7 Tripod Rescue System at Anchortex',
 cur_mt='French Creek S50G-7 7 Foot Tripod with Rescue Lifeline with 50 Feet Galvanized Rope | Anchortex',
 md='French Creek S50-7 is a tripod rescue system with a TP7 7-foot aluminum tripod and an R50 3-way rescue lifeline with 50 ft of galvanized or stainless steel wire rope. Shop Anchortex.',
 cur_md=CUR_MD,
 extra=[KWN('Ricky\'s primary "tripod rescue system" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. "7 foot tripod" is the R50-TP7 primary, so this page says "7-foot aluminum tripod" instead.'),
  'Source: French Creek has a web page for the S50G-7 only. The Tripod Systems flyer lists the S50SS-7 as a TP7 tripod and an R50SS rescue unit.',
  WEIGHT_NOTE.format(w='the tripod systems',cur='37 lbs placeholder on both pages'),
  'Images: the kept page has one small image (191×300). Add the French Creek S50G-7 photo (600×859, your "yes" on the S50G-7 tab).'])

# 4 R50-TP7 -------------------------------------------------------------
addm(key='r50tp7',tab='R50-TP7 - French Creek 7-Foot Tripod Rescue Set',
 short='R50-TP7: French Creek 7-Foot Tripod Set with 3-Way Rescue Lifeline and Carry Bag (2 Models, Merged Page)',
 kept='french-creek-r50g-tp7-7-foot-tripod-w-rescue-lifeline-bag-w-50-feet-galvanized-steel-rope',
 handle='french-creek-r50-tp7-tripod-set-with-rescue-lifeline-and-bag',
 merged=[('R50SS-TP7','french-creek-r50ss-tp7-7-foot-tripod-w-rescue-lifeline-bag-w-50-feet-stainless-steel-rope')],
 variants=[('R50G-TP7 - Galvanized','french-creek-r50g-tp7-7-foot-tripod-w-rescue-lifeline-bag-w-50-feet-galvanized-steel-rope'),
  ('R50SS-TP7 - Stainless Steel','french-creek-r50ss-tp7-7-foot-tripod-w-rescue-lifeline-bag-w-50-feet-stainless-steel-rope')],
 src=[FCS+'r50g-tp7/'], specs=[R50S,FLY],
 primary='7 foot tripod',
 kw='Primary: 7 foot tripod (10/mo). Ricky\'s note: check the results page, 7 foot tripod also brings up camera tripods; pair it with rescue or confined space in the copy. The model term for the R50SS-TP7 page is now covered by the model names on this page.',
 kwlist=['7 foot tripod','confined space rescue','carry bag','3-way rescue lifeline','technora'],
 h1='French Creek R50-TP7 7-Foot Tripod Set with 3-Way Rescue Lifeline and Carry Bag – R50G-TP7 / R50SS-TP7',
 cur_h1='French Creek R50G-TP7 7 Foot Tripod with Rescue Lifeline & Bag with 50 Feet Galvanized Steel Rope',
 sub='Confined Space Rescue Set: TP7 Aluminum Tripod, R50 3-Way Lifeline with 50 Ft of Galvanized or Stainless Steel Rope, and #204 Carry Bag',
 cur_sub='French Creek Production R50G-TP7',
 intro=['The **French Creek R50-TP7** pairs a TP7 7-foot tripod for confined space rescue with an R50 3-way rescue lifeline and a #204 carry bag. The lifeline arrests a fall, then lets the attendant raise or lower the worker with 50 ft of 3/16” wire rope: galvanized steel on the R50G-TP7, or stainless steel on the R50SS-TP7 for wet or corrosive sites.'],
 bullets=kit3(False,True),
 models=[('b1','**Models:**'),
  ('b2','**R50G-TP7 – Galvanized:** TP7 tripod, R50G lifeline with 50 ft of galvanized steel wire rope (tensile strength 4,200 lbs), and #204 carry bag'),
  ('b2','**R50SS-TP7 – Stainless Steel:** TP7 tripod, R50SS lifeline with 50 ft of stainless steel wire rope (tensile strength 3,600 lbs), and #204 carry bag'),
  ('b1','**Technora® Option:** The set can also be built with the R50T lifeline, which has 50 ft of braided Technora® synthetic rope (tensile strength 5,600 lbs). Contact Anchortex for pricing'),
  ('b1','**Without the Bag:** S50-7 (the same tripod and lifeline)'),
  ('b1','**With a Winch:** S50-M7 (TP7 tripod, R50 lifeline, and MW50 work winch)'),
  ('b1','**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches')],
 apps=[('h3','[H2] 7-Foot Tripod Rescue Set Applications'),
  ('p','The set is ready for non-entry rescue from a vertical confined space: the attendant brings the worker out without anyone else going in.')]+USES_TRIPOD,
 faq=FAQ(('What comes with this 7-foot tripod set?','A TP7 7-foot aluminum tripod, an R50 3-way rescue lifeline with 50 ft of wire rope, and a #204 carry bag. The lifeline comes with a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('What is the difference between the R50G-TP7 and the R50SS-TP7?','The tripod and carry bag are the same. The R50G-TP7 has the R50G lifeline with galvanized steel wire rope (tensile strength 4,200 lbs), and the R50SS-TP7 has the R50SS with stainless steel wire rope (3,600 lbs) for wet or corrosive sites.'),
  ('What is the difference between the R50-TP7 and the S50-7?','Both have the same TP7 tripod and R50 lifeline. The R50-TP7 adds the #204 carry bag.'),
  ('What is the weight capacity?','The system has a weight capacity of 350 lbs. The R50 lifeline is rated 130 to 310 lbs under ANSI and 350 lbs under OSHA.')),
 mt='French Creek R50-TP7 7-Foot Tripod Rescue Set at Anchortex',
 cur_mt='French Creek R50G-TP7 7 Foot Tripod with Rescue Lifeline & Bag with 50 Feet Galvanized Steel Rope | Anchortex',
 md='French Creek R50-TP7 is a 7-foot tripod rescue set with an R50 3-way lifeline, 50 ft of galvanized or stainless steel rope, and a #204 carry bag for confined space entry. Shop Anchortex.',
 cur_md=CUR_MD,
 extra=[KWN('Ricky\'s primary "7 foot tripod" (written "7-foot tripod") is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. Every time, it sits next to "rescue" or "confined space rescue", as Ricky asked.'),
  'Title: your wording, "French Creek R50-TP7 7-Foot Tripod Set with 3-Way Rescue Lifeline and Carry Bag", with the two model numbers at the end.',
  'Technora® option: added as a bullet under Available Models, as you asked ("Include the -T option in the body"). French Creek has no part number for this set, so none is given, and there is no variant until you have the cost.',
  'Carry bag: French Creek calls the #204 a "Winch Carry Bag" on its own page and a "Tripod Carry Bag" on the R50G-TP7 page. The copy says only "handle and zipper closure".',
  'Source: French Creek has a web page for the R50G-TP7 only. The Tripod Systems flyer lists the R50SS-TP7 as a TP7 tripod, an R50SS rescue unit, and a #204 carry bag.',
  WEIGHT_NOTE.format(w='the tripod sets',cur='37 lbs placeholder on both pages'),
  'Images: the kept page has one small image (191×300). French Creek has an R50G-TP7 photo, 600×859 (tripod with the lifeline and the bag). Add it?'])

# 5 S50-M7 --------------------------------------------------------------
addm(key='s50m7',tab='S50-M7 - French Creek Confined Space Rescue Kit',
 short='S50-M7: French Creek Confined Space Rescue Kit with Tripod, 3-Way Lifeline, and Winch (2 Models, Merged Page)',
 kept='french-creek-s50g-m7-confined-space-rescue-system-w-tripod-rescue-lifeline-winch',
 handle='french-creek-s50-m7-confined-space-rescue-kit',
 merged=[('S50SS-M7','french-creek-s50ss-m7-confined-space-rescue-system-w-tripod-rescue-lifeline-winch')],
 variants=[('S50G-M7 - Galvanized','french-creek-s50g-m7-confined-space-rescue-system-w-tripod-rescue-lifeline-winch'),
  ('S50SS-M7 - Stainless Steel','french-creek-s50ss-m7-confined-space-rescue-system-w-tripod-rescue-lifeline-winch')],
 src=[FCS+'s50g-m7/'], specs=[R50S,MWS,FLY],
 primary='confined space rescue kit',
 kw='Primary: confined space rescue kit (150/mo, KD0). Secondary: confined space rescue system (50). Ricky\'s note: complete kit (tripod, lifeline, winch); second biggest Shopping product ($2,778, Aug-Nov). The model term for the S50SS-M7 page is now covered by the model names on this page.',
 kwlist=['confined space rescue kit','confined space rescue system','3-way rescue lifeline','work winch','technora'],
 h1='French Creek S50-M7 Confined Space Rescue Kit with Tripod, 3-Way Lifeline, and Winch – S50G-M7 / S50SS-M7',
 cur_h1='French Creek S50G-M7 Confined Space Rescue System with Tripod, Rescue Lifeline & Winch',
 sub='Complete Confined Space Rescue System: TP7 7-Foot Aluminum Tripod, R50 3-Way Rescue Lifeline, and MW50 Work Winch with Galvanized or Stainless Steel Rope',
 cur_sub='French Creek Production S50G-M7',
 intro=['The **French Creek S50-M7** is a confined space rescue kit that combines a TP7 7-foot aluminum tripod, an R50 3-way rescue lifeline, and an MW50 work winch. The lifeline protects the entrant from a fall and lets the attendant raise or lower them, and the winch adds a dedicated second line for raising and lowering. Both lines use 50 ft of 3/16” wire rope: galvanized steel on the S50G-M7, or stainless steel on the S50SS-M7 for wet or corrosive sites.'],
 bullets=kit3(True,False),
 models=[('b1','**Models:**'),
  ('b2','**S50G-M7 – Galvanized:** TP7 tripod, R50G lifeline, and MW50G winch, with galvanized steel wire rope on both lines (tensile strength 4,200 lbs)'),
  ('b2','**S50SS-M7 – Stainless Steel:** TP7 tripod, R50SS lifeline, and MW50SS winch, with stainless steel wire rope on both lines (tensile strength 3,600 lbs)'),
  ('b1','**Technora® Option:** The kit can also be built with the R50T lifeline and the MW50T winch, which have 50 ft of braided Technora® synthetic rope (tensile strength 5,600 lbs). Contact Anchortex for pricing'),
  ('b1','**Without the Winch:** S50-7 (tripod and 3-way lifeline) and R50-TP7 (tripod, 3-way lifeline, and carry bag)'),
  ('b1','**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches')],
 apps=[('h3','[H2] Confined Space Rescue Kit Applications'),
  ('p','A tripod kit like the S50-M7 is set up for non-entry rescue: if a worker is hurt or overcome inside a vertical space, the attendant brings them out without anyone else going in.'),
  ('p','Typical uses include:'),
  ('b1','**Water, sewer, and utility crews:** Manhole and vault entries'),
  ('b1','**Industrial maintenance:** Tank, pit, and silo entries'),
  ('b1','**Construction:** Shafts and below-grade structures'),
  ('b1','**Fire departments and rescue teams:** A ready-to-use rescue setup for vertical confined spaces'),
  EXPLORE],
 faq=FAQ(('What is included in this confined space rescue kit?','A TP7 7-foot aluminum tripod, an R50 3-way rescue lifeline, and an MW50 work winch, each line with 50 ft of wire rope. The lifeline and winch each come with a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('What does the 3-way lifeline do?','It works as a self-retracting lifeline while the worker moves, locks to arrest a fall, and can then be switched to retrieval mode so the attendant raises or lowers the worker with the crank.'),
  ('Why does the kit include a winch as well?','The MW50 gives the tripod a dedicated second line for raising and lowering. French Creek rates the MW winches for 350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.'),
  ('What is the difference between the S50G-M7 and the S50SS-M7?','The tripod is the same. The S50G-M7 has the R50G lifeline and the MW50G winch with galvanized steel wire rope (tensile strength 4,200 lbs). The S50SS-M7 has the R50SS and the MW50SS with stainless steel wire rope (3,600 lbs) for wet or corrosive sites.')),
 mt='French Creek S50-M7 Confined Space Rescue Kit at Anchortex',
 cur_mt='French Creek S50G-M7 Confined Space Rescue System with Tripod, Rescue Lifeline & Winch | Anchortex',
 md='French Creek S50-M7 is a confined space rescue kit with a TP7 aluminum tripod, an R50 3-way rescue lifeline, and an MW50 winch, with galvanized or stainless steel rope. Shop Anchortex.',
 cur_md=CUR_MD,
 extra=[KWN('Ricky\'s primary "confined space rescue kit" is in the H1, the first sentence, a heading, an FAQ, the meta title, and the meta description. The secondary "confined space rescue system" is in the subtitle.'),
  'Rope: "G" means galvanized for both ropes and "SS" means stainless steel for both ropes (your answer). The French Creek Tripod Systems flyer lists the S50SS-M7 with an R50SS and an MW50SS. The current S50SS-M7 page says R50G and MW50G; fixed here.',
  'Technora® option: added as a bullet under Available Models, as you asked ("Same - include the -T option in the body"). French Creek has no part number for this kit, so none is given, and there is no variant until you have the cost.',
  'Source: French Creek has a web page for the S50G-M7 only. Specs are from that page, the R50 and MW50/MW100 tech sheets, and the flyer.',
  WEIGHT_NOTE.format(w='the kits',cur='37 lbs placeholder on both pages'),
  'Images: the kept page has 3 images (your answer on the S50G-M7 tab: more photos "yes"). French Creek has no other S50-M7 photo.'])

def variant_note(d):
    base=L(d['kept'])['variants'][0]['sku']
    parts=[]
    for i,(name,h) in enumerate(d['variants'],1):
        v=L(h)['variants'][0]
        parts.append(f'{name}: SKU {base}-{i:02d} (now {v["sku"]}), ${float(v["price"]):,.2f} / compare-at ${float(v["compare_at_price"]):,.2f}')
    return 'Variants (option "Model"), one SKU per page with -01, -02 as you asked: '+'; '.join(parts)+'. Prices are the current prices of each page (your import of 12/9/2026).'

def pcontent3(d):
    keptURL=A+d['kept']; newURL=A+d['handle']; pid=L(d['kept'])['id']
    sp=', '.join(f'[{n}]({u})' for n,u in d['specs'])
    srcs=', '.join(f'[{u}]({u})' for u in d['src'])
    p=[('h1',d['short']),
       ('p',f"**Page kept:** [{keptURL}]({keptURL})"),
       ('p',f"**New URL (proposed):** {newURL}"),
       ('p',f"**Pages merged into this one ({len(d['merged'])}):**")]
    p+=[('b1',f"**{m}:** [{A+h}]({A+h})") for m,h in d['merged']]
    p+=[('p',f"**{'Manufacturer pages' if len(d['src'])>1 else 'Manufacturer page'}:** {srcs}"),
       ('p',f"**{'Spec sheets' if len(d['specs'])>1 else 'Spec sheet'}:** {sp}"),('p','**Keywords (Ricky\'s sheet):** '+d['kw']),
       ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {d['h1']}"),('p',f"**Current H1 (kept page):** {d['cur_h1']}"),
       ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle (kept page):** {d['cur_sub']}"),
       ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    p.append(('p','**Available Models and Options**')); p+=d['models']
    p+=d['apps']+d['faq']+FC_SERIES+FC_ABOUT
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title (kept page):** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}")]
    kept=d['variants'][0][0].split(' - ')[0]
    if len(d['merged'])==1:
        m=d['merged'][0][0]
        red=(f'Merge: keep the {kept} page (product ID {pid}) and change its URL handle to {d["handle"]} with "Create a URL redirect" ticked. '
             f'Add the {m} as a second variant. The {m} page (listed at the top) then needs to be deleted and redirected to the new URL.')
    else: red=REDIR.format(kept=kept,pid=pid,new=d['handle'],n=len(d['merged']))
    notes=[red,variant_note(d)]+d['extra']
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in notes]
    return p
PAGES3=[(d,pcontent3(d)) for d in M]

def checks3():
    allv=[]
    for d,c in PAGES3:
        s=json.dumps(c,ensure_ascii=False); e=[]
        if '—' in s: e.append('EMDASH')
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith('Shop Anchortex.') or not d['mt'].endswith(' at Anchortex'): e.append('ANCHORTEX')
        if not d['md'].startswith('French Creek '): e.append('MD brand first')
        if d['h1'].count('–')!=1 or not d['h1'].startswith('French Creek '): e.append('H1')
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        if re.search(r'\binch',d['md']+d['mt']): e.append('INCH')
        if re.search(r"\d['’′]",s): e.append("FEET-MARK")
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if '–' in t and not (t.startswith(('**H1:**','**Current','**Meta title')) or re.match(r'\*\*[A-Z0-9][^*]* – [^*]*:\*\*',t)): e.append('ENDASH:'+t[:50])
            if re.search(r'\d"',t) and k!='n1': e.append('STRAIGHTQ:'+t[:50])
            if t.rstrip().endswith('.') and k in('b1','b2'): e.append('BULLETDOT:'+t[:40])
            if k!='n1' and re.search(r'anchortex\.com/products/',t) and not t.startswith(('**Page kept','**New URL')) and not re.match(r'\*\*[A-Z0-9-]+:\*\* \[https://www\.anchortex\.com/products/',t): e.append('PRODUCTLINK:'+t[:40])
            if re.search(r'(?i)correctional|made in the us|\bweighs?\b|\bwt\.',t) and k!='n1' and (k,t) not in FC_ABOUT: e.append('ANDREW-RULE:'+t[:50])
            if (re.search(r'\b7 ft (aluminum|tripod)',t) or re.search(r'\b7 foot\b',t)) and k!='n1' and not t.startswith('**Keywords'): e.append('7FT-RULE:'+t[:50])
        body=[t for k,t in c if k!='n1' and not t.startswith(('**Keywords','**Current','**Page kept','**New URL','**Pages merged','**Manufacturer','**Spec','**Meta','Headings marked')) and not re.match(r'\*\*[A-Z0-9-]+:\*\* \[https',t)]
        vis=norm(' '.join(strip_links(t) for t in body)+' '+d['mt']+' '+d['md'])
        k=d['primary']; heads=norm(' '.join(t for kk,t in c if kk=='h3'))
        first=norm(d['intro'][0]).split('. ')[0]; faq=norm(' '.join(t for _,t in d['faq']))
        pl={'H1':k in norm(d['h1']),'first':k in first,'heading':k in heads,'FAQ':k in faq,'MT':k in norm(d['mt']),'MD':k in norm(d['md']),'sub':k in norm(d['sub'])}
        if not((pl['H1'] or pl['first']) and all(pl[x] for x in ['MT','MD','FAQ','heading'])): e.append('KW-PLACEMENT')
        for kk,pk in PRIMARY3.items():
            if kk!=d['key'] and norm(pk) in vis: e.append(f'CANNIBAL {pk!r}')
        # every variant model named in the models list
        mtxt=' '.join(t for _,t in d['models'])
        for name,h in d['variants']:
            if name.split(' - ')[0] not in mtxt: e.append('MODEL MISSING '+name)
            allv.append(h)
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok')
        print('   ',pl,{x:vis.count(norm(x)) for x in d['kwlist']})
    print('variants',len(allv),'unique',len(set(allv)),'of 15 merged-group pages')

# nested bullets: b2 = level 2 under the b1 above it. Tabs in front of the text set the level
# when createParagraphBullets runs, and they are removed, so bullets go LAST and from the end backwards.
def build_nested(tab,items,start=1):
    exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read(),globals())
    text='';paras=[];bolds=[];links=[]
    for kind,md in items:
        t,b,l=parse(md); assert '\n' not in t
        pre='\t' if kind=='b2' else ''
        s=start+U16(text); text+=pre+t+'\n'; e=start+U16(text); o=s+U16(pre)
        paras.append((kind,s,e))
        bolds+=[(o+a,o+c) for a,c in b]; links+=[(o+a,o+c,u) for a,c,u in l]
    R=[{'insertText':{'text':text,'location':{'index':start,'tabId':tab}}}]
    R.append({'updateTextStyle':{'range':{'startIndex':start,'endIndex':start+U16(text),'tabId':tab},'textStyle':{},'fields':'bold,link,underline,foregroundColor'}})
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
        i=int(sys.argv[2]); tid=sys.argv[3]
        R,txt=build_nested(tid,PAGES3[i][1]); out=os.path.join(HERE,f'req_fc3_{i}.json')
        json.dump(R,open(out,'w'),ensure_ascii=False); print(out,len(R),len(json.dumps(R)))
    elif len(sys.argv)>1 and sys.argv[1]=='show':
        for k,t in PAGES3[int(sys.argv[2])][1]: print(k,'|',t)
    else: checks3()
