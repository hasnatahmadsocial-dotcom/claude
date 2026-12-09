# French Creek sample pages (Dec 9, 2026): collection hub + TP7 + S50G-M7 + R50G, copy doc 1rpiuWlRP7MJxzDmoaxe7POyh5edsXuf8a1cm3gr2vO8.
# Sources: live ANC pages (frenchcreek/live, fetched Dec 9), fcsafety.com product pages (frenchcreek/site, Dec 9),
# R50 tech sheet + MW50/MW100 tech sheet + Tripod Systems flyer (frenchcreek/spec), Ricky's "Keyword Research" tab (French_Creek_Worksheet),
# Andrew's answers in the main doc Competitor Research tab (Dec 9): show 5,000 lb + 350 lb as FC does; R50G 310 ANSI / 350 OSHA; "G" = galvanized on both ropes.
# Run: python3 -I pfc.py            -> checks
#      python3 -I pfc.py build <i> <tabId>  -> req_fc<i>.json (i = 0 collection, 1 TP7, 2 S50G-M7, 3 R50G)
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
A='https://www.anchortex.com/products/'
C='https://www.anchortex.com/collections/'
HUB=C+'work-place-safety-confined-space-ventilation-and-rescue-equipment'
HUBL=f'[Confined Space Rescue Equipment]({HUB})'
FCL=f'[French Creek Production]({C}french-creek-production)'
GEML=f'[Gemtor]({C}gemtor)'
AMEL=f'[Americ]({C}americ)'
FCS='https://fcsafety.com/product/'

# Ricky's primaries for every page in his tab (other pages' primaries must not be used as exact phrases)
PRIMARY={
 'hub':'confined space rescue equipment','americ':'confined space fan','fcbrand':'french creek production','gemtor':'gemtor harness',
 'bagoduct':'confined space ducting','ducting':'confined space ventilation duct','vaf1500':'confined space ventilation fan',
 'vaf3000a':'confined space blower','vaf3000b':'manhole blower','vaf3000p':'pneumatic confined space ventilator','vaf8000':'confined space blower fan',
 'mw100g':'confined space winch','r50g':'confined space lifeline','r50gtp7':'7 foot tripod','s50g7':'tripod rescue system',
 's50gm7':'confined space rescue kit','tp7':'confined space tripod','tp9':'confined space rescue tripod','wl':'web access ladder',
 'g3000':'wind turbine climbing harness','g3005':'tower climbing harness','g832':'tongue buckle harness','g846':'fall protection vest harness',
 'g900':'full body harness','g975':'construction harness','gcsrs3':'confined space retrieval system','gmrw':'man rated winch',
 'gqp1':'confined space davit','gqp4':'confined space quadpod','grs3':'confined space rescue winch','gt7':'confined space fall arrest tripod',
 'gt9':'confined space fall protection','master':'confined space ventilator'}
# Americ collection secondaries (Ricky: fan/blower/ventilation terms go to Americ, not the hub)
AVOID_HUB=['confined space ventilation']

FC_SERIES=[('h3','[H2] French Creek Confined Space Systems'),
 ('p','French Creek confined space equipment is designed to work together. The tripod stands over the opening, an R50 3-way rescue lifeline protects the worker and brings them out, and an MW work winch adds a second line for raising and lowering.'),
 ('p','The French Creek line at Anchortex includes:'),
 ('b1','**Aluminum Tripods:** TP7 (7 ft) and TP9 (9 ft), each with 2 attachment points on the head'),
 ('b1','**R50 Series 3-Way Rescue Lifelines:** R50G (galvanized steel), R50SS (stainless steel), and R50T (Technora® synthetic rope), each with 50 ft of line'),
 ('b1','**MW Series Work Winches:** 50 ft and 100 ft models with galvanized steel, stainless steel, or Technora® rope'),
 ('b1','**Tripod Systems:** S50G-7 and S50SS-7 (tripod and 3-way lifeline), R50G-TP7 and R50SS-TP7 (tripod, 3-way lifeline, and carry bag), and S50G-M7 and S50SS-M7 (tripod, 3-way lifeline, and winch)'),
 ('b1','**Access Ladder:** WL-10 flexible rescue ladder')]
FC_ABOUT=[('h3','[H2] About French Creek'),
 ('p',f'French Creek, of Franklin, Pennsylvania, makes fall protection equipment and confined space rescue systems, and its products are now branded FC Safety. French Creek designs its confined space equipment to meet or exceed OSHA requirements for confined space rescue. Explore the full line of {FCL} fall protection equipment at Anchortex.')]
EXPLORE=('p',f"Explore Anchortex's {HUBL} collection for tripods, 3-way lifelines, winches, and ventilators.")

