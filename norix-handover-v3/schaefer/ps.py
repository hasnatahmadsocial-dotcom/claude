# Schaefer / Master batch 1 (Dec 15, 2026): Competitor Research, Merge Recommendations, hub collection,
# VK36 + VK36-3 (merged), VKM36-O, Master MB-P1210-DC25. Copy doc 1lnef5yUxgavMtouMhJ2vcsr_8eFl7URM383ttLVSNE4.
# Sources: live ANC pages (schaefer/live, coll), schaeferventilation.com pages (schaefer/site2), spec PDFs on our pages
# (schaefer/pdf), masterindustrialproducts.com (schaefer/master), Master data sheet 2021 (pdf_m/allied.pdf),
# Pinnacle 2022 catalog (pdf_m/catalog2022.txt), competitor pages (schaefer/comp), Ricky's KW Research tab (Dec 11).
# Checks: python3 -I ps.py      Build: python3 -I ps.py build <i> <tabId>  -> req_s<i>.json
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
A='https://www.anchortex.com/products/'
C='https://www.anchortex.com/collections/'
HUB=C+'work-place-safety-commercial-fans-blowers-and-ventilators'
CONF=C+'work-place-safety-confined-space-ventilation-and-rescue-equipment'
HUBL=f'[Industrial Fans, Blowers, and Ventilators]({HUB})'
CONFL=f'[Confined Space Rescue Equipment]({CONF})'
SV='https://schaeferventilation.com/products/product-families/'
MS='https://masterindustrialproducts.com/products/product-families/confined-space-ventilators-product-families/'
CDN='https://cdn.shopify.com/s/files/1/0511/8990/7644/files/'

# Ricky's primaries (KW Research tab, Dec 11) + the Confined Space sheet primaries (French Creek project).
# Brand pages (americ, schaefer) are being deleted, so their primaries are not checked.
PRIMARY={
 'hub':'industrial fan','bagoduct':'confined space ducting','ducting':'confined space ventilation duct',
 'vaf1500':'confined space ventilation fan','vaf3000a':'confined space blower','vaf3000b':'manhole blower',
 'vaf3000p':'pneumatic confined space ventilator','vaf8000':'confined space blower fan','master12':'confined space ventilator',
 'master8':'8 inch confined space fan','20cfo':'20 inch fan','20pfr':'20 inch pedestal fan','24cfo':'24 inch fan',
 '24cfohl':'hazardous location fan','24cfoswds':'washdown fan','30cfo':'30 inch fan','30cfohl':'explosion proof fan',
 '30cfoswdsq':'washdown duty fan','30pfr':'industrial pedestal fan','363p12dd':'direct drive fan','36cfo':'36 inch fan',
 '36df':'industrial circulation fan','tw20':'oscillating fan','tw20wprb':'pedestal fan','tw24':'industrial oscillating fan',
 'tw24wprb':'24 inch pedestal fan','tw30wprb':'oscillating pedestal fan','vk12':'12 inch fan','vk20':'air circulator fan',
 'vk24':'24 inch industrial fan','vk36':'36 inch industrial fan','vk42':'42 inch fan','vk8':'8 inch fan','vkm24':'24 inch drum fan',
 'vkm36':'drum fan','vkwo36':'wall mount fan','vkm42':'industrial drum fan','waycool':'portable evaporative cooler',
 'pvm18c':'portable misting fan',
 # French Creek project (Confined Space sheet)
 'fchub':'confined space rescue equipment','mw100g':'confined space winch','r50g':'confined space lifeline','r50gtp7':'7 foot tripod',
 's50g7':'tripod rescue system','s50gm7':'confined space rescue kit','tp7':'confined space tripod','tp9':'confined space rescue tripod'}

SCH_ABOUT=[('h3','[H2] About Schaefer Ventilation'),
 ('p',f'Schaefer Ventilation, a division of Pinnacle Climate Technologies, makes fans and ventilation equipment for commercial, industrial, and agricultural buildings, including the Versa-Kool, Twister, and VersaMist lines. Explore the full range of [Schaefer fans]({HUB}) at Anchortex.')]
MASTER_ABOUT=[('h3','[H2] About Master'),
 ('p','Master, like Schaefer a division of Pinnacle Climate Technologies, makes portable heaters, fans, and ventilators for construction sites, warehouses, and other commercial and industrial work.')]
OSHA_RULE='OSHA requires fan blades less than 7 feet above the floor or working level to be guarded with openings no larger than ½ inch (29 CFR 1910.212(a)(5)).'

