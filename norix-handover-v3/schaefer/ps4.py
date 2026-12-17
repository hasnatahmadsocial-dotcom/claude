# Schaefer batch 4 (Dec 17, 2026): the last 2 pages (on hold until now): 36DF / 36DF-3 (merged phase pair) and
# Twister pedestal TW20W-PRB / TW24W-PRB / TW30W-PRB (merged, your "Ok" to 2 Twister pages). Copy doc 1lnef5yUxgavMtouMhJ2vcsr_8eFl7URM383ttLVSNE4.
# Both families are NOT in Pinnacle's product list (Questions tab: still available?); written so they are ready.
# Sources: spec sheets linked on our pages (schaefer/pdf), Pinnacle 2022 catalog (pdf_m/catalog2022.txt), Pinnacle photo
# library (hires/galleries.json), live pages (schaefer/live), Ricky's KW Research tab (Dec 11), Google results checked Dec 17
# (pedestal fan, oscillating pedestal fan, 24 inch pedestal fan, industrial circulation fan).
# Checks: python3 -I ps4.py      Build: python3 -I ps4.py build <i> <tabId>  -> req4_<i>.json
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
_a4=sys.argv; sys.argv=[_a4[0]]
exec(open(os.path.join(HERE,'ps3.py')).read().rsplit("\nif __name__",1)[0])
sys.argv=_a4

P4=[]
def add4(**k): P4.append(k)
HOLD='ON THE QUESTION LIST: {m} {v} not in Pinnacle\'s current product list (Questions tab: "Still available?"). I wrote this tab so it is ready. If Pinnacle says {p} discontinued, we can skip it and redirect the {n}.'

