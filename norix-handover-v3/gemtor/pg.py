# Gemtor batch 1 (Dec 21, 2026): Competitor Research + Gemtor brand collection + 3 sample pages (CSRS3, 975/875, 900).
# COPY doc 1ZLOFbfGmScwYQTVMshHJ15BsGYZRk-KZ2Vkm-UgRgi4 only (main doc = Andrew's, do not edit).
# Sources: live pages gemtor/live (Dec 21), gemtor.com over http (gemtor/site: harnesses.htm, retrieval.htm, index.htm),
# PDFs gemtor/site/pdf (Gemtor_Industrial_Catalog, AirFlo flyer, 55126H harness instructions, RS3-series_ins, Tripods),
# competitor pages gemtor/comp (Fire Safety USA products.json, GovETS), web search Dec 21,
# Ricky's keywords = French Creek worksheet tab "Keyword Research" (Gemtor rows).
# Batch 2 (Dec 22) = pg2.py: 3000/3010, 3005/3015, 972/872, 832, 846427, RS3, MRW, MW, TP-7, TP-9, QP-4, QP-1 (PAGES 5-16).
# Run: python3 -I pg.py                 -> checks
#      python3 -I pg.py build <i> <tabId> -> req_g<i>.json (0 comp, 1 collection, 2 CSRS3, 3 975/875, 4 900)
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
A='https://www.anchortex.com/products/'
C='https://www.anchortex.com/collections/'
HUB=C+'work-place-safety-confined-space-ventilation-and-rescue-equipment'
FP=C+'work-place-safety-fall-protection-and-fall-arrest-harnesses'
GEM=C+'gemtor'
HUBL=f'[Confined Space Rescue Equipment]({HUB})'
FPL=f'[Fall Protection Gear and Safety Equipment]({FP})'
G='http://www.gemtor.com/'

# Ricky's primaries (each used on one page only). FC + Americ + hub + Gemtor rows.
PRIMARY={
 'hub':'confined space rescue equipment','americ':'confined space fan','fcbrand':'french creek production','gemtor':'gemtor harness',
 'vaf1500':'confined space ventilation fan','vaf3000a':'confined space blower','vaf3000b':'manhole blower','vaf8000':'confined space blower fan',
 'mw100g':'confined space winch','r50g':'confined space lifeline','r50gtp7':'7 foot tripod','s50g7':'tripod rescue system',
 's50gm7':'confined space rescue kit','tp7':'confined space tripod','tp9':'confined space rescue tripod','wl':'web access ladder',
 'g3000':'wind turbine climbing harness','g3005':'tower climbing harness','g832':'tongue buckle harness','g846':'fall protection vest harness',
 'g900':'full body harness','g975':'construction harness','gcsrs3':'confined space retrieval system','gmrw':'man rated winch','gmw':'gemtor mw winch',
 'gqp1':'confined space davit','gqp4':'confined space quadpod','grs3':'confined space rescue winch','gt7':'confined space fall arrest tripod',
 'gt9':'confined space fall protection','g972':'gemtor 972','master':'confined space ventilator'}

GEM_ABOUT=[('h3','[H2] About Gemtor'),
 ('p','Gemtor, Inc. is an American owned and operated, ISO 9001 registered manufacturer of fall protection, confined space retrieval, and rescue equipment. Its products are designed to meet OSHA and ANSI standards.')]
HARN_COMMON=[('h3','[H2] Standard Features'),
 ('p','Gemtor harnesses spread the forces of a fall over the thighs, pelvis, chest, and shoulders. The sliding back D-ring helps keep a worker upright after a fall. All Gemtor harnesses have:'),
 ('b1','**Back D-Ring:** Sliding dorsal D-ring for fall arrest or restraint, with a flexible D-ring pad'),
 ('b1','**Fit:** Full shoulder and leg strap adjustment'),
 ('b1','**Donning:** Two-color webbing that makes the harness easy to put on'),
 ('b1','**Lanyard Storage:** Breakaway, replaceable accessory ring that holds the lanyard snap hook when not in use')]

