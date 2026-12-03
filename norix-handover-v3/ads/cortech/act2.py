# ADS Cortech product tabs, batch 2 (all remaining products). v2 tab format (make_act.py items()).
ENDN='The "About Cortech Endurance Furniture" paragraph near the end of the description is also removed, since the new sections replace it'
SYNC='The ANC page for this product has not been rewritten (you said the Sync products are no longer part of the Endurance series), so only the bottom sections change here'
def sku_dup(m,b): return f'Both ADS variants share one SKU (ADS-{b}); ANC uses {b}-01 and {b}-02. We will match ANC so each variant has its own SKU'
P2=[]
def add(tab,h1,name,cat,see=None,coll=None): P2.append(dict(tab=tab,h1=h1,name=name,cat=cat,see=see or [],coll=coll))
# --- Dayroom tables and seating
add('66749 - Endurance X-Base Round Table','66749 / 66751: Cortech Endurance X-Base Molded Table with Round Top','Cortech Endurance X-Base Molded Table','dayroom',[ENDN])
add('66750 - Endurance X-Base Square Table','66750: Cortech Endurance X-Base Molded Table with Square Top','Cortech Endurance X-Base Molded Table','dayroom',[ENDN])
add('X-Series - Laminate Table with X-Base','Cortech Endurance X-Series Laminate Table with X-Base','Cortech Endurance X-Series Laminate Table','dayroom',[ENDN])
add('Steel Leg - Endurance Laminate Table','Cortech Endurance Steel Leg Laminate Table','Cortech Endurance Steel Leg Laminate Table','dayroom',[ENDN])
add('668S - Endurance Cylinder Base Table','668S / 668GTS: Cortech Endurance Cylinder Base Molded Table with Round Top','Cortech Endurance Cylinder Base Table','dayroom',[ENDN])
add('670S - Endurance Cascade Base Table','670S / 670GTS: Cortech Endurance Cascade Base Table with 42” Round Molded Top','Cortech Endurance Cascade Base Table','dayroom',[ENDN])
add('484 - Endurance Wedge Table','484 / 484S: Cortech Endurance Wedge Table','Cortech Endurance Wedge Table','dayroom',[ENDN,
 '484S price: ADS has $512.00 (compare-at $640) and ANC has $94.40 (compare-at $118). On Nov 13 you approved $544.00 / $680 for the 484S on ANC, but ANC still shows $94.40. Which price should both sites use?'])
add('126484 - Endurance Cube End Table','126484 / 126484S: Cortech Endurance Cube All Purpose End Table','Cortech Endurance Cube All Purpose End Table','dayroom',[ENDN])
add('42RDAB - Anchor 4-Seat Table','42RDAB / 42SDAB: Cortech Anchor 4-Seat Laminate Table with Molded Seats','Cortech Anchor 4-Seat Table','dayroom')
add('48R6DAB - Anchor 6-Seat Round Table','48R6DAB: Cortech Anchor 6-Seat Round Laminate Table with Molded Seats','Cortech Anchor 6-Seat Round Table','dayroom')
add('3072ADPB - Anchor 6-Seat Rectangle Table','3072ADPB: Cortech Anchor 6-Seat Rectangle Laminate Table with Molded Seats','Cortech Anchor 6-Seat Rectangle Table','dayroom')
add('3096ADPB - Anchor 8-Seat Rectangle Table','3096ADPB: Cortech Anchor 8-Seat Rectangle Laminate Table with Molded Seats','Cortech Anchor 8-Seat Rectangle Table','dayroom')
add('270 - Sync Chair','270 / 270S: Cortech Sync Durable Chair','Cortech Sync Chair','seating',[ENDN,SYNC,sku_dup('270','C601208')])
add('272 - Sync Slim Chair','272 / 272S: Cortech Sync Durable Slim Chair','Cortech Sync Slim Chair','seating',[ENDN,SYNC,sku_dup('272','C601209')])
add('274 - Sync Wedge Chair','274 / 274S: Cortech Sync Durable Wedge Chair','Cortech Sync Wedge Chair','seating',[ENDN,SYNC,sku_dup('274','C601210')])
add('276 - Sync Cube','276 / 276S: Cortech Sync Durable Cube Multi-Purpose Table / Ottoman','Cortech Sync Cube','dayroom',[ENDN,SYNC,sku_dup('276','C601211')])
# --- Cell and dormitory furniture
add('100 - Solstice Bed','100 / 100S3: Cortech Solstice Bed','Cortech Solstice Bed','cell')
add('101 - Solstice Safeguard Bed','101 / 101S3: Cortech Solstice Safeguard Bed','Cortech Solstice Safeguard Bed','cell')
add('7701 - Endurance Wall Mount Bunk','7701: Cortech Endurance Wall Mount Bunk','Cortech Endurance Wall Mount Bunk','cell',[ENDN])
add('7501 - EZ Bunk Stackable Platform Bed','7501 / 7502: Cortech EZ Bunk Stackable Platform Bed Sleep Surface','Cortech EZ Bunk Stackable Platform Bed','cell')
add('7602 - Endurance Nightstand','7602 / 7609: Cortech Endurance Nightstand','Cortech Endurance Nightstand','cell',[ENDN])
add('7201 - Endurance Open Storage Chest','7201: Cortech Endurance Open Storage Chest','Cortech Endurance Open Storage Chest','cell',[ENDN])
add('7111 - Endurance 4-Shelf Wall Mount Unit','7111: Cortech Endurance 4-Shelf Wall Mount Storage Unit','Cortech Endurance 4-Shelf Wall Mount Storage Unit','cell',[ENDN])
add('7614 - Endurance 2-Shelf Wall Mounted Shelf','7614: Cortech Endurance 2-Shelf Wall Mounted Shelf','Cortech Endurance 2-Shelf Wall Mounted Shelf','cell',[ENDN])
add('7600 - Endurance Wall Mount Shelf / Step','7600 / 8600: Cortech Endurance All Purpose Wall Mount Shelf / Step','Cortech Endurance All Purpose Wall Mount Shelf / Step','cell',[ENDN])
add('7300 - Endurance Locker','7300 / 7200: Cortech Endurance Locker','Cortech Endurance Locker','cell',[ENDN])
add('7603 - Endurance Wall Mount Desk','7603 / 7605: Cortech Endurance Wall Mount Desk, Laminate Top or All Plastic','Cortech Endurance Wall Mount Desk','cell',[ENDN,
 'The 7605 All Plastic variant has a compare-at price of $1,470 on ADS and $1,376 on ANC (the price, $1,100.80, is the same). We will match ANC'])