# ---------------- 1 36DF / 36DF-3 (merged) ----------------
add4(key='36df',own=['36df'],brand='Schaefer',tab='36DF / 36DF-3 - Schaefer 36” Direct Flow Fan',
 short='36DF / 36DF-3: Schaefer 36” Direct Flow Circulation Fan',
 handle='schaefer-36df-36-inch-direct-flow-circulation-fan',
 merge_urls=[A+'schaefer-36df-3-36-inch-direct-flow-circulation-fan'],
 src=[('36DF spec sheet',CDN+'Schaefer_Ventilation_-_36DF.pdf'),('36DF-3 spec sheet',CDN+'Schaefer_Ventilation_-_36DF-3.pdf')],
 kw='Primary: industrial circulation fan (20/mo; CPC $2.50). Secondary: schaefer 36df (0-10). 36DF-3 page: primary schaefer 36df-3 (0), with industrial circulation fan as support only (Ricky: "Variant of the 36DF").',
 primary='industrial circulation fan', kwlist=['schaefer 36df','36df-3'],
 h1='Schaefer 36” Direct Flow Industrial Circulation Fan with Ceiling Mount – 36DF / 36DF-3',
 cur_h1='Schaefer 36DF 36" Direct Flow Circulation Fan (36DF-3 page: Schaefer 36DF-3 36" Direct Flow Circulation Fan)',
 sub='13,140 CFM Livestock Cooling Fan with a Narrow Airflow Pattern, ½ HP TEAO Motor, and Ceiling Mount, Single-Phase or Three-Phase',
 cur_sub='Schaefer Ventilation Equipment 36" Direct Flow Circulation Fan - 36DF (36DF-3 page: "..., 3 Phase - 36DF-3")',
 intro=['The **Schaefer 36DF** is a 36” direct flow industrial circulation fan made to cool cows and other livestock. Its narrow airflow pattern sends a high volume of fast-moving air a long way down a barn, and it comes with a single-phase motor (36DF) or a three-phase motor (Schaefer 36DF-3).',
  'A thermally protected ½ HP TEAO motor is matched to three galvanized steel blades. The steel guards are dipped in zinc and powder coated against corrosion, and they open easily for cleaning or blade replacement. The fan hangs from the ceiling on the steel mount, which is included.'],
 bullets=['**Diameter:** 36”',
  '**Airflow:** 13,140 CFM (36DF) or 12,970 CFM (36DF-3), free air',
  '**Motor:** ½ HP, direct drive, TEAO (totally enclosed air over), thermally protected, 1 speed',
  '**Maximum Speed:** 825 RPM',
  '**Electrical:** 36DF 115/230V, single phase, 60 Hz, 7/3.5 amps; 36DF-3 230/460V, three phase, 60/50 Hz, 2.3/1.2 amps',
  '**Efficiency:** 23.8 CFM/watt (36DF) or 25.9 CFM/watt (36DF-3), free air',
  '**Blades:** 3 galvanized steel blades',
  '**Guards:** White powder-coated steel, dipped in zinc, ½” to 1” spacing (UL 507), easy to open',
  '**Mount:** Powder-coated steel ceiling mount included (VS36FMT)',
  '**Cord:** Not included',
  '**Speed Control:** Not speed control or VFD compatible',
  '**Performance Testing:** BESS Lab tests 8058 (36DF) and 8057 (36DF-3)',
  '**Weight:** 65 lb (36DF) or 60 lb (36DF-3)',
  '**Warranty:** Two years',
  '**Country of Manufacture:** Made in the USA'],
 models=['**36DF – Single Phase:** 115/230V, 7/3.5 amps, 13,140 CFM',
  '**36DF-3 – Three Phase:** 230/460V, 2.3/1.2 amps, 12,970 CFM',
  '**Both models:** White guards, ceiling mount included'],
 apps=[('h3','[H2] Applications'),
  ('p','Schaefer builds the 36DF for livestock buildings, where a narrow, fast airstream reaches animals far from the fan. Typical uses include:'),
  ('b1','**Dairy barns:** Cooling cows to reduce heat stress'),
  ('b1','**Livestock buildings:** Air movement for other animals in hot weather'),
  ('b1','**Long, narrow buildings:** Moving air down an alley or row, where a wide airflow pattern would not reach'),
  ('b1','**Agricultural buildings:** Steady air movement in large, hot spaces'),
  ('p',f"Explore Anchortex's {HUBL} collection for wide-pattern ceiling fans, panel fans, and models with OSHA guards.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is a direct flow fan?**'),('p','Schaefer\'s name for a circulation fan with a narrow airflow pattern. The air stays in a tight, fast stream instead of spreading out, so it reaches farther. That makes the 36DF a good industrial circulation fan for long barns.'),
  ('p','**What is the difference between the Schaefer 36DF and the 36DF-3?**'),('p','The motor. The 36DF runs on single-phase 115/230V power and moves 13,140 CFM. The 36DF-3 runs on three-phase 230/460V power and moves 12,970 CFM. Both are ½ HP, with the same guards, blades, and mount.'),
  ('p','**Is the 36DF OSHA compliant?**'),('p','The 36DF has safety-spaced guards (½” to 1”, UL 507), not OSHA guards. '+OSHA_RULE+' Mount the 36DF at least 7 feet up, or choose a model with OSHA guards for fans at working height.'),
  ('p','**Does it come with a cord and mount?**'),('p','The ceiling mount is included. The cord is not, so plan for wiring when you install the fan.')],
 series=SCH_ABOUT,
 mt='Schaefer 36” Industrial Circulation Fan - 36DF at Anchortex',
 cur_mt='Schaefer 36DF 36" Direct Flow Circulation Fan | Anchortex (36DF-3 page: similar)',
 md='Schaefer 36DF is a 36” direct flow industrial circulation fan with 13,140 CFM, a ½ HP TEAO motor, and a ceiling mount, in single-phase or three-phase (36DF-3). Shop Anchortex.',
 cur_md='Low prices and fast shipping on Schaefer Ventilation equipment as well as other top brands of workplace safety gear and PPE. (Same on the 36DF-3 page.)',
 notes=[HOLD.format(m='The 36DF and 36DF-3',v='are',p='they are',n='two URLs to the fans collection'),
  'Keywords: Ricky\'s primary "industrial circulation fan" is in the H1, the first sentence, an FAQ, the meta title, and the meta description. "Schaefer 36DF" is in the intro and an FAQ, and "Schaefer 36DF-3" (the 36DF-3 page primary) is in the intro; 36DF-3 is also in the H1 and the meta description. No other page\'s primary is used (for example "36 inch fan" on the CFO page, "36 inch industrial fan" on the VK36, "direct drive fan" on the 363P12DD).',
  'Results page (checked Dec 17): "industrial circulation fan" shows industrial air circulators and floor fans (Hunter Industrial, Greenheck, Zoro, Sylvane, Global Industrial), so it fits this product.',
  'MERGE (approved, one of the 9 phase pairs): keep the 36DF URL, add the 36DF-3 as a variant, and redirect the 36DF-3 URL. Option "Model": "36DF - Single Phase, 115/230V" (S601560, $579.20) and "36DF-3 - Three Phase, 230/460V" (S601561, $622.90). Prices unchanged. New SKUs (one SKU for the merged product, as you asked): 36DF S601560-1, 36DF-3 S601560-2. The 36DF handle still fits, so no new handle.',
  'Specs: 36DF and 36DF-3 spec sheets (linked on our pages): 13,140 / 12,970 CFM, ½ HP, TEAO, thermally protected, 1 speed, maximum 825 RPM, volts and amps, 60 / 60-50 Hz, 23.8 / 25.9 CFM per watt, galvanized steel blades (3), white powder-coated steel guards (½” to 1”, UL 507), ceiling mount included (VS36FMT), cord not included, not speed control or VFD compatible, BESS Lab tests 8058 / 8057, 65 / 60 lb, two-year warranty, made in the USA.',
  'Speed control: the 2022 catalog marks the 36DF "single-phase speed control compatible", but the spec sheet says not speed control compatible. I followed the spec sheet, as on the VK36.',
  'Mount: your VK36 marks struck "19in T-shaped " and " that comes with it" from the intro, so the intro here only says the mount is included; the bullet gives the mount model (VS36FMT). The new H1 adds "Ceiling Mount" (Schaefer: mount type ceiling).',
  'Left out: "Ships fully assembled, available unassembled for high packing density and low shipping cost" (we sell only the assembled fan) and "Powerful" (marketing). The spec sheets\' air velocity figures (920 / 960) have no unit, so they are left out.',
  'Weights: live 255 lb (placeholder) on both pages. Spec weights 65 lb (36DF) and 60 lb (36DF-3); the 2022 catalog gives 70 lb for both. Shipping size 41×41×18 in (spec sheets). Not in Pinnacle\'s product list, so no shipping weight.',
  'Photos: both pages have one 300×300 image. The 36DF is not in Pinnacle\'s photo library, so I found no photo of at least 500×500. Keep both images.',
  'Prices: no compare-at on either page. No change.'])

# ---------------- 2 Twister pedestal TW-PRB (merged) ----------------
add4(key='twprb',own=['tw20wprb','tw24wprb','tw30wprb'],brand='Schaefer',tab='TW-PRB - Schaefer Twister Oscillating Pedestal Fan',
 short='TW20W-PRB / TW24W-PRB / TW30W-PRB: Schaefer Twister Oscillating Pedestal Fans (Merged Page)',
 handle='schaefer-twister-tw20w-prb-20-inch-osha-pedestal-fan',
 merge_urls=[A+'schaefer-twister-tw24w-prb-24-inch-osha-pedestal-fan',A+'schaefer-twister-tw30w-prb-30-inch-osha-oscillating-circulation-pedestal-fan'],
 src=[('TW20W-PRB spec sheet',CDN+'Schaefer_Ventilation_TW20W-PRB.pdf'),('TW24W-PRB spec sheet',CDN+'Schaefer_Ventilation_TW24W-PRB.pdf'),('TW30W-PRB spec sheet',CDN+'Schaefer_Ventilation_TW30W-PRB.pdf')],
 kw='Merged page, so it carries Ricky\'s keywords for all three pages: pedestal fan (11,000/mo, KD2; TW20W-PRB page), oscillating pedestal fan (400, KD0; TW30W-PRB page), 24 inch pedestal fan (40, KD0; TW24W-PRB page), and schaefer tw20w, tw24w, tw30w (0, not indexed). Ricky\'s notes: "pedestal fan" is a big term whose parent topic is floor fan, so check the results page before committing the H1; "oscillating pedestal fan" parent topic is black oscillating fan.',
 primary='oscillating pedestal fan', kwlist=['pedestal fan','24 inch pedestal fan','schaefer twister','tw20w','tw24w','tw30w'],
 h1='Schaefer Twister Oscillating Pedestal Fan with OSHA Guards, 20” to 30” – TW20W-PRB / TW24W-PRB / TW30W-PRB',
 cur_h1='Schaefer Twister 20" Oscillating OSHA Pedestal Fan - TW20W-PRB, TW20B-PRB (TW24 page: Schaefer Twister TW24W-PRB 24" OSHA Pedestal Fan; TW30 page: Schaefer Twister TW30W-PRB 30" OSHA Oscillating Circulation Pedestal Fan - White (TW30W-PRB) or Black (TW30B-PRB))',
 sub='2-Speed Twister Fan on a Round Black Pedestal with 90° Oscillation, OSHA Guards, and a 10 ft Cord, in 20”, 24”, or 30”, White or Black',
 cur_sub='Schaefer Ventilation Equipment TW20W-PRB (White), TW20B-PRB (Black) 20" OSHA Oscillating Circulation Pedestal Fan (TW24 and TW30 pages: similar)',
 intro=['The **Schaefer Twister pedestal fan** is an oscillating pedestal fan for workstations, aisles, and assembly lines: a Twister fan head with OSHA guards on a round black pedestal. It comes in three sizes, 20” (TW20W-PRB / TW20B-PRB), 24” (TW24W-PRB / TW24B-PRB), and 30” (TW30W-PRB / TW30B-PRB), with a white (W) or black (B) fan head.',
  'The head sweeps through 90° and tilts 45° up or down, driven by an oscillating motor with metal gears. Every size has a 2-speed motor on standard 115V power, a 10 ft cord with the switch on the fan, and powder-coated steel guards. The pedestal stands on the floor, so the fan can be moved to where people are working.'],
 bullets=['**Sizes:** 20”, 24”, or 30”',
  '**Airflow (high/low):** 4,100/3,400 CFM (20”), 5,400/4,900 CFM (24”), 9,600/8,500 CFM (30”)',
  '**Oscillation:** 90° total, with 45° of fan head tilt up or down',
  '**Motor:** 2 speeds, direct drive; ¼ HP (20”, 24”) or ½ HP (30”)',
  '**Electrical:** 115V, 60 Hz; 3.0 amps (20”, 24”) or 5.9 amps (30”)',
  '**Guards:** Powder-coated steel OSHA guards, ½” spacing',
  '**Blades:** 3 aluminum blades',
  '**Pedestal:** Round pedestal, black, included',
  '**Cord and Switch:** 10 ft cord, wired; switch on the fan',
  '**Speed Control:** Not speed control or VFD compatible',
  '**Sound Level:** 63.5 dBA (20”), 64 dBA (24”), 71 dBA (30”) at 10 ft',
  '**Warranty:** Two years',
  '**Country of Manufacture:** Assembled in the USA'],
 models=['**TW20W-PRB / TW20B-PRB – 20”:** White or black fan head, ¼ HP, 4,100 CFM',
  '**TW24W-PRB / TW24B-PRB – 24”:** White or black fan head, ¼ HP, 5,400 CFM',
  '**TW30W-PRB / TW30B-PRB – 30”:** White or black fan head, ½ HP, 9,600 CFM',
  '**Twister Fan Heads:** The same fans without the pedestal, for wall mounting (TW20, TW24, and TW30, sold separately)'],
 apps=[('h3','[H2] Applications'),
  ('p','A pedestal puts the fan at working height, and the sweeping head spreads the air over several people at once. Schaefer rates the Twister for cooling up to 4,000 square feet. Typical uses include:'),
  ('b1','**Assembly lines and workstations:** Air moving across several people at once'),
  ('b1','**Warehouses and loading docks:** Cooling aisles, packing tables, and dock doors'),
  ('b1','**Manufacturing plants and shops:** Reducing heat stress near equipment'),
  ('b1','**Commercial and agricultural buildings:** Air movement in large, hot rooms'),
  ('p',f"Explore Anchortex's {HUBL} collection for wall-mount Twister fans, non-oscillating pedestal fans, and mobile fans.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is an oscillating pedestal fan?**'),('p','A floor-standing fan whose head turns from side to side. The Twister turns through 90° and tilts 45° up or down, so one pedestal fan cools a wider area than a fixed fan.'),
  ('p','**Is the Schaefer Twister pedestal fan OSHA compliant?**'),('p',OSHA_YES),
  ('p','**Which size do I need?**'),('p','The 20” and the 24” pedestal fan suit one or two workstations. The 30” size moves the most air, up to 9,600 CFM, for larger areas.'),
  ('p','**Is the pedestal included?**'),('p','Yes. Each model is a Twister fan head on a round black pedestal. For wall mounting, choose the Twister fan head models instead.')],
 series=SCH_ABOUT,
 mt='Schaefer Twister Oscillating Pedestal Fan at Anchortex',
 cur_mt='Schaefer Twister TW20W-PRB 20" OSHA Pedestal Fan | Anchortex (TW24 and TW30 pages: similar)',
 md='Schaefer Twister is an oscillating pedestal fan with OSHA guards, 90° oscillation, 2 speeds, and a 10 ft cord, in 20”, 24”, or 30”, with a white or black fan head. Shop Anchortex.',
 cur_md='Low prices and fast shipping on Schaefer Ventilation equipment as well as other top brands of workplace safety gear and PPE. (Same on all 3 pages.)',
 notes=[HOLD.format(m='The six Twister pedestal models',v='are',p='they are',n='three URLs to the Twister fan head page'),
  'Keywords: Ricky\'s primary for the TW30W-PRB page, "oscillating pedestal fan", is in the H1, the first sentence, an FAQ, the meta title, and the meta description, and it contains the TW20W-PRB page primary "pedestal fan". "24 inch pedestal fan" (the TW24W-PRB page primary) is in an FAQ as "24” pedestal fan". The model names are in the H1, the intro, and the models list.',
  'Results page (checked Dec 17): "pedestal fan" shows household fans and buying guides (Bob Vila, Staples, Target, Best Buy, Dyson); "oscillating pedestal fan" shows home and industrial models (Best Buy, Staples, Zoro, Lowe\'s, Global Industrial); "24 inch pedestal fan" shows industrial models (Hunter Industrial, TPI, Tornado, Global Industrial). So the H1 says "Oscillating Pedestal Fan with OSHA Guards" to describe the product and still contains "pedestal fan". "Industrial pedestal fan" (the 30PFR primary) and "oscillating fan" (the Twister fan head primary) are not used.',
  'MERGE (your "Ok" to 2 Twister pages, TW and TW-PRB): keep the TW20W-PRB page, change its handle to schaefer-twister-oscillating-pedestal-fan with "Create URL redirect" ticked (the old handle says 20-inch), add the 4 TW24 and TW30 variants, and redirect the TW24W-PRB and TW30W-PRB URLs. Options: "Size" (20”, 24”, 30”) and "Color" (White, Black). Prices unchanged: 20” $706.50, 24” $728.50, 30” $855.50. New SKUs (one SKU for the merged product, as you asked; old SKU in brackets): TW20W-PRB S700206-1 (S700206), TW20B-PRB S700206-2 (S700207), TW24W-PRB S700206-3 (S700208-1), TW24B-PRB S700206-4 (S700208-2), TW30W-PRB S700206-5 (S700209-2), TW30B-PRB S700206-6 (S700209-1).',
  'Specs: TW20W-PRB, TW24W-PRB, and TW30W-PRB spec sheets (linked on our pages): CFM high/low, amps (3.0 / 3.0 / 5.9), 115V, 60 Hz, 2 speeds, 10 ft cord wired, switch on the fan, ½” OSHA guards, aluminum blades (3), pedestal mount included, not speed control or VFD compatible, sound level, two-year warranty, assembled in the USA; 90° oscillation, 45° tilt, and metal gears from the sheets\' feature list. "Up to 4,000 square feet": Pinnacle 2022 catalog.',
  'Motor conflict: the TW24W-PRB spec sheet says ½ HP, but its 3.0 amps and 5,400 CFM match the ¼ HP TW24 (TW24B spec sheet and the 2022 catalog; the ½ HP model is the TW24HV). The copy says ¼ HP for the 24”.',
  'Weights: the spec sheets say "TBD" for the 20” and 24” and 55 lb for the 30” (the fan head weight, the same as the TW30B). Live 64 / 103 / 129 lb. Fan head weights 31 / 34 / 55 lb (TW spec sheets); Schaefer does not publish the pedestal weight (the 20PFR pedestal box is 28 lb in Pinnacle\'s list). The models are not in Pinnacle\'s product list, so there is no shipping weight. Weight is left out of the copy and the variant weights stay as they are. 30” shipping size: 34×34×20 in (spec sheet).',
  'Corrections to the current pages: "Made in the USA" (spec sheets: assembled in the USA), "Pedastal" (TW24 page), "also available in 20", 34", and 36"" (TW30 page, typo), and "Fixed or portable mounting capabilities" (it describes the fan head; these models come on a pedestal). The spec sheets say four sizes including 36”; we sell the 20”, 24”, and 30”. Also left out: "unparalleled strength" and "quieter than conversational voice" (marketing claims), and the TW24HV pedestal model (not sold on our site).',
  'Spec sheet links: each page also links an older sheet ("TW20W-PRB_-_Schaefer_Ventilation.pdf", and the same for TW24W-PRB and TW30W-PRB), and all three return "not found". The merged page keeps the three working sheets.',
  'Photos: the white photos on our pages (400×400) show a Twister on a pedestal, but the black photo (200×200, file name "24PFR-B") is a non-oscillating PFR pedestal fan, not a Twister. Pinnacle\'s photo library has a 1000×1000 photo of the black Twister pedestal fan (in the TW20B gallery). I will add it with short alt text, named by our convention. Should the black PFR photo be removed?',
  'Prices: no compare-at on any of the 3 pages. No change.'])

PAGES4=[(d,pcontent2(d)) for d in P4]

def checks4():
    global PAGES3
    keep=PAGES3; PAGES3=PAGES4
    try: checks3()
    finally: PAGES3=keep
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read())
        i=int(sys.argv[2]); tid=sys.argv[3]
        R,txt=build(tid,PAGES4[i][1]); out=os.path.join(HERE,f'req4_{i}.json')
        json.dump(R,open(out,'w'),ensure_ascii=False); print(out,len(R),len(json.dumps(R)))
    else: checks4()
