# ADS Cortech product tabs, batch 1 (seating). Content only; built by ads/cortech/make_act.py
ADSU='https://www.americandetentionsupplies.com/products/'
ANCU='https://www.anchortex.com/products/'
C18='Aqua, Black, Blue Gray, Brown, Burgundy, Canvas, Claylight, Gray, Green, Indigo, Midnight Blue, Moss, Overcast, Sand, Seagrass, Slate Blue, Stone Gray, or Tide'
WAR2='Warranty: "10 Year Warranty" (stated twice on the page) → lifetime warranty against manufacturing defects (Cortech spec sheet)'
WAR='Warranty: "10 Year Warranty" → lifetime warranty against manufacturing defects (Cortech spec sheet)'
COL12='Colors: the 12-color list → the 18 current Cortech colors: '+C18+' (Cortech spec sheet)'
CAT='Removed the stray "Categories: Behavioral Health Chairs, Furniture, ..." line at the end of the description (store category text pasted into the copy)'
ENDUR='The "About Cortech Endurance Furniture" paragraph is also replaced, since it does the same job as the About section'
CHART='Replace the old color chart (the last image) with the Cortech 18-color chart, placed last (as on ANC)'
P=[]
def add(**k): P.append(k)

add(tab='86484 - Razorback Stackable Chair',h1='86484: Cortech Razorback Stackable Chair',cat='dayroom',name='Cortech Razorback Stackable Chair',
 ads='cortech-86484-razorback-stackable-chair',anc='cortech-86484-razorback-stackable-chair',
 facts=['Weight: "Light weight - Only 8 lbs" → 8.25 lbs (Cortech spec sheet)',
  'Brown color code: "86884BN Brown" → 86484BN Brown (Cortech code)',
  'Warranty: "The RazorBack carries a 10 year warranty" → lifetime warranty against manufacturing defects (Cortech spec sheet)',
  'Chair dolly: "Cortech DY9000" → chair dolly sold separately (Cortech gives no model number)'],
 variants=['86484 (ADS-C601521-01): weight 255 lbs → 8.25 lbs'],
 images=['Add the 8 Razorback color photos used on ANC (Blue Gray, Brown, Buff, Fog Gray, Green, Plum, Slate Blue, Teal); keep the 3 current images'])

add(tab='96484 - Sabre Lounge Chair',h1='96484 / 96484S: Cortech Sabre Lounge Chair',cat='dayroom',name='Cortech Sabre Lounge Chair',
 ads='cortech-96484-sabre-sectional-lounge-chair',anc='cortech-96484-sabre-sectional-lounge-chair',
 facts=['Static load: "1500 lb. static load" removed (the Cortech spec sheet gives 1,500 lbs on one page and +1,000 lbs on the other)',
  'Base: "Integral plinth base for increased stability and floor mounting integrity" removed (not in the Cortech spec sheet)',
  WAR2,COL12,
  'Duplicate bullets removed: the "Durable, one piece, rotationally molded design..." and "Manufactured to ISO Quality Standards in the USA" bullets each appear twice',CAT],
 variants=['96484 (ADS-C601522-01): weight 255 lbs → 38 lbs','96484S (ADS-C601522-02): weight 255 lbs → 38 lbs'],
 images=['Add the 5 photos used on ANC (96484S Black with access door, Sand, Claylight, Seagrass, Tide)',CHART])

add(tab='106484 - Sentinel Arm Chair',h1='106484 / 106484S: Cortech Sentinel Arm Chair',cat='dayroom',name='Cortech Sentinel Arm Chair',
 ads='cortech-106484-sentinel-arm-chair',anc='cortech-106484-sentinel-arm-chair',
 facts=['Static load: "1500 lb. static load" removed (the Cortech spec sheet gives 1,500 lbs on one page and +750 lbs on the other)',
  WAR,COL12+'; the color codes under "Specify with or without ballast access door" are replaced by the two models (106484 and 106484S)',CAT],
 variants=['106484 (ADS-C601523-01): weight 255 lbs → 35 lbs','106484S (ADS-C601523-02): weight 255 lbs → 35 lbs'],
 images=['Add the 5 photos used on ANC (Black, Claylight, Sand, Seagrass, Tide)',CHART])

add(tab='116484 - Sentinel Armless Chair',h1='116484 / 116484S: Cortech Sentinel Armless Chair',cat='dayroom',name='Cortech Sentinel Armless Chair',
 ads='cortech-116484-sentinel-armless-chair',anc='cortech-116484-sentinel-armless-chair',
 facts=['Product name: the first sentence says "The Cortech Sentinel Arm Chair" → Sentinel Armless Chair',
  'Static load: "1500 lb. static load" removed (the Cortech spec sheet for the armless chair gives none)',
  WAR,COL12,CAT],
 variants=['116484 (ADS-C601625-01): weight 255 lbs → 30 lbs','116484S (ADS-C601625-02): weight 255 lbs → 30 lbs'],
 images=['Add the 5 photos used on ANC (Claylight, Seagrass, Tide, Sand, Midnight Blue)',CHART])