# ---------------- competitor research ----------------
COMP=[('h1','Gemtor Competitor Research'),
 ('p','Checked December 21, 2026. Sources: the manufacturer website (gemtor.com), its catalog and instructions, retailer product pages, and web search results for Ricky\'s keywords and the Gemtor model numbers. Search results come from a web search tool, not a Google rank tracker, so they show who competes, not exact rankings.'),
 ('h2','1. Are there a lot of competitors offering this brand?'),
 ('p','Yes, but fewer than for French Creek, and most of them are large catalog sites. These sell the same Gemtor products we carry:'),
 ('b1','**Fire Safety USA** (firesafetyusa.com): RS3, CSRS3, MRW, MW, TP-7 and TP-9 (on one page), and a quadpod system'),
 ('b1','**GovETS** (govets.com): CSRS3 and harnesses (titles like "Full Body Harness, Vest Style")'),
 ('b1','**Zoro** (zoro.com): RS3 and MRW (catalog titles like "Retrieval Winch, 310 lb"). Zoro blocks automated visits, so I saw these in search results only.'),
 ('b1','**All Hands Fire** (allhandsfire.com): tower climbing harnesses, one page per model (for example "Gemtor Elite Tower Climbing Harness with Seat Sling - Tongue Buckle Leg Straps")'),
 ('b1','**Others seen in search results:** Penn Tool Co, PartsSource, and Mutual Screw (RS3), International Safety (CSRS3), PrimeBuy (brand page), and window cleaning suppliers (900 and 933 harnesses)'),
 ('p','For general harness searches ("full body harness", "construction harness", "tower climbing harness"), Gemtor pages do not show. Those results are Honeywell Miller, Klein Tools, Guardian, Petzl and 3M. Gemtor retailer pages show up mainly when the search includes "Gemtor" or a model number, such as "Gemtor CSRS3-50".'),
 ('p','**Prices on retailer pages (December 21):**'),
 ('b1','**CSRS3-50:** Anchortex $3,435.30. Fire Safety USA $3,958.95, GovETS $5,486.79 (regular $7,681.51 shown).'),
 ('b1','**RS3-50:** Anchortex $2,338.90. Fire Safety USA $2,695.95. In search results: Zoro about $2,709.99, PartsSource $3,139.88, Penn Tool $3,440.15, Mutual Screw $2,367.87 (not opened).'),
 ('b1','**MRW-50:** Anchortex $2,053.00. Fire Safety USA $2,365.95.'),
 ('b1','**MW-50:** Anchortex $1,055.10. Fire Safety USA $1,215.95.'),
 ('b1','**TP-7 / TP-9:** Anchortex $987.50 / $1,091.50. Fire Safety USA $1,138.95 / $1,257.95.'),
 ('b1','**900-2 harness:** Anchortex $61.20. GovETS $89.49.'),
 ('p','Our prices are the lowest of the prices we found.'),
 ('h2','2. What name and keywords do competitors use?'),
 ('p','**The manufacturer:** the brand name is "Gemtor" everywhere (website, catalog, instructions). There is no rebranding like FC Safety. The website calls the padded harnesses the "Elite Series" with "AirFlo" padding, and the confined space units "Arresting/Retrieval/Lowering Device", "Man Rated Winch", and "Work Winch".'),
 ('p','**Retailers:** titles start with "Gemtor". Zoro and GovETS use catalog-style titles ("Retrieval Winch, 310 lb", "Full Body Harness, Vest Style"). Fire Safety USA uses the Gemtor names ("Complete Tripod System", "Arresting/Retrieval/Lowering Device (Three-Way)").'),
 ('p','**Anchortex today:** all 15 titles start with "Gemtor". Some names do not match Gemtor: the 900 is called "Construction Style" (Gemtor calls it "All Day Comfort"; its "Construction Style" harnesses are the 855 and 955 with a removable waist belt), and the RS3 is called a "Self-Retracting Lifeline with Retrieval Winch" (Gemtor: "Arresting/Retrieval/Lowering Device").'),
 ('p','**Keywords in competitor product names:** "Retrieval System", "Retrieval Winch", "Man Rated Winch", "Work Winch", "Tripod", and for harnesses "Full Body Harness", "Vest Style", and the size. Ricky\'s primaries cover these terms.'),
 ('h2','3. What can we learn from how competitors present these products?'),
 ('b1','**Retailer pages are thin.** The Gemtor pages we opened copy the manufacturer text (about 320 to 375 words on Fire Safety USA), with one image and no FAQs. Catalog sites show a spec table only.'),
 ('b1','**Ratings sell these products.** Zoro puts the 310 lb capacity in its titles. Gemtor gives capacity, cable size, cable strength, and weights in its instructions. Our pages leave most of these out.'),
 ('b1','**The manufacturer explains the system.** Gemtor says what each system includes, that the harness is not included, and when a man-rated winch must be added. Our CSRS3 page has this; the single units do not explain how they fit together.'),
 ('b1','**Our pages today:** copied manufacturer text, no FAQs, one small image (128 to 425 px wide), and the generic meta description "Low prices and fast shipping on Gemtor..." on all 15 pages. Gemtor\'s own photos are also small (about 230 to 400 px), so better photos would have to come from Gemtor.'),
 ('p','**Facts that need Andrew (not used until answered):**'),
 ('n1','The 900 harness: the Gemtor website says it has pass-thru leg and chest straps; the Gemtor catalog says quick connect leg and chest straps. Which is right? (Details on the 900 tab.)'),
 ('n1','"Union made in the USA" is on our 900 page. Gemtor\'s home page says it is American owned and its craftsmen are Teamsters members, but it does not say where the 900 is made. OK to keep it?'),
 ('h2','4. Are competitors offering the less common products?'),
 ('b1','**Confined space units (RS3, CSRS3, MRW, MW, TP-7, TP-9):** sold by Fire Safety USA, Zoro, GovETS and others. Common.'),
 ('b1','**QP-4 quadpod and QP-1 davit:** Fire Safety USA sells the quadpod as a complete system; I found few other sellers. Less common.'),
 ('b1','**AirFlo Elite harnesses (3000/3010, 3005/3015, 975/875, 972/872):** All Hands Fire sells the tower models. Less common.'),
 ('b1','**900, 832, and 846427:** GovETS and window cleaning suppliers (900). More common.'),
 ('p','**What this means:** the confined space units have more competition but our prices are lower. The AirFlo harnesses and the quadpod/davit have little competition online, so our pages can rank for those model numbers easily, but demand for them is low.'),
 ('h2','5. Merging'),
 ('p','Our Gemtor pages are already grouped: each winch, lifeline and system page holds 4 models (50 ft or 100 ft, galvanized or stainless steel cable), and each harness page holds its sizes and buckle types. I do not suggest more merges. Fire Safety USA sells the TP-7 and TP-9 on one page, but Ricky gave each tripod its own keyword, so separate pages keep both keywords (the same choice as the French Creek TP7 and TP9).'),
 ('h2','6. Sample pages'),
 ('n1',f'**Collection:** [Gemtor]({GEM}) brand collection. Primary keyword "gemtor harness" (250/mo, the best branded term).'),
 ('n1','**CSRS3 non-entry retrieval system:** primary "confined space retrieval system" (400/mo, the biggest confined space term in the Gemtor set). It includes the TP-7 tripod and RS3, so it shows how the system and unit pages can be written.'),
 ('n1','**975/875 AirFlo construction harness:** primary "construction harness" (1,100/mo). Pattern for the other AirFlo Elite harnesses (3000/3010, 3005/3015, 972/872).'),
 ('n1','**900 full body harness:** primary "full body harness" (1,300/mo, the biggest term in the set). Pattern for the basic harnesses (832, 846427).'),
 ('p','After your comments, I will write the other 11 pages the same way.')]