# ---------------- collection ----------------
COLL=dict(key='hub',tab='Collection - Confined Space Rescue Equipment',
 url=HUB, primary='confined space rescue equipment',
 kw='Primary: confined space rescue equipment (450/mo, KD0). Secondary: confined space entry equipment (250), confined space safety equipment (150), confined space entry kit (50). Ricky\'s note: main hub page; fan and blower terms go to the Americ collection and products, not here; link to both brand collections.',
 kwlist=['confined space rescue equipment','confined space entry equipment','confined space safety equipment','confined space entry kit','non-entry rescue','3-way rescue lifeline'],
 h1='Confined Space Rescue Equipment and Ventilators',
 cur_h1='Confined Space Rescue and Confined Space Ventilation Equipment',
 body=[
 ('h2','Confined Space Rescue Equipment, Entry Systems, and Ventilation'),
 ('p','Anchortex carries **confined space rescue equipment** for safe entry into, and rescue from, manholes, tanks, vaults, silos, and other permit-required confined spaces. Choose from French Creek and Gemtor tripods, 3-way rescue lifelines, winches, and complete retrieval systems, plus Americ and Schaefer ventilators and ducting that bring fresh air into the space.'),
 ('p','This confined space entry equipment is used by utilities and public works departments, industrial plants, construction crews, fire and rescue teams, and correctional facility maintenance staff.'),
 ('h2','Types of Confined Space Safety Equipment'),
 ('b','**Tripods, quadpods, and davits:** Portable anchors that stand over the opening, including the French Creek TP7 and TP9 aluminum tripods, Gemtor tripods, the Gemtor QP-4 portable quadpod, and the Gemtor QP-1 permanent davit'),
 ('b','**3-way rescue lifelines:** Self-retracting lifelines that arrest a fall and then raise or lower the worker, such as the French Creek R50 series and the Gemtor RS3'),
 ('b','**Winches:** French Creek MW series work winches with 50 ft or 100 ft of rope, the Gemtor MW work winch, and the Gemtor MRW winch'),
 ('b','**Complete systems:** French Creek tripod systems that pair a tripod with a 3-way lifeline (the M7 models add a winch), and the Gemtor CSRS3 non-entry retrieval system'),
 ('b','**Access:** The French Creek WL-10 flexible rescue ladder'),
 ('b','**Ventilation:** Americ ventilators in 8”, 12”, and 20” sizes (115V, 230V, and pneumatic models), the Schaefer Master 12” all-in-one ventilator, and flexible ducting'),
 ('h2','How to Put Together a Confined Space Rescue Setup'),
 ('b','**Anchor:** A tripod is the portable choice over a manhole or vault. A 9 ft tripod gives more height over the opening than a 7 ft model, and Gemtor also offers a portable quadpod and a permanent davit'),
 ('b','**Fall protection and retrieval:** A 3-way rescue lifeline protects the entrant and lets the attendant bring them out without going in'),
 ('b','**Second line:** A winch adds a separate line for raising and lowering'),
 ('b','**Rope type:** Galvanized steel wire rope for general use, stainless steel for wet or corrosive sites, or Technora® synthetic rope (French Creek)'),
 ('b','**Capacity:** Check the rated capacity of every part, and stay within the lowest rating in the system'),
 ('b','**Air:** Test the atmosphere, then use a ventilator and ducting to bring fresh air into the space before and during entry'),
 ('h2','Confined Space Rescue Equipment FAQs'),
 ('p','**What is non-entry rescue?**'),
 ('p','Non-entry rescue means bringing a worker out of a confined space without anyone else going in. The worker is connected to a retrieval line, usually a 3-way rescue lifeline on a tripod, and the attendant outside raises them with the crank.'),
 ('p','**Does OSHA require a retrieval system?**'),
 ('p','For permit-required confined spaces, OSHA 1910.146 calls for retrieval systems whenever a worker enters, unless the equipment would increase the overall risk or would not help the rescue. A mechanical device must be available to retrieve workers from vertical spaces more than 5 feet deep.'),
 ('p','**What is the difference between a 7 ft and a 9 ft tripod?**'),
 ('p','Both stand over the opening. The 9 ft tripod gives more height above it, which helps when a worker has to be lifted over a raised rim or hatch. The 7 ft model fits where there is less overhead room.'),
 ('p','**Why ventilate a confined space?**'),
 ('p','Confined spaces can hold toxic gases or too little oxygen. A ventilator moves fresh air in through ducting, or pulls contaminated air out, before and during entry.'),
 ('p','**Do you sell confined space entry kits?**'),
 ('p','Yes. French Creek S50 tripod systems combine a tripod and a 3-way lifeline, and the M7 models add a winch. Gemtor offers the CSRS3 non-entry retrieval system with a tripod.'),
 ('p','**Which is the right confined space rescue equipment for my site?**'),
 ('p','It depends on the opening, the depth, the number of workers, and your rescue plan. Most vertical entries start with a tripod and a 3-way rescue lifeline. Contact Anchortex with your site details and we can help you choose.'),
 ('h2','Confined Space Brands at Anchortex'),
 ('p',f'Shop by brand: {FCL} tripods, 3-way lifelines, and winches, {GEML} tripods, winches, and retrieval systems, and {AMEL} ventilators and ducting.')],
 mt='Confined Space Rescue Equipment and Ventilators at Anchortex',
 cur_mt='Confined Space Rescue and Confined Space Ventilation Equipment at Anchortex',
 md='Confined space rescue equipment from French Creek and Gemtor, including tripods, 3-way rescue lifelines, winches, and retrieval systems, plus Americ ventilators. Shop Anchortex.',
 cur_md='Our Confined Space Rescue and Confined Space Ventilation Equipment includes air blowers, ducting, PPE, and essential safety gear for maintenance and construction operations. Improve worker safety, shop now at Anchortex.',
 notes=[
 'Keywords: Ricky\'s primary "confined space rescue equipment" is in the H1, the first sentence, two headings, an FAQ, the meta title, and the meta description. The secondary keywords confined space entry equipment, confined space safety equipment, and confined space entry kit are each used once (intro, heading, FAQ). Other pages\' primary keywords are not used, and the fan, blower, and ventilation terms are left for the Americ collection, as Ricky asked.',
 'H1: the current collection title is "Confined Space Rescue and Confined Space Ventilation Equipment". I suggest "Confined Space Rescue Equipment and Ventilators", so Ricky\'s keyword reads as one phrase and "confined space ventilation" stays on the Americ collection. If the current title is needed for menus, we can keep it and change only the SEO title.',
 'Current description: it lists products this collection does not have (gas detectors, rescue stretchers, harnesses, explosion-proof and gasoline-powered blowers, axial and centrifugal fans). The collection has 34 products: French Creek 18, Gemtor 8, Americ 7, Schaefer 1 (Master 12” ventilator). The new copy lists only what is in the collection.',
 'Removed the "Why Buy from Anchortex?" list (OSHA-compliant, trusted by safety professionals, GSA support, lowest prices) and "Shop for Confined Space Equipment and get the lowest prices!". Do you want a short line about GSA or contract pricing kept?',
 'OSHA FAQ: the wording follows OSHA 1910.146(k)(3), which requires retrieval systems for permit space entry (with two exceptions) and a mechanical device for vertical spaces more than 5 feet deep.',
 'Links: the French Creek, Gemtor, and Americ brand collections. There is also a Schaefer Ventilation Equipment collection (42 products, mostly general ventilation fans), which I did not link. Tell me if you want it added.',
 'Headings: the current description mixes H2, H3, H4, and H5. All new section headings are H2.'])