# ---------------- research tabs ----------------
COMP=[('h1','Competitor Research: Schaefer and Master'),
 ('p','**Date:** December 15, 2026. **Sources:** retailer product pages for our 3 test products (VK36, VKM36-O, Master MB-P1210-DC25), opened directly, plus Google results for the product names and for Ricky\'s main keywords.'),
 ('h2','1. Are there a lot of competitors offering this brand?'),
 ('p','Yes. Schaefer and Master are sold by many distributors, often at lower prices than ours. The same models are on these sites:'),
 ('b1','**Penn Tool Co.:** VK36 $599.95, VKM36-O $1,295.00, Master MB-P1210-DC25 $849.95 (also VK36-3)'),
 ('b1','**Net Zero Tools:** VK36 $543.73, VKM36-O $739.63, MB-P1210-DC25 $798.20'),
 ('b1','**Global Industrial:** VKM36-O $909.00 (also VK24-3)'),
 ('b1','**Uline:** Versa-Kool Drum Fan 36” (H-7125) $880.00, Master Confined Space Fan 12” (H-11023) $780.00'),
 ('b1','**JJS Technical:** VKM36 (not the -O model) $656.24'),
 ('b1','**Light Tool Supply:** MB-P1210-DC25 $849.95'),
 ('b1','**Selectum:** MB-P1210-DC25 $815.40 (regular price $832.00)'),
 ('b1','**Also selling Schaefer (seen in Google results):** Zoro (147 Schaefer results), Motion, Ace Hardware, Del Mar Fans, Hydrobuilder, Tractor Supply, ACME Tools, Weaver Livestock, Cheshire Horse, Hummert, More Electric Heating, PartsSource, GoVets, and Johnston Companies; Sunbelt Rentals rents them'),
 ('p','Anchortex prices for comparison: VK36 $609.10, VK36-3 $646.40, VKM36 $802.10, MB-P1210-DC25 $818.70. We are in the middle of the range. Prices vary a lot between sellers (VKM36-O from $739.63 to $1,295.00), so price alone will not set our pages apart.'),
 ('h2','2. What can we learn from how competitors present these products?'),
 ('b1','**Most retailers copy Schaefer\'s text, including old errors.** Penn Tool and JJS Technical show "Non-OSHA deep guards" and "rated up to 18,000 cfm" on their VKM36 pages, and Global Industrial also shows "Non-OSHA deep guards" on the VKM36-O, which has OSHA guards. Global Industrial\'s title says "Vesra Kool", "2 HP", and "11,700 CFM" (Schaefer: ½ HP, 11,020 CFM)'),
 ('b1','**Weights do not agree anywhere.** VKM36-O: 85 lb (Schaefer 2024 spec sheet, Penn Tool, Net Zero, JJS), 83 lb (Global Industrial), 99 lb (Schaefer VKM36-O web page), 101 lb (Uline). VK36: 60 lb (Schaefer) vs 70 lb (Penn Tool, Net Zero, Pinnacle 2022 catalog). Master 12”: 51 to 53 lb, while Net Zero shows a 17 lb shipping weight'),
 ('b1','**Titles are brand, series, size, type, and model.** For example "Versa-Kool 36” Deep Guard Circulation Fan - VK36" (Penn Tool) and "Master 12” Confined Space Ventilator - MB-P1210-DC25". Zoro titles lead with the generic type and specs ("Standard Duty Industrial Fan, Ceiling Mount, 36 in Blade Dia, 115/230V, 11,690 cfm")'),
 ('b1','**Full spec tables are standard.** Penn Tool, Net Zero, Light Tool Supply, and JJS show the full Schaefer spec table (CFM, amps, RPM, BESS test number, shipping dimensions). Our pages show only a few specs'),
 ('b1','**No FAQs.** None of the retailer pages I opened has written FAQ content (Global Industrial and JJS have empty Q&A boxes). Uline adds practical notes, such as "Not intrinsically safe or explosion proof" and the sound level on the Master 12”'),
 ('b1','**Generic searches go to big retailers and category pages.** "Industrial fan": Wikipedia, buying guides (WebstaurantStore, Global Industrial), and category pages (Sylvane, Zoro, Hunter Industrial). "36 inch drum fan": Home Depot, Lowe\'s, Target, WebstaurantStore, Hunter. "Confined space ventilator 12 inch": XPOWER, Global Industrial, McMaster-Carr, Zoro, Home Depot, and Penn Tool (Master)'),
 ('h2','3. Suggestions'),
 ('b1','**Accurate specs from current Schaefer and Master sources.** Copied errors are common, so correct weights, CFM, and guard type (OSHA or not) set our pages apart. Every conflict I found is in the Notes of each product tab'),
 ('b1','**Replace the 255 lb placeholder weights.** 15 Schaefer products show 255 lb (for example VK36, real weight 60 lb, and VKM36-O, 85 lb). Real weights help shipping quotes'),
 ('b1','**Merge the single-phase and three-phase pages** (see the Merge Recommendations tab). Competitors list them as separate pages; one page with both motors is stronger and easier to compare'),
 ('b1','**Add a short FAQ and use cases to each page.** No competitor page I opened does this, and it lets us use Ricky\'s keywords naturally (for example "Does the VK36 come with a power cord?")'),
 ('b1','**Add a spec list with the numbers buyers compare:** CFM, HP, voltage, amps, RPM, weight, and warranty'),
 ('b1','**Larger photos.** Our Schaefer images are 200 to 400 px, and the Schaefer and Master websites only have small images (90 to 240 px). Could you ask Schaefer (Pinnacle) for photos of at least 500×500?'),
 ('b1','**A meta description for each product.** All 42 Schaefer and Master pages use the same generic "Low prices and fast shipping..." description'),
 ('b1','**Fix errors on our own pages.** VK36: "power cord included" and "variable speed controls available" (Schaefer: cord not included, not speed control compatible). VKM36: SEO title says "Mobile Mobile". VK20: SEO title says VK12. Master 12”: the only photo is the 8” model'),
 ('h2','Notes'),
 ('n1','Prices were checked on December 15, 2026. Zoro, Del Mar Fans, and ToolUp blocked automated access, so their prices are not included.'),
 ('n1','I did not include rental companies or marketplaces (Amazon, eBay) in the price comparison.')]