# ---------------- collection ----------------
COLL=dict(key='gemtor',tab='Collection - Gemtor',url=GEM,primary='gemtor harness',
 kw='Primary: gemtor harness (250/mo, KD0). Secondary: gemtor (100), gemtor tripod (0-10). Ricky\'s note: brand page; "gemtor harness" is the best branded term in the set.',
 kwlist=['gemtor harness','gemtor tripod','gemtor'],
 h1='Gemtor Harnesses and Confined Space Retrieval Equipment',
 cur_h1='Gemtor',
 body=[
 ('h2','Gemtor Harnesses, Tripods, and Winches'),
 ('p','Shop every **Gemtor harness** and confined space retrieval product we carry, from padded climbing and construction harnesses to tripods, winches, and complete non-entry systems.'),
 ('h2','Gemtor Fall Protection Harnesses'),
 ('b','**AirFlo Elite harnesses:** Padded harnesses with breathable AirFlo back, shoulder, and leg pads, including the 3000/3010 wind energy and climbing harness, the 3005/3015 tower harness with seat sling, the 975/875 harness with a removable tool belt, and the 972/872 multi-purpose harness'),
 ('b','**Lightweight harnesses:** The 900 all day comfort harness and the 832 harness with tongue buckle leg straps'),
 ('b','**Hi-vis vest harness:** The 846427 ANSI Type R, Class 2 vest with a built-in harness'),
 ('b','**Sizes:** Most harnesses come in Universal, XL, and 2XL'),
 ('h2','Gemtor Confined Space Equipment'),
 ('b','**Gemtor tripods:** TP-7 (4 to 7 ft) and TP-9 (57½” to 9 ft) aluminum tripods'),
 ('b','**Quadpod and davit:** QP-4 portable quadpod and QP-1 davit with a permanent base'),
 ('b','**RS3 3-way device:** Arrests a fall, then raises or lowers the worker'),
 ('b','**Winches:** MRW winch for raising and lowering a worker, and MW work winch for materials only'),
 ('b',f'**Complete system:** CSRS3 with a TP-7 tripod, RS3, split pulley, and carabiner. See also the {HUBL} collection'),
 ('h2','Gemtor FAQs'),
 ('p','**Which Gemtor harness should I choose?**'),
 ('p','For tool belts and long days on site, choose a padded Elite harness with a removable waist belt (975/875 or 3000/3010). For tower work, the 3005/3015 adds a seat sling. For simple, light fall arrest, the 900 or 832. For work near traffic, the 846427 hi-vis vest harness.'),
 ('p','**What is the difference between the RS3, MRW, and MW?**'),
 ('p','The RS3 arrests a fall and can raise or lower a worker. The MRW raises and lowers a worker but is not for fall arrest. The MW is for materials only, never for people.'),
 ('p','**Is a harness included with Gemtor confined space systems?**'),
 ('p','No. Gemtor leaves the harness out so it can be chosen for the job and the worker.')],
 mt='Gemtor Harnesses, Tripods, and Winches at Anchortex',
 cur_mt='Gemtor Fall Protection and Confined Space Rescue Products | Anchortex',
 md='Gemtor harnesses, tripods, winches, and complete confined space retrieval systems, including padded AirFlo Elite harnesses and the RS3 3-way device. Shop Anchortex.',
 cur_md='Shop for Fall Protection and Confined Space Rescue Products by Gemtor. Other top brands of safety gear and PPE.',
 notes=[
 'Keywords: Ricky\'s primary "gemtor harness" is in the first sentence, an FAQ, and (as "Gemtor harnesses") the H1, the meta title, and the meta description. "Gemtor tripods" is in the confined space list. Product primaries (construction harness, full body harness, confined space retrieval system, and the others) are left out, so they stay on their product pages.',
 'H1: I suggest "Gemtor Harnesses and Confined Space Retrieval Equipment" (current: "Gemtor"). If the title must stay "Gemtor" for menus, we can change only the SEO title.',
 'Current description: it describes the company only and lists no products. The new copy lists all 15 products.',
 'Link: the Confined Space Rescue Equipment collection (8 Gemtor products are also there).',
 'Teamsters / union made: Gemtor\'s home page says its craftsmen are members of the International Brotherhood of Teamsters. I left it out of the collection; tell me if you want it in the About text.',
 'Collections check: the fall protection collection (Work Place Safety - Fall Protection Gear and Safety Equipment) has 6 of our 7 Gemtor harnesses. The 3005/3015 tower harness is not in it (its product has no "Fall Protection" tag). Should it be added?',
 'Brand page: the Schaefer and Americ brand pages were redirected. Ricky gave this page its own keyword, so I wrote it as a brand page. Tell me if it will be kept.'])