add(tab='146484 - Radial Rocker',h1='146484 / 146484S: Cortech Radial Rocker',cat='dayroom',name='Cortech Radial Rocker',
 ads='cortech-146484-radial-rocker-chair',anc='cortech-146484-radial-rocker-chair',
 facts=['Warranty: "10 Year Warranty (Warranty valid on manufacturing defects only)" → lifetime warranty against manufacturing defects (Cortech spec sheet)',
  'Seat height: "Seat Height of 17” is an ergonomic standard" removed (not in the Cortech spec sheet)',
  'Static load: "1500 lb. static load" removed (not in the Cortech spec sheet)',
  'Colors: the 7-color lists (including the typo "Slated Blue") → the 18 current Cortech colors: '+C18+' (Cortech spec sheet)'],
 variants=['146484 (ADS-C601640-01): weight 255 lbs → 60 lbs','146484S (ADS-C601640-02): weight 255 lbs → 60 lbs'],
 images=['Add the 5 photos used on ANC (Claylight, Midnight Blue, Sand, Seagrass, Tide)',CHART])

add(tab='6484 - Endurance Crew Armless Chair',h1='6484 / 6484S / 6484KT: Cortech Endurance Crew Armless Chair',cat='dayroom',name='Cortech Endurance Crew Armless Chair',
 ads='cortech-6484-endurance-armless-crew-chair',anc='cortech-6484-endurance-armless-crew-chair',
 facts=[WAR2,COL12,
  'Antimicrobial: "infused with CORx antimicrobial compound" removed; the Cortech spec sheet only supports the ISO 22196 test result, which stays',ENDUR],
 variants=['6484 (ADS-C601204-01), 6484S (ADS-C601204-02), 6484KT (ADS-C601204-03): weight 255 lbs → 30 lbs each'],
 images=[CHART],
 see=['The "About Cortech Endurance Furniture" paragraph near the end of the description is also removed, since the new sections replace it'])

add(tab='7484 - Endurance Crew Arm Chair',h1='7484 / 7484S / 7484KT: Cortech Endurance Crew Arm Chair',cat='dayroom',name='Cortech Endurance Crew Arm Chair',
 ads='cortech-7484-endurance-crew-chair-with-arms',anc='cortech-7484-endurance-crew-chair-with-arms',
 facts=[WAR2,COL12,
  'Antimicrobial: "infused with CORx antimicrobial compound" removed; the Cortech spec sheet only supports the ISO 22196 test result, which stays',ENDUR],
 variants=['7484 (ADS-C601205-01), 7484S (ADS-C601205-02), 7484KT (ADS-C601205-03): weight 255 lbs → 30 lbs each (the 7484KT SKU is already the corrected one)'],
 images=[CHART],
 see=['The "About Cortech Endurance Furniture" paragraph near the end of the description is also removed, since the new sections replace it'])

add(tab='136484 - Endurance Bench',h1='136484: Cortech Endurance Bench',cat='dayroom',name='Cortech Endurance Bench',
 ads='cortech-136484-endurance-bench',anc='cortech-136484-endurance-bench',
 facts=['UV stabilized: "Optional: UV stabilized" removed (Cortech does not say this for the bench)',
  'Hardware: "with hardware of your choice" → hardware not included (your rule on ANC)',
  WAR,'Colors: the 6-color list → the 18 current Cortech colors: '+C18+' (Cortech spec sheet)',ENDUR],
 variants=['136484 Bench (ADS-C601643): weight 255 lbs → 35 lbs. The ANC SKU is C601643-01; the ADS SKU stays as it is'],
 images=[CHART],
 see=['The "About Cortech Endurance Furniture" paragraph near the end of the description is also removed, since the new sections replace it','The ADS SKU is C601643 and the ANC SKU is C601643-01. We will leave the ADS SKU as it is'])

add(tab='Structured Seating - Beam Seating',h1='Cortech Structured Seating Connected Beam Seating',cat='dayroom',name='Cortech Structured Seating',
 ads='cortech-structured-seating-connected-beam-seating',anc='cortech-structured-seating-connected-beam-seating',
 facts=['Colors: "currently comes in 6 colors" and the 7-color list → the 18 current Cortech colors: '+C18+' (Cortech spec sheet)',
  'Static load: "1500 lb. static load" → 2,000 lbs (Cortech spec sheet)',
  'Testing: "Passes ASTM F1561-03" removed (not in the Cortech spec sheet or web page)',
  'Layouts: "Straight, U-Shaped or Corner L arrangements" removed (Cortech does not say this)',
  'Warranty: none listed → 3-year warranty against manufacturing defects (Cortech spec sheet, as you approved on ANC)'],
 variants=['42 (ADS-C601641-43): name "42 - 3 seats, with arms" → "42 - 4 seats, with arms" (as on ANC)',
  'Weights 255 lbs → 35 (10), 62 (20, 22, 23), 80 (30, 32, 34), 147 (40, 42, 45) lbs, as on ANC'],
 images=['Add the Cortech photo used on ANC (4-seat unit with arms between every seat, Blue Gray)'])