MERGE=[('h1','Merge Recommendations: Schaefer and Master'),
 ('p','You asked for helpful merges. The clearest are 9 pairs where the only difference is the motor: a single-phase model and a three-phase model of the same fan. Ricky\'s sheet already treats each three-phase page as a "variant of" the single-phase page (model-name keywords with no search volume), so merging loses no keyword target.'),
 ('h2','Recommended Merges (9 Pairs)'),
 ('p','Keep the single-phase product and its URL (each handle still fits the merged product, so no new handles are needed), add the three-phase model as a variant with its own SKU and price, and redirect the three-phase URL to the kept page.'),
 ('b1','**VK20 + VK20-3 (20” Versa-Kool):** VK20 White / Black S601548-1 / -2 $438.40; VK20-3 White S601549-1 $593.10 (230/460V). Keep schaefer-versa-kool-vk20-20-inch-circulation-fan'),
 ('b1','**VK24 + VK24-3 (24” Versa-Kool):** VK24 White / Black S601550-1 / -2 $517.30; VK24-3 White / Black S601551-1 / -2 $653.90 (230/460V). Keep schaefer-versa-kool-vk24-24-inch-circulation-fan'),
 ('b1','**VK36 + VK36-3 (36” Versa-Kool, ceiling mount):** VK36 S601552 $609.10; VK36-3 S601553 $646.40 (230/460V). Keep schaefer-versa-kool-vk36-36-inch-circulation-fan. Written as the merged test page in this batch'),
 ('b1','**VKC36 + VKC36-3 (36” Versa-Kool, chain mount):** VKC36 S601554-1 $667.70; VKC36-3 S601555-1 $709.30 (230/460V). Keep schaefer-versa-kool-vkc36-36-inch-circulation-fan'),
 ('b1','**VK42 + VK42-3 (42” Versa-Kool):** VK42 S601556 $746.70; VK42-3 S601557 $773.30. Keep schaefer-versa-kool-vk42-42-inch-circulation-fan'),
 ('b1','**36DF + 36DF-3 (36” Direct Flow):** 36DF S601560 $579.20; 36DF-3 S601561 $622.90 (230/460V). Keep schaefer-36df-36-inch-direct-flow-circulation-fan'),
 ('b1','**363P12DD + 363P12DD-3 (36” panel fan):** 363P12DD S601580 $901.30; 363P12DD-3 S601581 $947.20 (230/460V). Keep schaefer-363p12dd-36-inch-direct-drive-galvanized-panel-fan'),
 ('b1','**24CFO-SWDS + 24CFO-SWDS-3-Q (24” washdown):** 24CFO-SWDS S700195 $1,761.10; 24CFO-SWDS-3-Q S700196 $2,141.30 (208V three-phase). Keep schaefer-24cfo-swds-24-inch-washdown-duty-fan'),
 ('b1','**30CFO-SWDS-Q + 30CFO-SWDS-3-Q (30” washdown):** 30CFO-SWDS-Q S700197 $2,181.30; 30CFO-SWDS-3-Q S700198 $2,456.50 (208V three-phase). Keep schaefer-30cfo-swds-q-30-inch-washdown-duty-fan'),
 ('p','This takes the 42 Schaefer and Master pages down to 33.'),
 ('h2','How to Merge (Same Steps for Each Pair)'),
 ('b1','Keep the single-phase product and its URL'),
 ('b1','Add the three-phase model as a new variant, with the SKU, price, and weight from its current page (no SKU changes)'),
 ('b1','Name the variants by model and power, for example "VK36 - Single Phase, 115/230V" and "VK36-3 - Three Phase, 230/460V"; where the page also has colors, use a second option for Color'),
 ('b1','Copy any photos that are not already on the kept page'),
 ('b1','Delete the three-phase product and redirect its URL to the kept page'),
 ('h2','Other Possible Merges (Not Recommended Now)'),
 ('b1','**VK36 + VKC36:** Both are 36” Versa-Kool fans, but they are different fans: VK36 has wide-spaced guards and a ceiling mount (11,400 CFM, 60 lb); VKC36 has deep guards and a chain mount (11,690 CFM, 71 lb). They could be one page with Mount and Phase options (4 variants), but separate pages are clearer'),
 ('b1','**Twister TW20 / TW24 / TW30 and the TW-PRB pedestal versions:** Ricky gave them different large keywords ("oscillating fan" 17,000 and "pedestal fan" 11,000), so they should stay separate'),
 ('b1','**CFO sizes (20CFO, 24CFO, 30CFO, 36CFO):** each size has its own keyword ("20 inch fan", "24 inch fan", and so on), so they should stay separate'),
 ('b1','**Master 8” and 12”:** same design in two sizes, but different keywords ("8 inch confined space fan" and "confined space ventilator"), so they should stay separate'),
 ('b1','**Colors:** where we sell white and black, they are already variants on the same page'),
 ('h2','Notes'),
 ('n1','Your examples VAF3000A / VAF3000A-2 and VAF8000A-3 / VAF8000B-3 are Americ products, and both are already single products with 2 variants each.'),
 ('n1','Each three-phase model costs more than its single-phase pair, so each variant keeps its own price.'),
 ('n1','VK42 and VK42-3: the Schaefer website pages for these 2 models return "not found", and our pages have no spec sheet. Are they still available? I will check again when we do their page.'),
 ('n1','VK24-3: the black variant is named "VK-24-3-B - Black", and the spec sheet on that page is named VK24-B-3. I will confirm the model name when we do the VK24 page.'),
 ('n1','If you approve the merges, I will write each merged page in the product batches, as I did for VK36 / VK36-3 in this batch.')]