# ---------------- products ----------------
P=[]
def add(**k): P.append(k)
FIRE=('p',f"Explore Anchortex's {HUBL} collection for tripods, 3-way lifelines, winches, and ventilators.")
HARNL=('p',f"Explore Anchortex's {FPL} collection for more harnesses.")

add(key='gcsrs3',tab='CSRS3 - Gemtor Confined Space Retrieval System',short='CSRS3: Gemtor Non-Entry Confined Space Retrieval System',
 handle='gemtor-complete-non-entry-confined-space-retrieval-system',primary='confined space retrieval system',
 src=[G+'retrieval.htm'],specs=[('RS3 instructions',G+'download/Instructions/RS3-series_ins.pdf'),('Tripod instructions',G+'download/Instructions/Tripods.pdf'),('Gemtor catalog',G+'download/Flyers/Gemtor_Industrial_Catalog.pdf')],
 kw='Primary: confined space retrieval system (400/mo, KD0). Secondary: non entry retrieval system (0, not indexed). Ricky\'s note: good match, the product is a full retrieval system.',
 kwlist=['confined space retrieval system','non-entry retrieval','retrieval system','3-way'],
 h1='Gemtor Non-Entry Confined Space Retrieval System with TP-7 Tripod – CSRS3',
 cur_h1='Gemtor CSRS3 Complete Non-Entry Confined Space Tripod Retrieval System',
 sub='Complete TP-7 Tripod and RS3 3-Way Arresting, Retrieval, and Lowering System with 50 ft or 100 ft of Steel Cable',
 cur_sub='Gemtor CSRS3-50, CSRS3-50S, CSRS3-100, CSRS3-100S Complete Non-Entry Arresting/Retrieval/Lowering System with 7\' Tripod + Arresting/Retrieval/Lowering Device + Split Pulley + Carabiner',
 intro=['The **Gemtor CSRS3** is a complete confined space retrieval system for vertical entries such as manholes, tanks, and vaults. It pairs the TP-7 aluminum tripod with the RS3 3-way device, which arrests a fall and can then raise or lower the worker to safety without anyone entering the space.',
  'The system comes with everything needed for a vertical entry with an acceptable means of access, except the harness, which is chosen for the job and the worker. If there is no acceptable means of access, Gemtor says to add an MRW winch to raise and lower the worker.'],
 bullets=['**Includes:** TP-7 aluminum tripod, RS3 arresting/retrieval/lowering device, 51C split pulley, and 5105 carabiner',
  '**Capacity:** 310 lbs maximum working load',
  '**Cable:** 3/16” galvanized steel (4,200 lb breaking strength) or stainless steel (3,700 lb breaking strength), 50 ft or 100 ft',
  '**Braking:** Energy absorbing centrifugal brake that arrests a fall within 24”, and a friction brake that holds the load when raising or lowering stops',
  '**Winch Use:** The RS3 winch is for raising and lowering a worker during rescue or retrieval only',
  '**Snap Hook:** Locking swivel snap hook with impact indicator, permanently attached',
  '**RS3 Housing:** Weather-resistant cast aluminum, with a rubber-coated knob to switch to retrieval mode with one hand and an adjustable length handle',
  '**Tripod Height:** 4 ft to 7 ft (48” to 84”), legs independently adjustable with quick-insert locking pins',
  '**Tripod Footprint:** 38” to 60” between feet; cast aluminum feet with anti-skid rubber pads and leg chains',
  '**Tripod Head:** Cast aluminum with two forged eyebolts for the pulley and other equipment',
  '**Tripod Strength:** 5,000 lb maximum static test load',
  '**Weight:** TP-7 tripod 40 lbs; RS3 45 lbs (50 ft) or 65 lbs (100 ft)',
  '**Tripod Transport Size:** 55” × 16”'],
 models=['**CSRS3-50:** 50 ft galvanized steel cable',
  '**CSRS3-50S:** 50 ft stainless steel cable',
  '**CSRS3-100:** 100 ft galvanized steel cable',
  '**CSRS3-100S:** 100 ft stainless steel cable',
  'Harness not included'],
 apps=[('h3','[H2] Applications'),
  ('p','The CSRS3 is used wherever a worker goes down into a vertical confined space and must be brought out from above:'),
  ('b1','**Manholes and sewers:** Water, sewer, and public works crews'),
  ('b1','**Tanks and vessels:** Cleaning, inspection, and repair'),
  ('b1','**Utility vaults:** Electrical, gas, and telecom vaults'),
  ('b1','**Pits and shafts:** Industrial plants and construction sites'),
  ('b1','**Rescue teams:** Non-entry rescue and retrieval'),
  FIRE],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is a non-entry confined space retrieval system?**'),
  ('p','It lets the attendant bring a worker out of a confined space without anyone else going in. With the CSRS3, the RS3 cable stays attached to the worker\'s harness, so after a fall or an emergency the attendant switches the RS3 to retrieval mode and cranks the worker up.'),
  ('p','**Which cable should I choose?**'),
  ('p','Both are 3/16” steel cable. Galvanized steel has a 4,200 lb breaking strength and stainless steel 3,700 lbs. Choose 100 ft for deeper spaces.'),
  ('p','**Is a harness included?**'),
  ('p','No. Gemtor leaves the harness out so it can be chosen for the job and the worker. Use a full-body fall protection harness with a back D-ring.'),
  ('p','**Can the RS3 be used on other anchors?**'),
  ('p','Yes. It attaches to any Gemtor tripod, quadpod, or davit with quick-insert locking pins, or hangs from an overhead anchor with an optional carabiner.')],
 about=GEM_ABOUT,
 mt='Gemtor CSRS3 Confined Space Retrieval System at Anchortex',
 cur_mt='Gemtor CSRS3 Complete Non-Entry Confined Space Tripod Retrieval System | Anchortex',
 md='Gemtor CSRS3 confined space retrieval system with a TP-7 7 ft tripod and RS3 3-way device that arrests a fall and raises or lowers the worker. 50 or 100 ft cable. Shop Anchortex.',
 cur_md='Low prices and fast shipping on Gemtor confined space rescue and fall protection gear and other top workplace safety and PPE brands.',
 notes=[
  'Keywords: Ricky\'s primary "confined space retrieval system" is in the first sentence, an FAQ, the meta title, and the meta description, and "Non-Entry Confined Space Retrieval System" is in the H1. The secondary "non entry retrieval system" is not indexed, so it is used naturally (H1, FAQ) only.',
  'Words avoided on purpose: "confined space tripod" (French Creek TP7 primary), "7-foot tripod" (French Creek R50-TP7 primary), "man rated winch" (MRW page primary, written here as "MRW winch"), and "full body harness" (900 page primary, written here as "full-body fall protection harness").',
  'Tripod height: "7 ft" and "4 ft to 7 ft", never 7\' (your rule from Schaefer).',
  'Capacity: 310 lbs (RS3 instructions "Maximum Work Load" and Gemtor catalog tripod "Working load 310 lbs"). Tripod 5,000 lbs = "Maximum static test load" (Tripod instructions); the catalog calls the tripods "OSHA compliant anchorages capable of supporting 5,000 lbs".',
  'Standards: Gemtor does not name an ANSI standard for the RS3 or the tripod in its instructions or catalog, so I left standards out.',
  'Weight: the live variants say 100 lbs (50 ft) and 110 lbs (100 ft) shipping weight. Gemtor gives the tripod (40 lbs) and RS3 (45 / 65 lbs) separately, so the tripod and RS3 together weigh 85 / 105 lbs before the pulley, carabiner, and packaging. No change unless you want one.',
  'Price: $3,435.30 to $4,714.40, compare-at $3,817.00 to $5,238.20 (90%, = worksheet). No change. Fire Safety USA sells the CSRS3-50 for $3,958.95.',
  'Current subtitle: very long and uses 7\'. Replaced.',
  'Images: one image (239×351). Gemtor\'s own CSRS3 photo is 275×400 (below 500×500), so no photo is offered.'])