add('7607 - Endurance Floor Mounted Desk','7607 / 7608: Cortech Endurance Floor Mounted Desk','Cortech Endurance Floor Mounted Desk','cell',[ENDN])
add('7610 - Endurance ADA Wall Mount Desk','7610: Cortech Endurance Wall Mount ADA Desk with Laminate Top','Cortech Endurance Wall Mount ADA Desk','cell',[ENDN])
add('7901 - Endurance Floor Mounted Stool','7901: Cortech Endurance Floor Mounted Stool','Cortech Endurance Floor Mounted Stool','cell',[ENDN])
# --- Inmate property storage
add('Barracuda Box - Property Storage Box','3825P / 7268P / 8568P: Cortech Barracuda Box Inmate Property Storage Box','Cortech Barracuda Box','storage')
add('Barracuda Box Lid','9689P / 8289P: Cortech Barracuda Box Inmate Property Storage Box Lid','Cortech Barracuda Box Lid','storage')
add('Master Box - Lockable Property Storage Box','3825M / 7268M / 8568M: Cortech Master Box Lockable Inmate Property Storage Box','Cortech Master Box','storage')
add('Master Box Lid','9689M / 8289M: Cortech Master Box Inmate Property Storage Box Lid','Cortech Master Box Lid','storage')
# --- Food service
add('2000 - Rock Insulated Food Tray','2000: Cortech Rock Insulated Food Tray','Cortech Rock Insulated Food Tray','food')
add('2500 - Rock 2.0 Insulated Food Tray','2500: Cortech Rock 2.0 Insulated Food Tray','Cortech Rock 2.0 Insulated Food Tray','food')
add('2000F - Rock Tray with Cor-Flex','2000F: Cortech Rock Insulated Food Tray with Cor-Flex','Cortech Rock Insulated Food Tray with Cor-Flex','food')
add('2000CL - Rock and Rock 2.0 Tray Lid','Cortech Rock and Rock 2.0 Food Tray Lid','Cortech Rock and Rock 2.0 food tray lid','food')
add('2000CLF - Rock Tray Lid with Cor-Flex','Cortech Rock Tray Lid with Cor-Flex','Cortech Rock Tray Lid with Cor-Flex','food')
add('3000 - X-Tray Insulated Food Tray','3000: Cortech X-Tray Insulated Food Tray','Cortech X-Tray Insulated Food Tray','food')
add('3000L - X-Tray Food Tray Lid','3000L: Cortech X-Tray Insulated Food Tray Lid','Cortech X-Tray Lid','food')
add('BMX5 - BevMax Beverage Dispenser','BMX5: Cortech BevMax Insulated Beverage Dispenser','Cortech BevMax Insulated Beverage Dispenser','food')
add('C1716 - Chuckwagon Jr. Tray Cart','C1716 / C1716LH: Cortech Chuckwagon Jr. Insulated Food Tray Delivery Cart','Cortech Chuckwagon Jr. Tray Delivery Cart','food')
add('C1717 - Chuckwagon Tray Cart','C1717 / C1717LH: Cortech Chuckwagon Insulated Food Tray Delivery Cart','Cortech Chuckwagon Tray Delivery Cart','food')
add('C1720 - Chuckwagon Max Tray Cart','C1720: Cortech Chuckwagon Max Insulated Tray Delivery Cart with Stainless Steel Base','Cortech Chuckwagon Max Tray Delivery Cart','food')
add('C1719 - Tray Master Delivery Cart','C1719: Cortech Tray Master Non-Insulated Food Tray Delivery Cart','Cortech Tray Master Food Tray Delivery Cart','food')
add('Meal Tray Drying Rack','Cortech Meal Tray Drying Rack','Cortech Meal Tray Drying Rack','food',[
 'Prices: on ADS, 5 of the 6 variants are priced at the full list price instead of the sale price (for example $6,910 with compare-at $6,910). On ANC they are 80% of list ($5,528 / $6,910), except the 96090, which you priced at list on purpose. We will match ANC unless you prefer otherwise'])