# ---------------- collection ----------------
COLL=dict(key='hub',tab='Collection - Industrial Fans and Ventilators',url=HUB,primary='industrial fan',
 kw='Primary: industrial fan (11,000/mo, KD2). Secondary: industrial fans (2,000), commercial fan (1,400), commercial fans (1,000), heavy duty fan (800), warehouse fan (800), ventilation fan (2,300), industrial ventilation fan (250). Ricky\'s note: main hub page for the fans tab. Also used here: schaefer fans (350), schaefer fan (150), versa kool fan (20), from the Schaefer brand page that will be redirected to this collection.',
 kwlist=['industrial fan','industrial fans','commercial fan','heavy duty fan','warehouse fan','ventilation fan','industrial ventilation fan','schaefer fans','versa kool fan'],
 h1='Industrial Fans, Blowers, and Ventilators',
 cur_h1='Work Place Safety - Commercial Fans, Blowers and Ventilators',
 body=[
 ('h2','Industrial Fans, Commercial Fans, and Ventilators'),
 ('p','Anchortex carries **industrial fans** for warehouses, plants, workshops, loading docks, and agricultural buildings, where moving air reduces heat stress and improves air quality. Most are Schaefer fans, from 8” to 42”, in fixed, wall-mounted, and mobile models. The collection also includes Master and Americ ventilators and ducting for confined spaces.'),
 ('p','These heavy duty fans are built for daily commercial and industrial use.'),
 ('h2','Types of Industrial Fans and Ventilation Equipment'),
 ('b','**Circulation fans:** Schaefer Versa-Kool VK fans from 8” to 42”, VKC36 chain-mount fans, CFO fans from 20” to 36”, and 36DF Direct Flow fans'),
 ('b','**Mobile drum fans:** Versa-Kool VKM fans on wheels, in 24”, 36”, and 42” sizes'),
 ('b','**Oscillating and pedestal fans:** Schaefer Twister fans in 20”, 24”, and 30” sizes, Twister pedestal models, the 20PFR and 30PFR, and the wall-mounted Versa-Kool VKWO36'),
 ('b','**Washdown and hazardous locations:** CFO-SWDS washdown models for wet areas and CFO-HL models for hazardous locations'),
 ('b','**Panel fans:** Schaefer 363P12DD galvanized panel fans'),
 ('b','**Cooling:** The VersaMist PVM18C low-pressure misting fan and the WayCool evaporative cooler'),
 ('b',f'**Confined spaces:** Master 8” and 12” all-in-one ventilators, and Americ ventilators and ducting. See also the {CONFL} collection'),
 ('h2','How to Choose an Industrial Fan'),
 ('b','**Size and airflow:** Larger fans move more air (CFM) and cover a bigger area. For example, the 36” Versa-Kool VK36 is rated at 11,400 CFM'),
 ('b','**Fixed or portable:** Fixed fans mount on a ceiling, wall, or chain and keep the floor clear. Mobile fans roll to wherever the work is'),
 ('b','**Power:** Single-phase models run on standard 115V or 230V power. Three-phase models (model numbers ending in -3 or -3-Q) need a three-phase supply'),
 ('b','**Guards:** Fans at working height need OSHA guards, with openings no larger than ½”'),
 ('b','**Environment:** Washdown models for wet areas, and hazardous location models for classified areas (check the rating against your site)'),
 ('h2','Industrial Fan FAQs'),
 ('p','**Which industrial fan is best for a warehouse?**'),
 ('p','For a large open floor, a 36” or 42” fan covers the most area. A ceiling or chain-mounted Versa-Kool keeps the floor clear, and a mobile drum fan can be moved to where people are working. A good warehouse fan setup often uses both.'),
 ('p','**Do I need an OSHA guard?**'),
 ('p',OSHA_RULE+' Models listed with OSHA guards meet this spacing. Fans with wider guards should be mounted at least 7 feet up.'),
 ('p','**What is the difference between single-phase and three-phase fans?**'),
 ('p','Only the motor. Single-phase fans use standard building power. Three-phase fans are for plants with three-phase service. Several Schaefer fans come in both versions.'),
 ('p','**What is an industrial ventilation fan?**'),
 ('p','A ventilation fan moves air through a building or space to reduce heat and improve air quality. For confined spaces such as manholes, tanks, and vaults, use a portable ventilator with ducting, such as the Master all-in-one ventilators or the Americ ventilators.'),
 ('p','**Are commercial fans different from industrial fans?**'),
 ('p','The terms overlap. Every commercial fan and industrial fan in this collection is built for daily use in commercial and industrial workplaces.'),
 ('h2','Schaefer Fans'),
 ('p','Schaefer fans are made by Schaefer Ventilation, a division of Pinnacle Climate Technologies, which also makes Master ventilators. Schaefer lines at Anchortex include:'),
 ('b','**Versa-Kool fans:** Fixed, wall-mounted, and mobile models from 8” to 42”'),
 ('b','**Twister:** Oscillating models with OSHA guards, including pedestal versions'),
 ('b','**CFO:** Fixed circulation fans from 20” to 36”, including washdown (SWDS) and hazardous location (HL) models'),
 ('b','**VersaMist and WayCool:** Misting and evaporative cooling for hot work areas')],
 mt='Industrial Fans, Blowers, and Ventilators at Anchortex',
 cur_mt='Work Place Safety - Commercial Fans, Blowers and Ventilators at Anchortex',
 md='Industrial fans from Schaefer and Master, including Versa-Kool circulation and drum fans, Twister oscillating fans, washdown models, and ventilators for confined spaces. Shop Anchortex.',
 cur_md='Get low prices & fast shipping on Industrial Fans & Ventilation Equipment by Schaefer Fan, Master & other top brands of MRO & workplace safety equipment.',
 notes=[
 'Keywords: Ricky\'s primary "industrial fan" is in the H1, the first sentence, four headings, an FAQ, the meta title, and the meta description. Secondaries used: industrial fans, commercial fan, commercial fans, heavy duty fan, warehouse fan, ventilation fan, and industrial ventilation fan.',
 'Schaefer brand page: it will be deleted and redirected here, so I used its keywords ("Schaefer fans" 350, "Versa-Kool fans") in a short "Schaefer Fans" section. The product pages link back here with the anchor text "Schaefer fans".',
 'Category terms: a hub has to name what it sells, so the copy says "drum fans", "pedestal fans", and "oscillating fans" as plural category names. The singular terms stay as the product pages\' primary keywords.',
 'H1: I suggest "Industrial Fans, Blowers, and Ventilators" so Ricky\'s keyword leads the title. If "Work Place Safety -" is needed for menus, we can keep the current title and change only the SEO title.',
 'Current description: it lists heaters, exhaust fans, portable air conditioners, and radiant heaters, which are not in this collection, and mentions Pinnacle Climate Technologies as a brand. The collection has 49 products: Schaefer 40, Master 2 (vendor shows Schaefer Ventilation Equipment), and Americ 7. The new copy lists only what is in the collection.',
 'Links: the current description links the Schaefer and Americ brand collections, which will be deleted. I removed both and linked the Confined Space collection instead.',
 'Americ: you said Americ\'s primary collection is Confined Space Rescue and only Schaefer and Master are optimized here. The 7 Americ products are still in this collection, so the copy mentions them briefly (intro, one bullet, one FAQ). Should they stay in this collection?',
 'Orphaned keyword: "confined space fan" (900/mo, the biggest confined space term) was Ricky\'s primary for the Americ brand page, which will be deleted. I did not use it here. Could Ricky move it to the Confined Space Rescue collection or an Americ product?',
 'OSHA FAQ: 29 CFR 1910.212(a)(5) requires guards with openings no larger than ½ inch on fan blades less than 7 feet above the floor or working level.',
 'Current headings: one H2 ("Commercial Fans, Ventilators and Blowers", underlined). All new section headings are H2.'])

# ---------------- products ----------------
P=[]
def add(**k): P.append(k)