add(key='g975',tab='975 / 875 - Gemtor AirFlo Construction Harness',short='975 / 875: Gemtor AirFlo Elite Construction Harness',
 handle='gemtor-975-875-elite-construction-harness',primary='construction harness',
 src=[G+'harnesses.htm'],specs=[('AirFlo flyer',G+'download/Flyers/AirFlo_flyer_email.pdf'),('Harness instructions',G+'download/Instructions/55126H_EN-FR-Harness_Instructions_ANSI-CSA.pdf')],
 kw='Primary: construction harness (1,100/mo, KD2). No secondaries. Ricky\'s note: second biggest term in the set; fits the product name.',
 kwlist=['construction harness','airflo','tool belt','waist belt'],
 h1='Gemtor AirFlo Elite Padded Construction Harness with Removable Belt – 975 / 875',
 cur_h1='Gemtor 975/875 AirFlo Padded Construction Harness with Lumbar Support & Removable Belt',
 sub='Fully Padded Sub-Pelvic Harness with Lumbar Pad, Tool Belt, and Quick Connect or Tongue Buckle Leg Straps',
 cur_sub='Gemtor 975-2, 975-4, 975-9, 875-2, 875-4, 875-9 AirFlo Padded Construction Harness with Lumbar Support & Removable Belt',
 intro=['The **Gemtor 975 / 875** is a fully padded construction harness from Gemtor\'s Elite Series, made for long days on site with a tool belt. Its AirFlo pads use a breathable 3-D material instead of foam, so air flows through them and they keep their shape.',
  'A heavy-duty removable waist belt carries tool pouches, with a breathable lumbar pad for back support. Choose quick connect leg straps (975) or tongue buckle leg straps (875), with or without hip D-rings.'],
 bullets=['**Padding:** Breathable AirFlo X-style back and shoulder pad, leg pads, and lumbar pad',
  '**Waist Belt:** Heavy-duty removable tongue buckle belt for construction and tool pouches',
  '**Chest Strap:** Quick connect buckle, with chest strap retainers and a replaceable, breakaway snap hook holder',
  '**Leg Straps:** Quick connect buckles (975, 975H) or tongue buckles (875, 875H)',
  '**Design:** Sub-pelvic, with spring-loaded shoulder strap adjusters',
  '**Label:** Protective label cover',
  '**Capacity:** 130 to 310 lbs under ANSI Z359.11',
  '**Standards:** OSHA, ANSI Z359.11, and ANSI A10.32'],
 models=['**975:** Quick connect leg straps',
  '**975H:** Quick connect leg straps and hip D-rings',
  '**875:** Tongue buckle leg straps',
  '**875H:** Tongue buckle leg straps and hip D-rings',
  '**Sizes:** Universal, XL, and 2XL (model number ending -2, -4, or -9)'],
 apps=[('h3','[H2] Applications'),
  ('p','A padded harness with a tool belt suits workers who wear a harness all day and carry their tools on it:'),
  ('b1','**Construction sites:** Framing, roofing, steel, and concrete work'),
  ('b1','**Contractors and trades:** Electricians, HVAC, and maintenance crews working at height'),
  ('b1','**Industrial plants:** Maintenance on platforms, mezzanines, and lifts'),
  HARNL],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What makes this a construction harness?**'),
  ('p','The removable tongue buckle waist belt holds construction and tool pouches, and the lumbar pad supports the back under the load. The belt comes off when it is not needed.'),
  ('p','**What is the difference between the 975 and the 875?**'),
  ('p','Only the leg strap buckles. The 975 has quick connect buckles that snap together. The 875 has tongue buckles with grommets, like a belt.'),
  ('p','**What do the H models add?**'),
  ('p','Hip D-rings for work positioning (975H and 875H).'),
  ('p','**What is AirFlo padding?**'),
  ('p','Gemtor\'s breathable pad material. It is a 3-D material instead of foam, so air flows through it, and it keeps its shape and comfort.')],
 about=HARN_COMMON+GEM_ABOUT,
 mt='Gemtor AirFlo Construction Harness - 975 / 875 at Anchortex',
 cur_mt='Gemtor 975/875 AirFlo Padded Construction Harness with Lumbar Support & Removable Belt | Anchortex',
 md='Gemtor 975 / 875 AirFlo Elite construction harness, fully padded with a removable tool belt, lumbar pad, and quick connect or tongue buckle leg straps. Shop Anchortex.',
 cur_md='Low prices and fast shipping on Gemtor confined space rescue and fall protection gear and other top workplace safety and PPE brands.',
 notes=[
  'Keywords: Ricky\'s primary "construction harness" is in the H1, the first sentence, an FAQ, the meta title, and the meta description.',
  'Words avoided on purpose: "full body harness" (900 page primary) and "Gemtor harness" (brand collection primary).',
  'Capacity: 130 to 310 lbs under ANSI Z359.11 (Gemtor harness instructions 55126H, which cover the 975 and 875). The instructions also give 120 to 352 lbs under CSA Z259.10 "if applicable"; Gemtor does not say this model is CSA approved, so I left CSA out.',
  'Standards: the Gemtor website says "Meets OSHA, ANSI Z359.11, ANSI A10.32". Our current page says "Z359.1 A10.32". I used the website.',
  'Left out: "These pads weigh considerably less than pads on competitive harnesses" (comparison with other brands) and the current page\'s list of options "call for quotes" (shoulder D-rings, energy absorbers), which we do not sell as variants.',
  'Hip D-rings: the website says the waist belt has hip positioning D-rings on every 975/875; the AirFlo flyer says the 975H has "hip D-rings on back pad". I kept it simple: the H models add hip D-rings. OK?',
  'Worksheet: the 6 H variants (975H and 875H, Row # 26-27, 30-31, 34-35) have no SKU in the sheet, but the live page has them (G600970-02, -03, -06, -07, -10, -11). Row # 29 (XL, 875) MPN says 875-2; it should be 875-4. The 972/872 H variants also have no SKU in the sheet (live G600971-02, -03, -06, -07, -10, -11).',
  'Price: $277.20 to $315.10, compare-at $307.95 to $350.10 (90%, = worksheet). No change.',
  'Images: one image (230×385). Gemtor\'s photo is the same size, so no photo is offered.'])