# --- Facility maintenance
add('Cobra Can - Trash Receptacle (merge 3 pages)','Cortech Cobra Can Trash Receptacle','Cortech Cobra Can Trash Receptacle','janitorial',[
 'ADS still has 3 separate pages: Cobra Can Flame Retardant, Cobra Can Food Grade / General Use, and Cobra Trash Can Dolly. As on ANC, they will be merged into one Cobra Can page with 18 variants (Flame Retardant and General Use), with the dolly mentioned as an option and not as a variant',
 'The other 2 pages will need to be deleted and redirected to the merged page, as you did on ANC'])
add('710 - Cobra Mini Can','710 / 714: Cortech Cobra Mini Can Trash Receptacle','Cortech Cobra Mini Can','janitorial')
add('Kangaroo Cart','Cortech Kangaroo All Purpose Delivery Cart','Cortech Kangaroo Cart','janitorial')
add('Kangaroo Cart Lid','Cortech Kangaroo Cart Lid','Cortech Kangaroo Cart Lid','janitorial')
# --- Detention hardware
add('HM / HMP - HookMax Wall Hooks (merge 2 pages)','Cortech Ligature Resistant Wall Hooks: HookMax / HookMax+ / HM / HMP','Cortech HookMax ligature resistant wall hook','hardware',[
 'ADS still has 2 separate pages (HM HookMax and HMP HookMax+). As on ANC, they will be merged into one page with 10 variants, HookMax and HookMax+ (C601082-01 to -10)',
 'The HMP page will need to be deleted and redirected to the HM page, as you did on ANC',
 'The "About Cortech HookMax Series Anti-Ligature Hooks" paragraph near the end of the description is also removed, since the new sections replace it',
 'Neither page is in an ADS collection. We suggest adding the merged page to Detention Facility Hardware and Equipment, which is where the Applications link points'])
add('VM1115 - Ventura Acrylic Mirror','VM1115 / VM1520 / VM1824: Cortech Ventura Acrylic Mirror','Cortech Ventura Acrylic Mirror','hardware')
add('TP - Tiger Plates Security Wall Plates','TP: Cortech Tiger Plate Security Wall Plate Covers','Cortech Tiger Plate security wall plate cover','hardware',[
 'On ADS this page is only in the Janitorial and Sanitation Supplies collection. As on ANC, we suggest adding it to Detention Facility Hardware and Equipment, which is where the Applications link points'])
add('CG - Corner Guards','CG: Cortech Heavy Duty PVC Corner Guards','Cortech heavy duty PVC corner guard','hardware',[
 'On ADS this page is only in the Janitorial and Sanitation Supplies collection. As on ANC, we suggest adding it to Detention Facility Hardware and Equipment, which is where the Applications link points',
 'The ADS page has an older set of 92 variants: every variant uses the same SKU (ADS-C601647-01), and the variant names are older than the ANC names. We suggest replacing them with the ANC variants (Cortech names and SKUs) through your next import'])
print(len(P2))