# ---------------- products ----------------
P=[]
def add(**k): P.append(k)

add(key='tp7',tab='TP7 - French Creek 7-Foot Confined Space Tripod',
 short='TP7: French Creek 7-Foot Aluminum Confined Space Tripod',
 handle='french-creek-tp7-7-foot-confined-space-rescue-tripod',
 src=[FCS+'tp7/'],
 specs=[('Tripod Systems flyer (French Creek)','https://cdn.shopify.com/s/files/1/2519/5508/files/Tripod-Systems-Flyer.pdf')],
 primary='confined space tripod',
 kw='Primary: confined space tripod (500/mo, KD0). Ricky\'s note: second biggest confined space term; tripod only.',
 kwlist=['confined space tripod','aluminum tripod','5,000 lbs','350 lbs','3-way rescue lifeline'],
 h1='French Creek 7-Foot Aluminum Confined Space Tripod – TP7',
 cur_h1='French Creek TP7 7-foot Confined Space Rescue Tripod',
 sub='Portable Tripod with Telescoping Aluminum Legs and a 2-Point Steel Head for Confined Space Entry and Rescue',
 cur_sub='French Creek Production TP7 7-foot Confined Space Rescue Tripod',
 intro=['The **French Creek TP7** is a 7-foot aluminum confined space tripod that stands over a manhole, tank, or vault opening and gives the crew an overhead anchor for entry and rescue. It is lightweight and portable, and one person can set it up quickly.',
  'The tripod is designed to withstand 5,000 lbs of vertical load and has a weight capacity of 350 lbs. Its aluminum legs telescope and lock, a safety chain is included, and non-slip rubber safety shoes grip the ground. The steel head has 2 attachment points, so the TP7 can hold a 3-way rescue lifeline and a work winch together, as in the French Creek S50G-M7 system.'],
 bullets=['**Height:** 7 ft (also available as the 9 ft TP9)',
  '**Legs:** Aluminum, telescoping and locking, with a safety chain',
  '**Head:** Steel head with 2 attachment points for lifelines',
  '**Feet:** Non-slip rubber safety shoes',
  '**Vertical Load:** Designed to withstand 5,000 lbs of vertical load',
  '**Weight Capacity:** 350 lbs',
  '**Setup:** Lightweight and portable, with quick single-person setup',
  '**Weight:** 42 lbs',
  '**Standards:** OSHA and ANSI Z359.1-2007',
  '**Country of Manufacture:** Made in the USA'],
 models=['**TP7:** 7 ft aluminum tripod (this product)',
  '**TP9:** 9 ft aluminum tripod with 2 attachment points on the head',
  '**Tripod Systems:** The TP7 is the tripod in the French Creek S50G-7, R50G-TP7, and S50G-M7 systems and their stainless steel versions',
  '**Sold Separately:** R50 series 3-way rescue lifelines and MW series work winches'],
 apps=[('h3','[H2] Confined Space Tripod Uses'),
  ('p','A tripod puts the anchor point directly above a vertical opening, where a worker is lowered in and brought back out.'),
  ('p','Typical uses include:'),
  ('b1','**Utilities and public works:** Manholes, sewer lines, and water and electrical vaults'),
  ('b1','**Industrial plants and refineries:** Tanks, pits, and silos'),
  ('b1','**Construction:** Shafts and below-grade vaults on job sites'),
  ('b1','**Fire and rescue teams:** Non-entry rescue from vertical confined spaces'),
  ('b1','**Correctional and institutional facilities:** Maintenance access to tanks, pits, and vaults'),
  EXPLORE],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is a confined space tripod used for?**'),
  ('p','It is a portable overhead anchor for a manhole or other vertical opening. A 3-way rescue lifeline or a winch mounts on the tripod, so the attendant can protect, raise, and lower a worker without going into the space.'),
  ('p','**What do the 5,000 lb and 350 lb ratings mean?**'),
  ('p','French Creek lists both. The tripod is designed to withstand 5,000 lbs of vertical load, and its weight capacity is 350 lbs. Always stay within the lowest rating of the tripod, lifeline, and winch you use together.'),
  ('p','**Should I choose the 7 ft TP7 or the 9 ft TP9?**'),
  ('p','Both have the same 2-point head. The TP9 gives more height above the opening, for example when a worker must be lifted over a raised rim or hatch. The shorter TP7 fits where overhead room is limited.'),
  ('p','**What else do I need with the tripod?**'),
  ('p','Add a 3-way rescue lifeline such as the French Creek R50G for fall protection and retrieval, and a work winch such as the MW50G if you need a second line. The S50G-M7 system includes all three.')],
 mt='French Creek 7-Foot Confined Space Tripod – TP7 at Anchortex',
 cur_mt='French Creek TP7 7-foot Confined Space Rescue Tripod | Anchortex',
 md='French Creek TP7 is a 7 ft aluminum confined space tripod with telescoping legs, a 2-point steel head, and a 350 lb weight capacity for entry and rescue. Shop Anchortex.',
 cur_md='Low prices and fast shipping on French Creek Productions confined space rescue and fall protection gear and other top workplace safety and PPE brands.',
 notes=[
  'Keywords: Ricky\'s primary "confined space tripod" is in the H1, the first sentence, an FAQ, the meta title, and the meta description. The current H1 says "Confined Space Rescue Tripod", which is Ricky\'s primary for the TP9 page, so I took "Rescue" out of the TP7 H1. "7 foot tripod" is the R50G-TP7 primary, so the H1 says "7-Foot Aluminum ... Tripod" with words in between.',
  'Ratings: shown as French Creek lists them (your answer: "yes"): designed to withstand 5,000 lbs of vertical load, weight capacity 350 lbs.',
  'WEIGHT: 42 lbs comes from our current page. French Creek does not publish the tripod weight. The variant shipping weight is 37 lbs, which is less than the tripod itself. What weight should we use? (The French Creek worksheet has no weight column.)',
  'Made in the USA: our current S50G-M7 page says this for the TP7, R50G, and MW50G. The French Creek product pages do not say it (the company is in Franklin, Pennsylvania). OK to keep?',
  'Standards: the French Creek TP7 page lists "OSHA, ANSI Z359.1-2007". I used it as listed.',
  'Price: $581.89, compare-at $612.52 (= worksheet 2026 price list MSRP). No change. (On December 8 the price was $619.20.)',
  'Images: one small image (195×260). French Creek has a TP7 setup video on YouTube (https://youtu.be/yVgFzllX_nc). The "Tripod Systems Sell Sheet" link on the French Creek TP7 page is empty; I used the Tripod Systems flyer that retailers link to. Would you like more photos?',
  'Removed from the current description: "TP Series" naming and the "French Creek Productions ... FCP" paragraph (replaced by the About French Creek section).',
  'Collection link: the Explore line uses "Confined Space Rescue Equipment" as the link text, which is the collection\'s primary keyword, so the link supports the collection page.'])