add(key='g900',tab='900 - Gemtor All Day Comfort Full Body Harness',short='900: Gemtor All Day Comfort Full Body Harness',
 handle='gemtor-900-construction-style-all-day-comfort-full-body-harness',primary='full body harness',
 src=[G+'harnesses.htm'],specs=[('Gemtor catalog',G+'download/Flyers/Gemtor_Industrial_Catalog.pdf'),('Harness instructions',G+'download/Instructions/55126H_EN-FR-Harness_Instructions_ANSI-CSA.pdf')],
 kw='Primary: full body harness (1,300/mo, KD2). No secondaries. Ricky\'s note: largest term in the set; check the results page, it is mostly general fall protection harnesses.',
 kwlist=['full body harness','sub-pelvic','lightweight'],
 h1='Gemtor All Day Comfort Lightweight Full Body Harness – 900',
 cur_h1='Gemtor 900 Construction Style All Day Comfort Full Body Harness',
 sub='Lightweight Sub-Pelvic Polyester Harness with a Sliding Back D-Ring, in Universal, XL, and 2XL',
 cur_sub='Gemtor 900-2, 900-4, 900-9 - Gemtor Construction-Style All Day Comfort Full Body Harness',
 intro=['The **Gemtor 900** is a lightweight full body harness made for ease of movement and all day comfort. It has a sub-pelvic polyester design and a sliding back D-ring for fall arrest or restraint.',
  'It is a simple, light harness for general fall protection, with no waist belt or pads.'],
 bullets=['**Webbing:** Polyester',
  '**Design:** Lightweight, sub-pelvic',
  '**Back D-Ring:** Sliding dorsal D-ring for fall arrest or restraint',
  '**Shoulder Straps:** Adjustable',
  '**Extras:** Anti-tangle strap and chest strap retainers with a snap hook holder',
  '**Capacity:** 130 to 310 lbs under ANSI Z359.11',
  '**Approval:** New York State Approval #9592',
  '**Standards:** OSHA, ANSI Z359.11, and ANSI A10.32'],
 models=['**900-2:** Universal size',
  '**900-4:** XL',
  '**900-9:** 2XL'],
 apps=[('h3','[H2] Applications'),
  ('p','A light, unpadded harness suits workers who need fall protection for part of the day or move a lot on the job:'),
  ('b1','**Construction and roofing:** General fall arrest with a lanyard or self-retracting lifeline'),
  ('b1','**Maintenance crews:** Work on lifts, platforms, and ladders'),
  ('b1','**Warehouses and plants:** Work at height near open edges'),
  HARNL],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is a full body harness?**'),
  ('p','A harness with shoulder, chest, and leg straps that spreads the force of a fall over the thighs, pelvis, chest, and shoulders. OSHA requires one for personal fall arrest, connected at the back D-ring.'),
  ('p','**What size should I order?**'),
  ('p','Universal (900-2), XL (900-4), or 2XL (900-9). The Gemtor size chart picks the size by the worker\'s height and weight, so check it before ordering.'),
  ('p','**Does the 900 have a waist belt or pads?**'),
  ('p','No. It is Gemtor\'s lightweight harness. For a waist belt and padding, see the Gemtor AirFlo Elite harnesses.')],
 about=HARN_COMMON+GEM_ABOUT,
 mt='Gemtor 900 Lightweight Full Body Harness at Anchortex',
 cur_mt='Gemtor 900 Construction Style All Day Comfort Full Body Harness | Anchortex',
 md='Gemtor 900 all day comfort full body harness, a lightweight sub-pelvic polyester harness with a sliding back D-ring. Universal, XL, and 2XL sizes. Shop Anchortex.',
 cur_md='Low prices and fast shipping on Gemtor confined space rescue and fall protection gear and other top workplace safety and PPE brands.',
 notes=[
  'Keywords: Ricky\'s primary "full body harness" is in the H1, the first sentence, an FAQ, the meta title, and the meta description. Ricky says the results page is mostly general harnesses, so the copy explains what a full body harness is.',
  'H1: "Construction Style" removed. Gemtor calls the 900 "All Day Comfort"; its "Construction Style" harnesses are the 855 and 955, which have a removable waist belt. "Construction harness" is also the primary of the 975/875 page.',
  'BUCKLES CONFLICT: the Gemtor website says "Pass thru leg straps and chest strap"; the Gemtor catalog lists the 900 under quick connect buckles ("Quick connect leg and chest straps"). Our page says pass-thru. I left the buckle type out until you confirm.',
  'Sizes: our page says Universal fits waist 34” to 46” and XL 40” to 52”. In the Gemtor catalog those waist sizes are for harnesses WITH waist belts; the 900 has none (its chart goes by height and weight). I left the waist sizes out. Our page also says "900-3" for XL; the right model is 900-4.',
  'Left out: "Union made in the USA" (our page). Gemtor\'s site says its craftsmen are Teamsters members but does not say where the 900 is made. OK to add it back?',
  'Capacity: 130 to 310 lbs under ANSI Z359.11 (Gemtor harness instructions 55126H, which cover the 900). CSA is left out (Gemtor does not say the 900 is CSA approved).',
  'Options: Gemtor also makes the 900H (hip D-rings). We do not sell it, so it is not listed.',
  'Price: $61.20 / $64.90 / $73.60, compare-at $68.05 / $72.15 / $81.80 (90%, = worksheet). No change.',
  'Images: one image (155×274). Gemtor\'s photo is 132×235, so no photo is offered.'])