add(key='vk36',tab='VK36 / VK36-3 - Schaefer 36-Inch Industrial Fan',
 short='VK36 / VK36-3: Schaefer Versa-Kool 36-Inch Industrial Fan',
 handle='schaefer-versa-kool-vk36-36-inch-circulation-fan',
 extra_url=A+'schaefer-versa-kool-vk36-3-36-inch-circulation-fan',
 src=[SV+'versa-kool-deep-guard-circulation-fans/vk36/',SV+'versa-kool-deep-guard-circulation-fans/vk36-3/'],
 specs=[('VK36 spec sheet',CDN+'Schaefer_Ventilation_VK36.pdf?v=1757363825'),('VK36-3 spec sheet',CDN+'VK36-3_-_Schaefer_Ventilation.pdf?v=1774902619')],
 kw='Primary: 36 inch industrial fan (50/mo, KD0). Secondary: schaefer vk36 (0-10). VK36-3 page: primary schaefer vk36-3 (0), with 36 inch industrial fan as support only (Ricky: "Variant of the VK36").',
 primary='36 inch industrial fan', kwlist=['36 inch industrial fan','schaefer vk36','vk36-3'],
 h1='Schaefer Versa-Kool 36-Inch Industrial Fan with Ceiling Mount – VK36 / VK36-3',
 cur_h1='Schaefer VK36 Versa-Kool 36" Circulation Fan, Yoke Mount (VK36-3 page: Schaefer VK36-3 Versa-Kool 36" Circulation Fan, Yoke Mount, 3-Phase)',
 sub='Ceiling-Mounted 36” Circulation Fan with ½ HP Motor, Single-Phase or Three-Phase',
 cur_sub='Schaefer Ventilation Equipment Yoke Mount Circulation 36" Versa-Kool Fan - VK36 (VK36-3 page: Schaefer Ventilation Equipment VK36-3)',
 intro=['The **Schaefer Versa-Kool VK36** is a 36-inch industrial fan that moves up to 11,400 CFM in a wide airflow pattern, so fewer fans are needed to cover a large area. It hangs from the ceiling on the 19” T-shaped steel mount that comes with it, and it is available with a single-phase motor (VK36) or a three-phase motor (Schaefer VK36-3).',
  'The high-density polyethylene housing resists corrosion, moisture, cracking, and wear, and the steel guards are dipped in zinc and powder coated against rust. A thermally protected ½ HP TEAO motor is matched to three galvanized steel blades.'],
 bullets=['**Diameter:** 36”',
  '**Airflow:** 11,400 CFM (VK36) or 11,380 CFM (VK36-3), free air',
  '**Motor:** ½ HP, direct drive, TEAO (totally enclosed air over), thermally protected, 1 speed',
  '**Maximum Speed:** 825 RPM',
  '**Electrical:** VK36 115/230V, single phase, 7/3.5 amps, 60 Hz; VK36-3 230/460V, three phase, 2.3/1.2 amps, 60/50 Hz',
  '**Housing:** White high-density polyethylene',
  '**Blades:** 3 galvanized steel blades',
  '**Guards:** White powder-coated steel, ½” to 1” spacing (UL 507)',
  '**Mount:** 19” T-shaped powder-coated steel ceiling mount included (VS36FMT)',
  '**Cord and Switch:** Not included',
  '**Speed Control:** Not speed control or VFD compatible',
  '**Sound Level:** 75.5 dBA at 10 ft (VK36)',
  '**Fan Size:** 37½”×16½” (VK36)',
  '**Weight:** 60 lb (VK36), 59 lb (VK36-3)',
  '**Performance Testing:** BESS Lab test 13213 (VK36) and 8059 (VK36-3)',
  '**Warranty:** Two years',
  '**Made in the USA**'],
 models=['**VK36 – Single Phase:** 115/230V, 7/3.5 amps, 11,400 CFM',
  '**VK36-3 – Three Phase:** 230/460V, 2.3/1.2 amps, 11,380 CFM',
  '**Both models:** White housing and guards, ceiling mount included'],
 apps=[('h3','[H2] Uses for a 36-Inch Industrial Fan'),
  ('p','The VK36 is made for large indoor spaces where people need steady air movement. Typical uses include:'),
  ('b1','**Warehouses and distribution centers:** Overhead air movement across large floors'),
  ('b1','**Manufacturing plants and workshops:** Reducing heat stress at workstations'),
  ('b1','**Loading docks and shipping areas:** Air movement near doors and trailers'),
  ('b1','**Greenhouses and agricultural buildings:** Horizontal airflow (HAF) mixes the air from ceiling to floor to even out heat and humidity'),
  ('p',f"Explore Anchortex's {HUBL} collection for mobile, pedestal, and oscillating models.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is the difference between the VK36 and the VK36-3?**'),
  ('p','The motor. The VK36 has a single-phase motor (115/230V) for standard building power, and the VK36-3 has a three-phase motor (230/460V) for plants with three-phase service. The housing, blades, guards, and mount are the same.'),
  ('p','**Does the Schaefer VK36 come with a power cord?**'),
  ('p','No. Schaefer lists the cord and the switch as not included on both models, so plan for wiring and a switch when you install the fan.'),
  ('p','**Is this 36-inch industrial fan OSHA compliant?**'),
  ('p','The VK36 has wide-spaced guards (½” to 1”, UL 507). '+OSHA_RULE+' Mount the VK36 at least 7 feet up, or choose a model with an OSHA guard for fans at working height.'),
  ('p','**Can I use a speed control with the VK36?**'),
  ('p','No. Schaefer lists both models as not speed control compatible and not VFD compatible.'),
  ('p','**How much does the VK36 weigh?**'),
  ('p','60 lb, and the VK36-3 weighs 59 lb.')],
 series=SCH_ABOUT,
 mt='Schaefer 36-Inch Industrial Fan - VK36 / VK36-3 at Anchortex',
 cur_mt='Schaefer Versa-Kool VK36 36" Circulation Fan | Anchortex (VK36-3 page: Schaefer Versa-Kool VK36-3 36" Circulation Fan | Anchortex)',
 md='Schaefer VK36 is a Versa-Kool 36-inch industrial fan with a 1/2 HP motor, 11,400 CFM, and a ceiling mount, in single-phase or three-phase (VK36-3). Shop Anchortex.',
 cur_md='Low prices and fast shipping on Schaefer Ventilation equipment as well as other top brands of workplace safety gear and PPE. (Same on the VK36-3 page.)',
 notes=[
  'Keywords: Ricky\'s primary "36 inch industrial fan" is in the H1, the first sentence, an H2 heading, an FAQ, the meta title, and the meta description. "Schaefer VK36" is in an FAQ and the meta description, and "Schaefer VK36-3" (the VK36-3 page primary) is in the intro; VK36-3 is also in the H1, the meta title, and the meta description. No other page\'s primary keyword is used (for example "36 inch fan" on the 36CFO, "industrial circulation fan" on the 36DF).',
  'MERGE: this tab is written for VK36 and VK36-3 as one product (see Merge Recommendations). Keep the VK36 URL, add the VK36-3 as a second variant, and redirect the VK36-3 URL. Suggested option "Model": "VK36 - Single Phase, 115/230V" (S601552, $609.10, 60 lb) and "VK36-3 - Three Phase, 230/460V" (S601553, $646.40, 59 lb). SKUs and prices unchanged. If you prefer not to merge, I will write a separate VK36-3 tab.',
  'Mount: the current H1 says "Yoke Mount". Schaefer\'s page lists the mount as a 19” T-shaped ceiling mount, included (VS36FMT), so the new H1 says "Ceiling Mount".',
  'WEIGHT: Schaefer\'s web pages and the current spec sheets give 60 lb (VK36) and 59 lb (VK36-3). The Pinnacle 2022 catalog, Penn Tool, and Net Zero say 70 lb. I used 60 / 59. Both pages now show 255 lb (placeholder). Shipping dimensions (Schaefer): 39×38×17 (VK36) and 38×39×17 (VK36-3).',
  'Corrections to the current page: "power cord included" (Schaefer: cord and switch not included); "Variable speed controls available" (Schaefer web page: not speed control compatible; the VK36-3 spec sheet still says "Variable speed controls available" in its feature list, and the 2022 catalog says single-phase models are speed control compatible). I followed the current Schaefer spec table. Please confirm.',
  'Also removed from the current page: "deep guard" (Schaefer\'s current page says wide-spaced guards; deep guards are on the VKC36) and "Misting kits available" (not on Schaefer\'s current VK36 page). Tell me if you want the misting kits line back.',
  'Spec sheets: both current pages link a Schaefer spec sheet (both load). On the merged page, keep both links.',
  'About Schaefer: the current paragraph lists heaters, portable air conditioners, and exhaust shutter fans that we do not sell. I wrote a shorter version (used on every Schaefer page).',
  'IMAGES: VK36 has one 400×400 image and VK36-3 one 200×200 image. The Schaefer website only has 90 and 200 px images, so I found no photo of at least 500×500.',
  'Price: VK36 $609.10, VK36-3 $646.40, no compare-at. Competitors: Penn Tool $599.95, Net Zero Tools $543.73 (VK36). No change.'])

add(key='vkm36',tab='VKM36-O - Schaefer Versa-Kool 36-Inch Drum Fan',
 short='VKM36-O / VKM36-B-O: Schaefer Versa-Kool 36-Inch Drum Fan',
 handle='schaefer-versa-kool-vkm36-36-inch-mobile-mobile-drum-fan-white',
 src=[SV+'osha-compliant-portable-drum-fans/vkm36-o/','https://schaeferventilation.com/products/product-categories/circulation-fans/portable-circulation-fans/vkm36-b-o/'],
 specs=[('VKM36-O spec sheet (2024)',CDN+'Schaefer_Ventilation_VKM36-O_data-spec-sheet_2024.pdf?v=1757363714')],
 kw='Primary: drum fan (1,800/mo, KD0). Secondary: 36 inch drum fan (100, KD0), schaefer vkm36 (0-10). Ricky\'s note: largest drum fan term.',
 primary='drum fan', kwlist=['drum fan','36 inch drum fan','schaefer vkm36','mobile drum fan'],
 h1='Schaefer Versa-Kool 36-Inch Mobile Drum Fan with OSHA Guards – VKM36-O / VKM36-B-O',
 cur_h1='Schaefer Versa-Kool VKM36 36" Mobile Drum Fan - White (VKM-36-O) or Black (VKM-36-B-O)',
 sub='Portable 36” Drum Fan on Wheels with OSHA-Compliant Guards, 11,020 CFM, White or Black',
 cur_sub='Schaefer Ventilation Equipment VKM36-O, VKM36-B-O - 36" Mobile Drum Fan',
 intro=['The **Schaefer Versa-Kool VKM36-O** is a 36-inch mobile drum fan that moves 11,020 CFM at high velocity, with OSHA-compliant guards for use at working height. Large rubber wheels set inside the fan profile and pull and base handles make it easy to move to where the air is needed.',
  'The "Schaefer-Tough" high-density polyethylene housing resists impact, abrasion, and temperature cracking, and the galvanized steel base and wheel carriage resist rust inside and out. It comes with a 12 ft cord with the switch on the cord.'],
 bullets=['**Diameter:** 36”',
  '**Airflow:** 11,020 CFM, free air',
  '**Motor:** ½ HP, direct drive, TEAO (totally enclosed air over), 1 speed',
  '**Maximum Speed:** 825 RPM',
  '**Electrical:** 115/230V, single phase, 7/3.5 amps, 60 Hz',
  '**Guards:** Powder-coated steel OSHA guards with ½” spacing',
  '**Housing:** High-density polyethylene',
  '**Blades:** 3 galvanized steel blades',
  '**Base:** Galvanized steel base and wheel carriage, with large rubber wheels inside the fan profile',
  '**Handles:** Pull handle and base handle',
  '**Stacking Tabs:** Included, for storage and transport',
  '**Cord and Switch:** 12 ft cord with the switch on the cord',
  '**Certification:** CSA, with a UL-approved power cord',
  '**Weight:** 85 lb',
  '**Warranty:** 2-year limited warranty',
  '**Assembled in the USA** with global materials'],
 models=['**VKM36-O – White:** White housing and guards',
  '**VKM36-B-O – Black:** Black housing and guards'],
 apps=[('h3','[H2] Where to Use a 36-Inch Drum Fan'),
  ('p','A mobile fan puts a lot of air exactly where it is needed and moves when the work moves. Typical uses include:'),
  ('b1','**Warehouses and loading docks:** Spot cooling for workers on large, open floors'),
  ('b1','**Large outdoor spaces:** Outdoor work and staging areas'),
  ('b1','**Plants and workshops:** Cooling people and equipment in commercial and industrial buildings'),
  ('b1','**Agricultural buildings:** Cooling livestock and equipment'),
  ('p',f"Explore Anchortex's {HUBL} collection for ceiling-mounted, pedestal, and oscillating models.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is a drum fan?**'),
  ('p','A drum fan is a large portable fan in a round, drum-shaped housing, usually on wheels. It moves a high volume of air at high velocity, which makes it a good fit for spot cooling in warehouses, shops, and outdoor work areas.'),
  ('p','**Is the Schaefer VKM36-O OSHA compliant?**'),
  ('p','Yes. Schaefer lists it as an OSHA-compliant model, with powder-coated steel guards spaced ½” apart. '+OSHA_RULE),
  ('p','**Does it come with a power cord?**'),
  ('p','Yes. It has a 12 ft cord with the switch on the cord.'),
  ('p','**How much does the VKM36-O weigh?**'),
  ('p','85 lb, per Schaefer\'s 2024 spec sheet.'),
  ('p','**Is the black model the same fan?**'),
  ('p','Yes. The VKM36-B-O has the same specs, with a black housing and black guards.')],
 series=SCH_ABOUT,
 mt='Schaefer Versa-Kool 36-Inch Drum Fan - VKM36-O at Anchortex',
 cur_mt='Schaefer Versa-Kool VKM36 36" Mobile Mobile Drum Fan | Anchortex',
 md='Schaefer VKM36-O is a Versa-Kool 36-inch mobile drum fan with OSHA guards, 11,020 CFM, a 1/2 HP motor, and a 12 ft cord, in white or black. Shop Anchortex.',
 cur_md='Low prices and fast shipping on Schaefer Ventilation equipment as well as other top brands of workplace safety gear and PPE.',
 notes=[
  'Keywords: Ricky\'s primary "drum fan" is in the H1, the first sentence, an H2 heading, an FAQ, the meta title, and the meta description. "36 inch drum fan" is in the H2 heading and the meta title (the H1 and the first sentence say "36-inch mobile drum fan"); "Schaefer VKM36" is in an FAQ and the meta description. "Industrial drum fan" (VKM42) and "24 inch drum fan" (VKM24) are not used.',
  'WHICH MODEL: the current title, description, and spec sheet are for the VKM36-O (OSHA guards, 11,020 CFM), but the variant names are "VKM-36 - White" and "VKM-36-B - Black". Schaefer also makes a different VKM36 / VKM36-B (11,400 CFM, Pinnacle 2022 catalog). I wrote the page for the VKM36-O / VKM36-B-O. Please confirm that this is the model we sell.',
  'Variant names: suggest "VKM36-O - White" (S601544-2) and "VKM36-B-O - Black" (S601544-1), and moving White to the first position. SKUs and prices ($802.10) unchanged.',
  'WEIGHT: 85 lb (Schaefer 2024 spec sheet, Schaefer VKM36-B-O web page, 2022 catalog). The Schaefer VKM36-O web page says 99 lb. I used 85. Live weight 255 lb (placeholder) on both variants. Shipping dimensions (Schaefer): 43×41×21.',
  'Voltage: the Schaefer web pages and the 2022 catalog say 115/230V (7/3.5 amps); the 2024 spec sheet says 115 volts. I used 115/230V.',
  'Made in the USA: the Schaefer web pages say "Made in the USA"; the 2024 spec sheet says "Assembled in the USA with global materials". I used the spec sheet. The current page says "Made in the USA".',
  'Certification: the Schaefer web page lists CSA; the spec sheet says "UL-approved 12-foot power cord". I listed both.',
  'Left out: "lasting for 10+ years" (Schaefer marketing claim) and thrust (3.18 lbf on the 2024 spec sheet, 5.3 in the 2022 catalog).',
  'SEO title: the current one says "Mobile Mobile"; fixed. The handle also says "mobile-mobile" and "white". Do you want a new handle (for example schaefer-versa-kool-vkm36-o-36-inch-mobile-drum-fan) with a redirect, or keep it?',
  'IMAGES: two 400×400 images (white and black). Image 1 alt text also says "Mobile Mobile" (old alt text, left as is). No larger Schaefer photo found.',
  'Price: $802.10 both colors, no compare-at. Competitors (VKM36-O): Net Zero Tools $739.63, Uline $880.00, Global Industrial $909.00, Penn Tool $1,295.00. No change.'])

add(key='master12',tab='MB-P1210-DC25 - Master 12-Inch Ventilator',
 short='MB-P1210-DC25: Master 12-Inch Confined Space Ventilator',
 handle='master-12-inch-all-in-one-confined-space-ventilator',
 src=[MS+'mb-p1210-dc25/'],
 specs='None linked on our page. Also used: Master data sheet (2021) and the Pinnacle 2022 catalog.',
 kw='Primary: confined space ventilator (30/mo, KD0). Secondary: manhole ventilator (10). Ricky\'s note: all-in-one 12 inch unit (same as the Confined Space sheet).',
 primary='confined space ventilator', kwlist=['confined space ventilator','manhole ventilator'],
 h1='Master 12-Inch All-in-One Confined Space Ventilator with Duct Canister – MB-P1210-DC25',
 cur_h1='Master MB-P1210-DC25 12" All-In-One Confined Space Ventilator',
 sub='Portable 1 HP Manhole Ventilator with Attachable Duct Canister and 25 ft of Ducting',
 cur_sub='Schaefer Ventilation Equipment MB-P1210-DC25 Master 12" All-In-One Confined Space Ventilator',
 intro=['The **Master MB-P1210-DC25** is a 12-inch all-in-one confined space ventilator for manholes, sewers, and other small confined spaces. A 1 HP blower moves 1,970 CFM of fresh air through 25 ft of ducting, which stores in a canister that attaches to the ventilator.',
  'The canister keeps the ducting clean, dry, and contained for transport and a longer life. It is lightweight for easy portability and stacks to save storage space, and the dual-wall polyethylene housing is yellow for high visibility.'],
 bullets=['**Diameter:** 12”',
  '**Airflow:** 1,970 CFM, free air',
  '**Motor:** 1 HP, direct drive, 1 speed',
  '**Speed:** 3,000 to 3,600 RPM',
  '**Electrical:** 115V, single phase, 7.5 amps, 60 Hz',
  '**Ducting:** 25 ft of single-ply PVC vinyl-coated polyester ducting, included',
  '**Duct Canister:** Attachable, keeps the ducting clean and dry',
  '**Maximum Duct Length:** 25 ft (Master does not recommend longer ducting)',
  '**Housing:** Dual-wall polyethylene, yellow',
  '**Cord and Switch:** 12 ft cord, switch on the unit',
  '**Certification:** ETL listed (US and Canada)',
  '**Size:** 36½”L×14”W×16½”H',
  '**Weight:** 52 lb',
  '**Warranty:** 1-year limited warranty'],
 models=['**MB-P1210-DC25 – 12” Ventilator:** 1,970 CFM, 1 HP, with canister and 25 ft of ducting (this product)',
  '**MB-P0813-DC25 – 8” Ventilator:** 930 CFM, 1/3 HP, with canister and 25 ft of ducting (sold separately)'],
 apps=[('h3','[H2] Confined Space Ventilator Applications'),
  ('p','Confined spaces can hold toxic gases or too little oxygen. A ventilator pushes fresh air in through the ducting before and during entry. Typical uses include:'),
  ('b1','**Manholes and sewers:** Utility and public works entries'),
  ('b1','**Enclosed work areas:** Fresh air for crews working in tight spaces'),
  ('b1','**Basements:** Cooling a hot basement'),
  ('b1','**Mold and mildew remediation:** Extended air movement during cleanup'),
  ('p',f"Explore Anchortex's {CONFL} collection for tripods, 3-way lifelines, and winches, and the {HUBL} collection for Schaefer fans.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What does all-in-one mean?**'),
  ('p','The MB-P1210-DC25 is a complete unit: the 12” blower, an attachable duct canister, and 25 ft of ducting. Master also sells the ventilator and the canister separately.'),
  ('p','**How much air does this confined space ventilator move?**'),
  ('p','1,970 CFM of free air, from a 1 HP, 115V motor.'),
  ('p','**Can I use longer ducting?**'),
  ('p','Master does not recommend this ventilator with ducting longer than 25 ft.'),
  ('p','**What is a manhole ventilator used for?**'),
  ('p','A manhole ventilator moves fresh air into a manhole or sewer before and during entry, so workers have breathable air. Always test the atmosphere before entry and follow your confined space entry program.'),
  ('p','**What power does it need?**'),
  ('p','Standard 115V, 60 Hz, single-phase power. It draws 7.5 amps and has a 12 ft cord with the switch on the unit.')],
 series=MASTER_ABOUT,
 mt='Master Confined Space Ventilator - MB-P1210-DC25 at Anchortex',
 cur_mt='Master MB-P1210-DC25 12" All-In-One Confined Space Ventilator | Anchortex',
 md='Master MB-P1210-DC25 is a 12-inch all-in-one confined space ventilator with a 1 HP blower, 1,970 CFM, and 25 ft of ducting in an attachable canister. Shop Anchortex.',
 cur_md='Low prices and fast shipping on Master and Schaefer ventilation equipment as well as other top brands of workplace safety gear and PPE.',
 notes=[
  'Keywords: Ricky\'s primary "confined space ventilator" is in the H1, the first sentence, an H2 heading, an FAQ, the meta title, and the meta description. "Manhole ventilator" is in the subtitle and an FAQ. The Americ and French Creek primaries (confined space fan, confined space blower, manhole blower, confined space ventilation fan, 8 inch confined space fan) are not used.',
  'IMAGE: the only photo is the 8” model (MB-P0813-DC25); the current description says so. The Master website only has small images (240 px) and none of the 12” that I could find. Could you ask Master (Pinnacle) for a 12” photo of at least 500×500?',
  'WEIGHT: 52 lb (Master website). The 2021 data sheet and the 2022 catalog say 51 lb, Uline 53 lb. I used 52. Live weight 78 lb. Shipping dimensions (Master website): blower 18×18×20 and ducting 16×16×26 (two boxes).',
  'Amps: 7.5 (Master website, data sheet, current page) vs 6.5 (2022 catalog). I used 7.5.',
  'RPM: 3,000 to 3,600 (Master website) vs 3,450 (2022 catalog, current page). I used the website.',
  'Explosion proof: Master does not say. Uline lists this ventilator as "Not intrinsically safe or explosion proof". Do you want that line on the page?',
  'Vendor: the product\'s vendor is "Schaefer Ventilation Equipment" (tags include "Master Heating and Cooling Equipment"). Should the vendor be Master?',
  'Country of origin: China (Master website). Not in the description.',
  'Spec sheet: our page links none. The Master data sheet (2021) has the size (36½”×14”×16½”) and the 1-year limited warranty. Do you want it added?',
  'Collections: this product is in both the fans collection and the Confined Space collection, so the copy links both.',
  'About Master: the current paragraph lists heaters and "worldwide reputation" claims; I wrote a shorter version.',
  'Price: $818.70, no compare-at. Competitors: Uline $780.00, Net Zero Tools $798.20, Selectum $815.40, Penn Tool and Light Tool Supply $849.95. No change.'])

def pcontent(d):
    URL=A+d['handle']
    sp=d['specs'] if isinstance(d['specs'],str) else ', '.join(f'[{n}]({u})' for n,u in d['specs'])
    src=', '.join(f'[{u}]({u})' for u in d['src'])
    p=[('h1',d['short']),('p',f"**Product URL:** [{URL}]({URL})")]
    if d.get('extra_url'): p.append(('p',f"**Product URL to merge in (VK36-3):** [{d['extra_url']}]({d['extra_url']})"))
    p+=[('p',f"**Manufacturer {'pages' if len(d['src'])>1 else 'page'}:** {src}"),
       ('p',f"**{'Spec sheets' if isinstance(d['specs'],list) and len(d['specs'])>1 else 'Spec sheet'}:** {sp}"),('p','**Keywords (Ricky\'s sheet):** '+d['kw']),
       ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {d['h1']}"),('p',f"**Current H1:** {d['cur_h1']}"),
       ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle:** {d['cur_sub']}"),
       ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    p.append(('p','**Available Models and Options**')); p+=[('b1',x) for x in d['models']]
    p+=d['apps']+d['faq']+d['series']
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
CRES=dict(key='comp',tab='Competitor Research - Schaefer and Master'); MRG=dict(key='merge',tab='Merge Recommendations - Schaefer and Master')
PAGES=[(CRES,COMP),(MRG,MERGE),(COLL,ccontent(COLL))]+[(d,pcontent(d)) for d in P]

def norm(s): return re.sub(r'[\s\-–]+',' ',re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('*','').lower())
def strip_links(s): return re.sub(r'\[([^\]]+)\]\([^)]+\)','',s)
def checks():
    for d,c in PAGES:
        s=json.dumps(c,ensure_ascii=False); e=[]
        if '—' in s: e.append('EMDASH')
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if t!=t.strip(): e.append('TRAILSPACE:'+t[:40])
            if re.search(r'\d"',t) and not t.startswith(('**Current','**Keywords')) and k!='n1' and d['key'] not in('comp',): e.append('STRAIGHTQ:'+t[:50])
            if t.rstrip().endswith('.') and k=='b1': e.append('BULLETDOT:'+t[:40])
            if re.search(r'anchortex\.com/products/',t) and not t.startswith('**Product URL'): e.append('PRODUCTLINK:'+t[:40])
            if '–' in t and not (t.startswith(('**H1:**','**Current','**Meta title')) or k=='h1' or re.match(r'\*\*[A-Z0-9][^*]* – [^*]*:\*\*',t)): e.append('ENDASH:'+t[:50])
        if d['key'] in('comp','merge'):
            print(d['tab'],'| paras',len(c),e or 'ok'); continue
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith('Shop Anchortex.') or not d['mt'].endswith(' at Anchortex'): e.append('ANCHORTEX')
        if d['key']!='hub':
            if not d['md'].startswith(('Schaefer ','Master ')): e.append('MD brand first')
            if d['h1'].count('–')!=1 or not d['h1'].startswith(('Schaefer ','Master ')): e.append('H1')
        body=[t for k,t in c if k!='n1' and not t.startswith(('**Keywords','**Current','**Product URL','**Manufacturer','**Spec','**Collection URL','**Meta','Headings marked'))]
        vis=norm(' '.join(strip_links(t) for t in body)+' '+d['mt']+' '+d['md'])
        k=d['primary']; heads=norm(' '.join(t for kk,t in c if kk=='h3'))
        first=norm(c[[i for i,(kk,t) in enumerate(c) if t.startswith('Headings marked')][0]+1][1]).split('. ')[0]
        faqi=[i for i,(kk,t) in enumerate(c) if 'FAQ' in t or 'Frequently Asked' in t][0]
        faq=norm(' '.join(t for kk,t in c[faqi:faqi+12]))
        pl={'H1':k in norm(d['h1']),'first':k in first,'heading':k in heads,'FAQ':k in faq,'MT':k in norm(d['mt']),'MD':k in norm(d['md'])}
        if not((pl['H1'] or pl['first']) and all(pl[x] for x in ['MT','MD','FAQ','heading'])): e.append('KW-PLACEMENT')
        visx=vis.replace(norm(k),' ')
        for kk,pk in PRIMARY.items():
            if kk!=d['key'] and norm(pk) in visx: e.append(f'CANNIBAL {pk!r}')
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok')
        print('   ',pl,{x:vis.count(norm(x)) for x in d['kwlist']})
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read())
        i=int(sys.argv[2]); tid=sys.argv[3]
        R,txt=build(tid,PAGES[i][1]); out=os.path.join(HERE,f'req_s{i}.json')
        json.dump(R,open(out,'w'),ensure_ascii=False); print(out,len(R),len(json.dumps(R)))
    else: checks()