add(key='s50gm7',tab='S50G-M7 - French Creek Confined Space Rescue Kit',
 short='S50G-M7: French Creek Confined Space Rescue Kit with Tripod, 3-Way Lifeline, and Winch',
 handle='french-creek-s50g-m7-confined-space-rescue-system-w-tripod-rescue-lifeline-winch',
 src=[FCS+'s50g-m7/'],
 specs=[('R50 tech sheet','https://fcsafety.com/wp-content/uploads/2023/07/R50-Self-Retracting-Lifelines-Techsheet-Tech-Sheet-2023.pdf'),('MW50/MW100 tech sheet','https://fcsafety.com/wp-content/uploads/2026/07/MW50-MW100-REV.pdf'),('Tripod Systems flyer','https://cdn.shopify.com/s/files/1/2519/5508/files/Tripod-Systems-Flyer.pdf')],
 primary='confined space rescue kit',
 kw='Primary: confined space rescue kit (150/mo, KD0). Secondary: confined space rescue system (50). Ricky\'s note: complete kit (tripod, lifeline, winch); second biggest Shopping product ($2,778, Aug-Nov).',
 kwlist=['confined space rescue kit','confined space rescue system','3-way rescue lifeline','work winch','galvanized steel wire rope'],
 h1='French Creek Confined Space Rescue Kit with Tripod, 3-Way Lifeline, and Winch – S50G-M7',
 cur_h1='French Creek S50G-M7 Confined Space Rescue System with Tripod, Rescue Lifeline & Winch',
 sub='Complete Confined Space Rescue System: TP7 7-Foot Aluminum Tripod, R50G 3-Way Rescue Lifeline, and MW50G Work Winch with Galvanized Steel Rope',
 cur_sub='French Creek Production S50G-M7',
 intro=['The **French Creek S50G-M7** is a confined space rescue kit that combines a TP7 7-foot aluminum tripod, an R50G 3-way rescue lifeline, and an MW50G work winch in one order. The lifeline protects the entrant from a fall and lets the attendant raise or lower them, and the winch adds a second line for raising and lowering.',
  'Both lines use 50 ft of 3/16” galvanized steel wire rope. The tripod is designed to withstand 5,000 lbs of vertical load and has a 350 lb weight capacity, with telescoping aluminum legs, non-slip rubber safety shoes, and a steel head with 2 attachment points. The lifeline has a load indicating swivel snap hook, and the winch has a swivel snap hook.'],
 bullets=['**Kit Includes:** TP7 7 ft aluminum tripod, R50G 3-way rescue lifeline, and MW50G work winch',
  '**Tripod:** 7 ft, with telescoping and locking aluminum legs, a safety chain, non-slip rubber safety shoes, and 2 attachment points on the steel head',
  '**Tripod Strength:** Designed to withstand 5,000 lbs of vertical load',
  '**System Weight Capacity:** 350 lbs',
  '**3-Way Rescue Lifeline (R50G):** Self-retracting lifeline that arrests a fall and switches to retrieval mode to raise or lower the worker, with a cast aluminum housing, dual internal inertia braking system, and a friction brake that stops the crank from free-wheeling',
  '**Work Winch (MW50G):** Steel frame and drum, with a friction brake that keeps the winch from free-wheeling under load',
  '**Rope:** 50 ft of 3/16” galvanized steel wire rope on both the lifeline and the winch (tensile strength 4,200 lbs)',
  '**Gear Ratio:** 5.1:1 on the lifeline and the winch',
  '**Hardware:** The lifeline and the winch each come with a mounting bracket for French Creek tripods, a #45 split pulley, and a carabiner',
  '**User Capacity:** 130 to 310 lbs under ANSI, 350 lbs under OSHA',
  '**Standards:** OSHA 1926.502 and 1910.66, ANSI Z359.1-2007',
  '**Country of Manufacture:** Made in the USA'],
 models=['**S50G-M7:** Galvanized steel wire rope on the lifeline and the winch (this product)',
  '**S50SS-M7:** Stainless steel wire rope on the lifeline and the winch',
  '**Without the Winch:** S50G-7 (tripod and 3-way lifeline) and R50G-TP7 (tripod, 3-way lifeline, and carry bag)',
  '**Also Sold Separately:** TP7 and TP9 tripods, R50 series 3-way lifelines, and MW series work winches'],
 apps=[('h3','[H2] Where a Confined Space Rescue Kit Is Used'),
  ('p','A tripod kit like the S50G-M7 is set up for non-entry rescue: if a worker is hurt or overcome inside a vertical space, the attendant brings them out without anyone else going in.'),
  ('p','Typical uses include:'),
  ('b1','**Water, sewer, and utility crews:** Manhole and vault entries'),
  ('b1','**Industrial maintenance:** Tank, pit, and silo entries'),
  ('b1','**Construction:** Shafts and below-grade structures'),
  ('b1','**Fire departments and rescue teams:** A ready-to-use rescue setup for vertical confined spaces'),
  ('b1','**Facility maintenance teams:** Including correctional and institutional facilities'),
  EXPLORE],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is included in this confined space rescue kit?**'),
  ('p','A TP7 7 ft aluminum tripod, an R50G 3-way rescue lifeline, and an MW50G work winch, each line with 50 ft of galvanized steel wire rope. The lifeline and winch each come with a mounting bracket, a #45 split pulley, and a carabiner. A harness is not included.'),
  ('p','**What does the 3-way lifeline do?**'),
  ('p','It works as a self-retracting lifeline while the worker moves, locks to arrest a fall, and can then be switched to retrieval mode so the attendant raises or lowers the worker with the crank.'),
  ('p','**Why does the kit include a winch as well?**'),
  ('p','The MW50G gives the tripod a second line for raising and lowering. French Creek rates the MW winches for 350 lbs of personnel or 500 lbs of materials under OSHA, and 130 to 310 lbs under ANSI.'),
  ('p','**What is the difference between the S50G-M7 and the S50SS-M7?**'),
  ('p','The S50G-M7 uses galvanized steel wire rope. The S50SS-M7 uses stainless steel wire rope on both the lifeline and the winch, for wet or corrosive sites.')],
 mt='French Creek Confined Space Rescue Kit – S50G-M7 at Anchortex',
 cur_mt='French Creek S50G-M7 Confined Space Rescue System with Tripod, Rescue Lifeline & Winch | Anchortex',
 md='French Creek S50G-M7 is a confined space rescue kit with a TP7 aluminum tripod, an R50G 3-way rescue lifeline, and an MW50G winch, both with 50 ft galvanized rope. Shop Anchortex.',
 cur_md='Low prices and fast shipping on French Creek Productions confined space rescue and fall protection gear and other top workplace safety and PPE brands.',
 notes=[
  'Keywords: Ricky\'s primary "confined space rescue kit" is in the H1, the first sentence, an FAQ, the meta title, and the meta description. The secondary "confined space rescue system" is in the subtitle. French Creek calls this a "Confined Space Tripod System", but "confined space tripod" is the TP7 primary and "tripod rescue system" is the S50G-7 primary, so neither phrase is used here.',
  'Rope: both the lifeline and the winch use galvanized steel wire rope (your answer: "G" means galvanized for both ropes). The French Creek S50G-M7 page now also says galvanized for both (checked December 9).',
  'Capacity: 130 to 310 lbs under ANSI and 350 lbs under OSHA, from the R50 and MW tech sheets and your answer. The system page lists a 350 lb weight capacity.',
  'Standards: the French Creek system page lists OSHA 1926.502, 1910.66, ANSI Z359.1-2007, which I used. The R50 tech sheet (2023) lists ANSI Z359.14-2021 for the lifeline. Should we add it?',
  'Winch name: French Creek calls the MW50G a "Material Work Winch", but its tech sheet also gives a personnel capacity (350 lbs under OSHA). I called it a "work winch" and stated both ratings in the FAQ. OK?',
  'WEIGHT: the variant shipping weight is 37 lbs (the placeholder used on most French Creek products). French Creek does not publish a kit weight; one retailer (PK Safety) lists 60.5 lbs. What weight should we use?',
  'Made in the USA: from our current page (all three parts). The French Creek pages do not say it. OK to keep?',
  'Price: $3,023.35, compare-at $3,182.47 (= worksheet MSRP from customer service). No change. (On December 8 the price was $2,778.30.)',
  'Images: one image (400×600). Would you like more photos (for example the tripod set up with both units)?',
  'Removed from the current description: "fall protection kit" wording and the three underlined component lists, which repeat the separate product pages word for word.'])