exec(open(os.path.join(HERE,'pg2.py')).read())  # batch 2 (Dec 22): 12 products, PAGES 5-16
def pcontent(d):
    URL=A+d['handle']
    sp=', '.join(f'[{n}]({u})' for n,u in d['specs'])
    src=', '.join(f'[{u}]({u})' for u in d['src'])
    p=[('h1',d['short']),('p',f"**Product URL:** [{URL}]({URL})"),('p',f"**Manufacturer page:** {src}"),
       ('p',f"**{'Spec sheets' if len(d['specs'])>1 else 'Spec sheet'}:** {sp}"),('p','**Keywords (Ricky\'s sheet):** '+d['kw']),
       ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {d['h1']}"),('p',f"**Current H1:** {d['cur_h1']}"),
       ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle:** {d['cur_sub']}"),
       ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    p.append(('p','**Available Models and Options**')); p+=[('b1',x) for x in d['models']]
    p+=d['apps']+d['faq']+d['about']
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}")]
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in d['notes']]
    return p
def ccontent(d):
    c=[('h1','Collection: '+d['h1']),('p',f"**Collection URL:** [{d['url']}]({d['url']})"),('p','**Keywords (Ricky\'s sheet):** '+d['kw']),
       ('h2','Recommended H1'),('p',f"**H1 (collection title):** {d['h1']}"),('p',f"**Current H1:** {d['cur_h1']}"),
       ('h2','Revised Collection Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    for k,t in d['body']: c.append(('h3','[H2] '+t) if k=='h2' else ('b1',t) if k=='b' else ('p',t))
    c+=GEM_ABOUT
    c+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}"),
        ('h2','Notes and Questions')]+[('n1',n) for n in d['notes']]
    return c