add(key='r50g',tab='R50G - French Creek 3-Way Confined Space Lifeline',
 short='R50G: French Creek 3-Way Confined Space Lifeline',
 handle='french-creek-r50g-r50-series-lifeline-w-50-feet-galvanized-steel-rope',
 src=[FCS+'self-retracting-lifelines-r50g/'],
 specs=[('R50 tech sheet','https://fcsafety.com/wp-content/uploads/2023/07/R50-Self-Retracting-Lifelines-Techsheet-Tech-Sheet-2023.pdf')],
 primary='confined space lifeline',
 kw='Primary: confined space lifeline (20/mo, KD0). Secondary: rescue lifeline (10). Ricky\'s note: top Shopping product ($3,189, Aug-Nov); CPC $6.00, the highest in the set.',
 kwlist=['confined space lifeline','rescue lifeline','self-retracting lifeline','3-way','retrieval'],
 h1='French Creek 3-Way Confined Space Lifeline with 50 Ft Galvanized Steel Rope – R50G',
 cur_h1='French Creek R50G R50 Series Lifeline with 50 Feet Galvanized Steel Rope',
 sub='R50 Series Self-Retracting Rescue Lifeline That Arrests a Fall, Then Raises or Lowers the Worker',
 cur_sub='French Creek Production R50G',
 intro=['The **French Creek R50G** is a 3-way confined space lifeline: a self-retracting lifeline that arrests a fall, then switches to retrieval mode so the attendant can raise or lower the worker to safety. It mounts on a French Creek tripod, davit, or quadpod and carries 50 ft of 3/16” galvanized steel wire rope.',
  'If the worker slips or falls, the dual internal inertia braking system locks the line, and the maximum fall arrest force is 900 lbs. A friction brake keeps the crank handle from free-wheeling under load, and the load indicating swivel snap hook shows when the unit has arrested a fall. The lightweight cast aluminum housing has a steel mounting bracket, and a #45 split pulley and carabiner are included.'],
 bullets=['**Function:** 3-way device for fall arrest, raising, and lowering (rescue and retrieval)',
  '**Lifeline:** 50 ft of 3/16” galvanized steel wire rope, tensile strength 4,200 lbs',
  '**Housing:** Cast aluminum, with an aluminum rope drum',
  '**Internal Parts:** Bronze brake pawls and a stainless steel main spring and fasteners',
  '**Braking:** Dual internal inertia braking system, internal energy absorption system, and a friction brake on the crank',
  '**Maximum Fall Arrest Force:** 900 lbs',
  '**Gear Ratio:** 5.1:1',
  '**Capacity:** 130 to 310 lbs under ANSI, 350 lbs under OSHA',
  '**Snap Hook:** Load indicating, self-locking swivel snap hook with a visual impact indicator (alloy steel, ¾” gate)',
  '**Carabiner:** Alloy steel, 1” gate, 3,600 lb gate strength, 5,000 lb minimum tensile strength',
  '**Includes:** Steel mounting bracket for French Creek tripods, davits, and quadpods, a #45 split pulley, and a carabiner',
  '**Standards:** ANSI Z359.14-2021, OSHA 1926.502 and 1910.66',
  '**Country of Manufacture:** Made in the USA'],
 models=['**R50G:** 50 ft galvanized steel wire rope (this product)',
  '**R50SS:** 50 ft stainless steel wire rope (tensile strength 3,600 lbs)',
  '**R50T:** 50 ft Technora® synthetic rope (tensile strength 5,600 lbs)',
  '**Tripod Systems with the R50G:** S50G-7 (with a TP7 tripod), R50G-TP7 (with a TP7 tripod and carry bag), and S50G-M7 (with a TP7 tripod and MW50G work winch)'],
 apps=[('h3','[H2] Confined Space Lifeline Uses'),
  ('p','A 3-way lifeline is the main safety line for a worker going into a vertical confined space, and the line the attendant uses to bring them out.'),
  ('p','Typical uses include:'),
  ('b1','**Manholes and sewers:** Entries by water, sewer, and public works crews'),
  ('b1','**Tanks and vessels:** Cleaning, inspection, and repair'),
  ('b1','**Utility vaults:** Electrical, gas, and telecom vaults'),
  ('b1','**Silos, pits, and shafts:** Industrial plants and construction sites'),
  ('b1','**Rescue teams:** Non-entry rescue and retrieval'),
  EXPLORE],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What does 3-way mean on a confined space lifeline?**'),
  ('p','The R50G does three jobs. It works as a self-retracting lifeline that arrests a fall, it raises a worker, and it lowers a worker. After a fall, the attendant switches it to retrieval mode and uses the crank.'),
  ('p','**What is the weight capacity of the R50G?**'),
  ('p','130 to 310 lbs under ANSI and 350 lbs under OSHA. Which one applies depends on whether ANSI or OSHA rules cover your application.'),
  ('p','**Which rope should I choose?**'),
  ('p','Galvanized steel wire rope (R50G) is used in the standard French Creek tripod systems. Stainless steel (R50SS) suits wet or corrosive sites, and Technora® synthetic rope (R50T) has the highest tensile strength of the three, 5,600 lbs.'),
  ('p','**What does the rescue lifeline mount on?**'),
  ('p','Its steel bracket fits French Creek tripods, davit systems, and quadpods. At Anchortex it pairs with the French Creek TP7 and TP9 aluminum tripods.')],
 mt='French Creek 3-Way Confined Space Lifeline – R50G at Anchortex',
 cur_mt='French Creek R50G R50 Series Lifeline with 50 Feet Galvanized Steel Rope | Anchortex',
 md='French Creek R50G is a 3-way confined space lifeline with 50 ft of galvanized steel rope that arrests a fall, then raises or lowers the worker for rescue. Shop Anchortex.',
 cur_md='Low prices and fast shipping on French Creek Productions confined space rescue and fall protection gear and other top workplace safety and PPE brands.',
 notes=[
  'Keywords: Ricky\'s primary "confined space lifeline" is in the H1, the first sentence, an FAQ, the meta title, and the meta description. The secondary "rescue lifeline" is in the subtitle and an FAQ. Retailers call it a "Rescue SRL" or "Self Retracting Lifeline", which is in the subtitle and intro.',
  'Capacity: 130 to 310 lbs under ANSI and 350 lbs under OSHA (your answer and the R50 tech sheet). The FAQ uses your wording.',
  'Standards: the R50 tech sheet (2023) lists ANSI Z359.14-2021 and OSHA 1926-502, 1910.66. The French Creek R50G web page lists no standard. I used the tech sheet.',
  'Left out: "Maximum fall dist. 545 inches" from the tech sheet (unclear what it measures).',
  'Davits and quadpods: the R50G bracket fits French Creek tripods, davits, and quadpods (tech sheet). We sell only the French Creek tripods, so the FAQ pairs it with the TP7 and TP9.',
  'WEIGHT: the variant shipping weight is 37 lbs (placeholder). French Creek does not publish the unit weight; one retailer (PK Safety) lists 32 lbs. What weight should we use?',
  'Made in the USA: from our current S50G-M7 page. The French Creek pages do not say it. OK to keep?',
  'Price: $2,008.84, compare-at $2,114.56 (= worksheet 2026 price list MSRP). No change. (On December 8 the price was $1,594.30.)',
  'Current description: the first sentence is repeated as the first bullet, and it says "FcP". Both fixed.',
  'Images: one small image (200×300). Would you like more photos?'])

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
    p+=d['apps']+d['faq']+FC_SERIES+FC_ABOUT
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}")]
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in d['notes']]
    return p
def ccontent(d):
    c=[('h1','Collection: '+d['h1']),('p',f"**Collection URL:** [{d['url']}]({d['url']})"),('p','**Keywords (Ricky\'s sheet):** '+d['kw']),
       ('h2','Recommended H1'),('p',f"**H1 (collection title):** {d['h1']}"),('p',f"**Current H1:** {d['cur_h1']}"),
       ('h2','Revised Collection Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    for k,t in d['body']: c.append(('h3','[H2] '+t) if k=='h2' else ('b1',t) if k=='b' else ('p',t))
    c+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}"),
        ('h2','Notes and Questions')]+[('n1',n) for n in d['notes']]
    return c
PAGES=[(COLL,ccontent(COLL))]+[(d,pcontent(d)) for d in P]

def norm(s): return re.sub(r'[\s\-–]+',' ',re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('*','').lower())
def strip_links(s): return re.sub(r'\[([^\]]+)\]\([^)]+\)','',s)
def checks():
    for d,c in PAGES:
        s=json.dumps(c,ensure_ascii=False); e=[]
        if '—' in s: e.append('EMDASH')
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith('Shop Anchortex.') or not d['mt'].endswith(' at Anchortex'): e.append('ANCHORTEX')
        if d['key']!='hub':
            if not d['md'].startswith('French Creek '): e.append('MD brand first')
            if d['h1'].count('–')!=1 or not d['h1'].startswith('French Creek '): e.append('H1')
            if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        if re.search(r'\binch',d['md']+d['mt']): e.append('INCH')
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if '–' in t and not (t.startswith(('**H1:**','**Current','**Meta title')) or re.match(r'\*\*[A-Z0-9][^*]* – [^*]*:\*\*',t)): e.append('ENDASH:'+t[:50])
            if re.search(r'\d"',t) and k!='n1': e.append('STRAIGHTQ:'+t[:50])
            if t.rstrip().endswith('.') and k=='b1': e.append('BULLETDOT:'+t[:40])
            if k!='n1' and re.search(r'anchortex\.com/products/',t) and not t.startswith('**Product URL'): e.append('PRODUCTLINK:'+t[:40])
        # body text that a visitor sees (no doc labels, no notes, no link anchors)
        body=[t for k,t in c if k!='n1' and not t.startswith(('**Keywords','**Current','**Product URL','**Manufacturer','**Spec','**Collection URL','**Meta','Headings marked'))]
        vis=norm(' '.join(strip_links(t) for t in body)+' '+d['mt']+' '+d['md'])
        k=d['primary']
        heads=norm(' '.join(t for kk,t in c if kk=='h3'))
        if d['key']=='hub':
            first=norm(d['body'][1][1]).split('. ')[0]; faq=norm(' '.join(t for kk,t in d['body'] if kk=='p'))
            pl={'H1':k in norm(d['h1']),'first':k in first,'heading':k in heads,'FAQ':k in faq,'MT':k in norm(d['mt']),'MD':k in norm(d['md'])}
        else:
            first=norm(d['intro'][0]).split('. ')[0]; faq=norm(' '.join(t for _,t in d['faq']))
            pl={'H1':k in norm(d['h1']),'first':k in first,'heading':k in heads,'FAQ':k in faq,'MT':k in norm(d['mt']),'MD':k in norm(d['md']),'sub':k in norm(d['sub'])}
        need=['MT','MD','FAQ','heading']
        if not((pl['H1'] or pl['first']) and all(pl[x] for x in need)): e.append('KW-PLACEMENT')
        for kk,pk in PRIMARY.items():
            if kk!=d['key'] and norm(pk) in vis: e.append(f'CANNIBAL {pk!r}')
        if d['key']=='hub':
            for a in AVOID_HUB:
                if a in norm(' '.join(strip_links(t) for t in body)+' '+d['h1']+' '+d['mt']+' '+d['md']): e.append('AMERIC-TERM '+a)
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok')
        print('   ',pl,{x:vis.count(norm(x)) for x in d['kwlist']})
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read())
        i=int(sys.argv[2]); tid=sys.argv[3]
        R,txt=build(tid,PAGES[i][1]); out=os.path.join(HERE,f'req_fc{i}.json')
        json.dump(R,open(out,'w'),ensure_ascii=False); print(out,len(R),len(json.dumps(R)))
    else: checks()