PAGES=[(dict(key='comp',tab='Competitor Research'),COMP),(COLL,ccontent(COLL))]+[(d,pcontent(d)) for d in P]

def norm(s): return re.sub(r'[\s\-–/]+',' ',re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('*','').lower())
def strip_links(s): return re.sub(r'\[([^\]]+)\]\([^)]+\)','',s)
def checks():
    for d,c in PAGES:
        s=json.dumps(c,ensure_ascii=False); e=[]
        if '—' in s: e.append('EMDASH')
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if t!=t.strip(): e.append('TRAIL:'+t[:40])
            if re.search(r'\d"',t) and k!='n1' and d['key']!='comp' and not t.startswith('**Current'): e.append('STRAIGHTQ:'+t[:50])
            if re.search(r"\d'",t) and k!='n1' and not t.startswith('**Current'): e.append('FOOTMARK:'+t[:50])
            if t.rstrip().endswith('.') and k=='b1' and d['key']!='comp': e.append('BULLETDOT:'+t[:40])
            if k=='h3' and t.startswith('[H2]') and d['key'] not in ('comp','gemtor') and t not in ('[H2] Applications','[H2] Frequently Asked Questions','[H2] Standard Features','[H2] About Gemtor'): e.append('H2:'+t)
            if '–' in t and not (t.startswith(('**H1:**','**Current','**Meta title')) or k=='h1'): e.append('ENDASH:'+t[:50])
            if k!='n1' and re.search(r'anchortex\.com/products/',t) and not t.startswith('**Product URL'): e.append('PRODUCTLINK:'+t[:40])
        if d['key']=='comp':
            print(d['tab'],'| paras',len(c),e or 'ok'); continue
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith('Shop Anchortex.') or not d['mt'].endswith(' at Anchortex'): e.append('ANCHORTEX')
        if not d['md'].startswith('Gemtor ') or not d['mt'].startswith('Gemtor '): e.append('BRAND FIRST')
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        if re.search(r'\binch',d['md']+d['mt']): e.append('INCH')
        if d['key']!='gemtor' and (d['h1'].count('–')!=1 or not d['h1'].startswith('Gemtor ')): e.append('H1')
        body=[t for k,t in c if k!='n1' and not t.startswith(('**Keywords','**Current','**Product URL','**Manufacturer','**Spec','**Collection URL','**Meta','Headings marked','**H1'))]
        vis=norm(' '.join(strip_links(t) for t in body)+' '+d['h1']+' '+d['mt']+' '+d['md'])
        k=norm(d['primary']); kk=k[:-1] if d['key']=='gemtor' else k  # brand page: "gemtor harnesses" counts
        if d['key']=='gemtor':
            first=norm(d['body'][1][1]).split('. ')[0]; faq=norm(' '.join(t for x,t in d['body'] if x=='p'))
        else:
            first=norm(d['intro'][0]).split('. ')[0]; faq=norm(' '.join(t for _,t in d['faq']))
        pl={'H1':kk in norm(d['h1']),'first':k in first,'FAQ':k in faq,'MT':kk in norm(d['mt']),'MD':kk in norm(d['md'])}
        if not((pl['H1'] or pl['first']) and pl['FAQ'] and pl['MT'] and pl['MD']): e.append('KW-PLACEMENT')
        for key,pk in PRIMARY.items():
            if key!=d['key'] and re.search(r'\b'+re.escape(norm(pk))+r'\b',vis): e.append(f'CANNIBAL {pk!r}')
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok')
        print('   ',pl,{x:vis.count(norm(x)) for x in d['kwlist']})
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read())
        i=int(sys.argv[2]); tid=sys.argv[3]
        R,txt=build(tid,PAGES[i][1]); out=os.path.join(HERE,f'req_g{i}.json')
        json.dump(R,open(out,'w'),ensure_ascii=False); print(out,len(R),len(json.dumps(R)))
    else: checks()
