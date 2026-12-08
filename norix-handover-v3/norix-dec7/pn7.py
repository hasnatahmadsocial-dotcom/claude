# Norix batch 12/7/2026: 12 products / 13 rows (sheet "ANC" rows 394-395, 399, 415-423 + CP10 row 431 = 2nd variant, no date).
# Keywords: Ricky's "KW research" tab (Dec 7). Sources: live pages (live/, page/, cur.json), norix.com product pages (site/), Norix spec
# sheets (spec/*.txt), Flux brochure Apr 2026, Goby brochure 2023, Coupe brochure 2025, Seating Guide Sep 2026 (spec/sg.txt),
# price list April 2026 (data/pricer.txt pp. 31-33).
# Findings: all 8 Flux pages $0.00 price and compare-at (PL FEN08 635, FEN09 585, FEN10 685, FEN11 635, FEN14 700, FEN20 1,020,
# FEN40 545, FEN151 695); Goby x3 + Coupe prices OK (80%); Flux = Indoor/Outdoor (PL + brochure) but titles have no "Outdoor" and no
# outdoor tags; spec sheet for the bench is named FEN15 (PL + our page FEN151); Seating Guide: Coupe, Goby NOT ligature resistant
# (Coupe brochure says "Anti-Ligature Design"); Coupe glides: spec adjustable removable vs brochure non-removable steel encased;
# FEN20 factory ballast 100 lbs (spec + web) vs 50 (PL + our page); G20/G50 on-site ballast up to 100 (spec) vs 50 (our page);
# FEN08 our page "gentle rocking motion" (rocker only) + seat width 18.2 (spec 18.8); FEN10 arm height 28.1 (spec 26.1);
# FEN08/FEN09 weight PL 25/20 vs spec 26/21 (spec = sheet = live); Flux web page adds UL 1056 + ASTM E1537 (spec: TB133 + TB117 only).
# SERP (Dec 8): "guest chair" = office chairs, BH query mixed; "heavy duty rocking chair" = home resin/wood rockers (Semco Rockaway
# 600 lb, Walmart, Lowe's); "indoor outdoor furniture" = home retailers (Lulu and Georgia, Living Spaces, West Elm); "behavioral health
# loveseat"/"side table"/"chair" = BH makers (Knu, OFS Serony, Kwalu, Stance, Spec, Krug, Furniture Concepts, Direct Supply): they
# stress one-piece molding, no attachment points, weight/ballast against lifting and throwing, and easy disinfecting.
RESERVED=['commercial outdoor furniture','outdoor bench','wedge chair','outdoor ottoman','outdoor corner chair','behavioral health outdoor furniture']
LINKS=f"Explore Anchortex's [Behavioral Healthcare Anti-Ligature Furniture]({BH}) collection for more institutional furniture."
TRU='**TruColor Polymer:** Fully compounded color for consistent color and durability'
CHEM='**Chemical Resistance:** Resists blood, vinegar, urine, feces, salt solution, and chlorine solution'
SEATC='**Colors:** Twilight, Cove, Sage, Clay, Sand, or Dove; extended colors Citrus, Tranquil, Malibu, Cobalt, Wisteria, LUX Ivory, and LUX Onyx are also available (6-piece minimum per color)'
MOLD_CLEAN='**Cleaning:** Simple Green or a similar cleaner for routine cleaning; bleach and water solutions and hospital-grade disinfectants such as Virex, Wexcide, or Oxivir Five 16 can be used per the manufacturer’s instructions'
DROP='**Performance Standards:** Dynamic drop tested to twice the BIFMA X5.4 impact force (250 lbs from 18”)'
INOUT='**Intended Use:** Indoor and outdoor use'
OLD_ABOUT='Removed: the long old "About Norix Furniture" paragraph; replaced with the standard paragraph used on all Norix pages.'
def C(h): return CUR[h]
def apps(head,first,items): return [('h3','[H2] '+head),('p',first),('p','Typical applications include:')]+[('b1',x) for x in items]+[('p',LINKS)]
def kwnote(prim,where,extra=''):
    return f'Keywords: the primary keyword "{prim}" is in {where}.'+(' '+extra if extra else '')

# ---------- Flux (8) ----------
FLUX_SERIES=[
('h3','[H2] About the Norix Flux Series'),
('p','The Norix Flux series uses soft, organic shapes to make dayrooms, lounges, and courtyards feel calmer and less institutional. Each piece is one-piece rotationally molded polyethylene with a slim base and curved edges that run flush to the floor, so there are no loose parts, no places to hide contraband, and nothing to take apart. Every Flux piece is rated for indoor and outdoor use and can be ballasted.'),
('p','The Flux series includes:'),
('b1','**Guest Seating:** Guest arm chair (FEN08) and guest armless chair (FEN09)'),
('b1','**Lounge Chairs:** Lounge arm chair (FEN10) and lounge armless chair (FEN11)'),
('b1','**Rocker:** A rocking lounge chair with the Fidget Rocker motion (FEN14)'),
('b1','**Loveseat:** A two-seat lounge piece (FEN20)'),
('b1','**Bench and Side Table:** A 48” backless bench (FEN151) and a side table (FEN40)'),
]
FLUX_NEW='New series section: the eight Flux products share a new "About the Norix Flux Series" section based on the Norix Flux brochure (April 2026). It has no links to individual products. Please review it here; any changes will be applied to all eight Flux tabs.'
FLUX_REF='Series section: same "About the Norix Flux Series" section as the FEN08 Flux Guest Arm Chair tab.'
FLUX_OUT='Outdoor: the Norix price list and the Flux brochure rate every Flux piece "Indoor / Outdoor," but our title does not say Outdoor and the page is not tagged for Outdoor Spaces, so it will not show in that filter. I did not change the title for this. Would you like "Indoor / Outdoor" added?'
FLUX_PRICE='PRICE: our page shows $0.00 for both the price and the compare-at price. The Norix list price is {}, so the price should be {} (80%) with compare-at {}. Would you like me to make this correction?'
FLUX_OPT='Options: the price list shows the bolt-down kit (C011-062) at $100 and factory ballasting at $84 (list). They are in the text but are not variants.'
FLUX_OPT_R='Options: the price list shows factory ballasting at $84 (list). It is in the text but is not a variant. The rocker has no bolt-down kit.'
def flux_intro2(gravel=False,factory=50,rock=False,what='chair'):
    g='dry sand or gravel' if gravel else 'dry sand'
    s=f'The lightly textured surface is easy to clean with bleach solutions and hospital-grade disinfectants, and molded-in floor glides protect the floor. A molded-in access port with a threaded screw cap lets you ballast the {what} on site with up to 100 lbs of {g}, or you can order it factory ballasted ({factory} lbs)'
    s+=('.' if rock else ', with an optional bolt-down kit.')
    return s
def flux_b(size,weight,seat=None,arm=None,foot=True,rock=False,wl='Lifetime warranty'):
    b=['**Construction:** One-piece, rotationally molded high-impact polyethylene with UV stabilizers and a lightly textured, maintenance-free surface',
       '**Safety:** Ligature resistant design with no internal openings',
       '**Glides:** Molded-in floor glides protect the floor',
       '**Ballast Port:** Molded-in access port with a threaded screw cap',
       TRU, CHEM]
    if rock: b.append('**Rocking Motion:** Norix Fidget Rocker design gives a gentle rocking motion')
    if foot: b.append('**Recessed Foot Cavity:** Lets users bring their heels closer to the seat and under their knees')
    b.append(f'**Overall Size:** {size}')
    if seat: b.append(f'**Seat:** {seat}')
    if arm: b.append(f'**Arm Height:** {arm}')
    b+=[f'**Weight:** {weight}',SEATC,'**Static Load Testing:** Tested to 750 lbs',DROP,
        '**Flammability Standards:** California Technical Bulletins 133 and 117',GG,MOLD_CLEAN,f'**Warranty:** {wl}',INOUT,USA]
    return b
def flux_inst(gravel=False,factory=50):
    g='dry sand or gravel' if gravel else 'dry sand'
    return ['**Assembly:** None required',f'**Ballast:** Can be ballasted on site with up to 100 lbs of {g} (not supplied by Norix), or order factory ballasting ({factory} lbs)']
FLUX_APPS=['Dayrooms, lounges, and activity rooms in behavioral healthcare facilities and psychiatric hospitals','Lobbies, waiting rooms, and visitation areas','Courtyards and outdoor areas, since every Flux piece is rated for outdoor use','Dayrooms and common areas in correctional facilities and transitional housing']
def faq_out(name): return ('Can the '+name+' be used outdoors?',f'Yes. Norix rates every Flux piece for indoor and outdoor use, and the polyethylene has UV stabilizers to reduce fading, so the {name} can move between a dayroom and a courtyard.')
def faq_ballast(name,factory=50,bolt=True,gravel=False):
    g='dry sand or gravel' if gravel else 'dry sand'
    a=f'Fill the molded-in ballast port with up to 100 lbs of {g} on site, or order the {name} factory ballasted ({factory} lbs). '
    a+=('An optional bolt-down kit fixes it to the floor.' if bolt else 'The rocker does not have a bolt-down option.')
    return ('How do you keep the '+name+' from being moved or thrown?',a)
FAQ_CLEAN=('How do you clean it?','Use Simple Green or a similar cleaner for routine cleaning. The polyethylene can also be cleaned with bleach and water solutions and hospital-grade disinfectants such as Virex, Wexcide, or Oxivir Five 16, per the manufacturer’s instructions.')
SUPERV='Norix notes that the design does not replace the supervision a facility needs.'
def flux_imgs(live,cols,file):
    return f'Images: the 4 current images are kept ({live}, the Flux color chart, and the extended color chart). Norix has 600×600 photos of this piece in the other standard colors ({cols}, e.g. {file}). Would you like me to add two or three of them?'
FLUX_SCENE='Norix also has a 1920×1280 photo of Flux lounge chairs, a loveseat, a bench, and side tables in a hospital courtyard (Fenix_Outdoor_Healing_Space.jpg). Would you like it added to the Flux pages it shows?'
FLUX_COMP='Research: the search results for behavioral health seating are maker and dealer pages (Furniture Concepts, Direct Supply, Krug, Kingsway, Stance). They stress one-piece rotational molding, no attachment points, weight or ballast against lifting and throwing, and easy disinfecting, so the copy and FAQs lead with those points. Their pages rarely answer outdoor use or ballast questions, which the Flux can answer.'

h='norix-flux-guest-arm-chair-fen08'
add(tab='FEN08 - Flux Guest Arm Chair',short='FEN08: Flux Guest Arm Chair',handle=h,
 src='https://norix.com/product/flux-arm-chair/',
 specs=[('FEN08 Flux Guest Arm Chair',U+'2026/02/FEN08-Flux-Guest-Arm-Chair.pdf')],
 kw='Primary: guest chair (900/mo, KD2). Ricky\'s note: parent topic is office guest chairs; lead with behavioral health in the copy.',
 primary='guest chair',kwlist=['guest chair','behavioral health','ligature resistant','ballast'],
 h1='Norix Flux Guest Arm Chair for Behavioral Health – FEN08',cur_h1=C(h)['cur_h1'],
 sub='One-Piece Molded Guest Chair with Arms, a Ballast Port, and a Ligature Resistant Design, for Indoor and Outdoor Use',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Flux Guest Arm Chair** is a one-piece molded guest chair with arms, made for waiting rooms, dayrooms, and visitation areas in behavioral healthcare and correctional facilities. Its soft, organic shape has a ligature resistant design with no internal openings, and a recessed foot cavity lets residents bring their heels under their knees.',
  flux_intro2(gravel=True)],
 bullets=flux_b('24.4”W×23.9”D×32.7”H','26 lbs','18” seat height, 18.8” seat width','27”',wl='Lifetime limited replacement warranty'),
 models=['**FEN08 – Guest Arm Chair:** 24.4”W×23.9”D×32.7”H, 26 lbs',
  '**Options:** Bolt-down kit (C011-062) and factory ballasting (50 lbs), specified at the time of order'],
 install=flux_inst(gravel=True),
 apps=apps('Where to Use This Guest Chair','The Norix Flux Guest Arm Chair suits rooms where people sit and wait, and where a guest chair has to be safe, heavy, and easy to clean.',FLUX_APPS),
 faq=[('Is the Flux a guest chair for behavioral health?','Yes. The Flux Guest Arm Chair is built for behavioral health: it is one-piece molded polyethylene with a ligature resistant design and no internal openings, no loose parts, and no places to hide contraband. '+SUPERV),
  faq_out('Flux Guest Arm Chair'),faq_ballast('chair',gravel=True),FAQ_CLEAN],
 series=FLUX_SERIES,
 mt='Norix Flux Guest Chair with Arms - FEN08 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Flux Guest Arm Chair is a one-piece molded guest chair with a ligature resistant design, a ballast port, and a lifetime warranty, for indoor and outdoor use. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('guest chair','the first sentence, the "Where to Use This Guest Chair" heading, an FAQ, the meta title, and the meta description','As Ricky suggested, the copy leads with behavioral health. The H1 keeps the Norix product name (Guest Arm Chair) and adds "for Behavioral Health."'),
  'Research: the search results for "guest chair" are mostly office guest chairs, so the behavioral health angle is what sets this page apart. '+FLUX_COMP.replace('Research: the','The'),
  FLUX_NEW,
  FLUX_PRICE.format('$635','$508.00','$635'),
  FLUX_OPT,
  FLUX_OUT,
  'Removed: "Gentle rocking motion to help soothe the body and mind" and the Fidget Rocker point. They apply to the Flux Rocker only.',
  'Seat width: our current page says 18.2”. The spec sheet says 18.8”, so I used the spec sheet.',
  'Weight: the price list says 25 lbs; the spec sheet, our page, and the worksheet (row 399) say 26 lbs, so I used 26.',
  'Flammability: the Norix web page also lists UL 1056 and ASTM E1537; the spec sheet lists only TB133 and TB117, so I used the spec sheet.',
  flux_imgs('Cove and Dove photos','Twilight, Sage, Clay, and Sand','Fenix_arm_tw_web-2.jpg')+' '+FLUX_SCENE,
  OLD_ABOUT])

h='norix-flux-guest-armless-chair-fen09'
add(tab='FEN09 - Flux Guest Armless Chair',short='FEN09: Flux Guest Armless Chair',handle=h,
 src='https://norix.com/product/flux-armless-chair/',
 specs=[('FEN09 Flux Guest Armless Chair',U+'2026/02/FEN09-Flux-Guest-Armless-Chair.pdf')],
 kw='Primary: behavioral health chair (40/mo). Secondary: anti ligature chair (10). Ricky\'s note: armless version of the Flux guest chair.',
 primary='behavioral health chair',kwlist=['behavioral health chair','anti ligature chair','ligature resistant','armless'],
 h1='Norix Flux Armless Behavioral Health Chair – FEN09',cur_h1=C(h)['cur_h1'],
 sub='Slim One-Piece Molded Armless Chair with a Ballast Port and a Ligature Resistant Design, for Indoor and Outdoor Use',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Flux Guest Armless Chair** is a slim, one-piece molded behavioral health chair for waiting rooms, dayrooms, and dining or activity areas where space is tight. It is the armless version of the Flux Guest Arm Chair, with the same soft, organic shape and a ligature resistant design with no internal openings.',
  'As an anti ligature chair, it has no arms, legs, seams, or loose parts to tie off on or take apart. '+flux_intro2(gravel=True)],
 bullets=flux_b('19.4”W×24.2”D×32.7”H','21 lbs','18” seat height',wl='Lifetime limited replacement warranty'),
 models=['**FEN09 – Guest Armless Chair:** 19.4”W×24.2”D×32.7”H, 21 lbs',
  '**Options:** Bolt-down kit (C011-062) and factory ballasting (50 lbs), specified at the time of order'],
 install=flux_inst(gravel=True),
 apps=apps('Where to Use This Behavioral Health Chair','The Norix Flux Guest Armless Chair suits rooms that need a safe chair with a small footprint, or a chair that fits close to a table.',
  ['Dayrooms, activity rooms, and group rooms in behavioral healthcare facilities and psychiatric hospitals','Waiting rooms, lobbies, and visitation areas','Courtyards and outdoor areas, since every Flux piece is rated for outdoor use','Dayrooms and common areas in correctional facilities and transitional housing']),
 faq=[('What makes it a behavioral health chair?','It is one-piece molded polyethylene with a ligature resistant design and no internal openings, so there are no gaps, loose parts, or places to hide contraband, and it can be weighted with sand so it is hard to lift or throw. '+SUPERV),
  ('Is it an anti ligature chair?','Norix describes the Flux as a ligature resistant design with no internal openings. The armless shape also leaves no arm openings to tie off on.'),
  faq_out('Flux Guest Armless Chair'),faq_ballast('chair',gravel=True),FAQ_CLEAN],
 series=FLUX_SERIES,
 mt='Norix Flux Armless Behavioral Health Chair - FEN09 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Flux Guest Armless Chair is a slim, one-piece molded behavioral health chair with a ligature resistant design and a ballast port, for indoor and outdoor use. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('behavioral health chair','the H1, the first sentence, the "Where to Use This Behavioral Health Chair" heading, an FAQ, the meta title, and the meta description','The secondary keyword "anti ligature chair" is in the second paragraph and an FAQ. I wrote "ligature resistant" where I quote Norix, because that is the spec sheet wording.'),
  FLUX_COMP,
  FLUX_REF,
  FLUX_PRICE.format('$585','$468.00','$585'),
  FLUX_OPT,
  FLUX_OUT,
  'Seat width: our current page says 18.2”. The armless spec sheet gives no seat width, so I left it out.',
  'Weight: the price list says 20 lbs; the spec sheet, our page, and the worksheet (row 415) say 21 lbs, so I used 21.',
  flux_imgs('Clay and Sage photos','Twilight, Cove, Sand, and Dove','Fenix_armless_tw_web.jpg'),
  OLD_ABOUT])

h='norix-flux-lounge-arm-chair-fen10'
add(tab='FEN10 - Flux Lounge Arm Chair',short='FEN10: Flux Lounge Arm Chair',handle=h,
 src='https://norix.com/product/flux-lounge-arm-chair/',
 specs=[('FEN10 Flux Lounge Arm Chair',U+'2026/04/FEN10-Flux-Lounge-Arm-Chair-1.pdf')],
 kw='Primary: behavioral health lounge chair (10/mo). Secondary: lounge chair (53,000, KD4) as support only. Ricky\'s note: lounge chair is huge but home intent.',
 primary='behavioral health lounge chair',kwlist=['behavioral health lounge chair','lounge chair','ligature resistant','ballast'],
 h1='Norix Flux Behavioral Health Lounge Chair with Arms – FEN10',cur_h1=C(h)['cur_h1'],
 sub='Wide One-Piece Molded Lounge Chair with Arms, a Ballast Port, and a Ligature Resistant Design, for Indoor and Outdoor Use',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Flux Lounge Arm Chair** is a wide, one-piece molded behavioral health lounge chair for dayrooms, TV rooms, and lounges where residents sit for longer periods. It has a lower 17” seat, a 20.8” wide seat with arms, and a ligature resistant design with no internal openings.',
  'A recessed foot cavity lets residents bring their heels under their knees. '+flux_intro2()],
 bullets=flux_b('28.1”W×26.8”D×32.9”H','32 lbs','17” seat height, 20.8” seat width','26.1”'),
 models=['**FEN10 – Lounge Arm Chair:** 28.1”W×26.8”D×32.9”H, 32 lbs',
  '**Options:** Bolt-down kit (C011-062) and factory ballasting (50 lbs), specified at the time of order'],
 install=flux_inst(),
 apps=apps('Where to Use This Behavioral Health Lounge Chair','The Norix Flux Lounge Arm Chair suits rooms where people relax for longer, and where a lounge chair has to be safe, heavy, and easy to clean.',
  ['Dayrooms, TV rooms, and lounges in behavioral healthcare facilities and psychiatric hospitals','Lobbies and family visiting areas','Courtyards and outdoor areas, since every Flux piece is rated for outdoor use','Dayrooms and common areas in correctional facilities and transitional housing']),
 faq=[('How is a behavioral health lounge chair different from a regular lounge chair?','A regular lounge chair has cushions, frames, and fasteners. The Flux is one piece of molded polyethylene with a ligature resistant design and no internal openings, so there is nothing to take apart, hide things in, or tie off on, and it can be weighted with sand. '+SUPERV),
  faq_out('Flux Lounge Arm Chair'),faq_ballast('chair'),FAQ_CLEAN],
 series=FLUX_SERIES,
 mt='Norix Flux Behavioral Health Lounge Chair - FEN10 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Flux Lounge Arm Chair is a wide, one-piece molded behavioral health lounge chair with a ligature resistant design and a ballast port, for indoor and outdoor use. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('behavioral health lounge chair','the H1, the first sentence, the "Where to Use This Behavioral Health Lounge Chair" heading, an FAQ, the meta title, and the meta description','As Ricky noted, "lounge chair" is home intent, so it is used only as support (in the FAQ question and the body).'),
  FLUX_COMP,
  FLUX_REF,
  FLUX_PRICE.format('$685','$548.00','$685'),
  FLUX_OPT,
  FLUX_OUT,
  'Arm height: our current page says 28.1” (the overall width). The spec sheet says 26.1”, so I used the spec sheet.',
  flux_imgs('Sand and Cove photos','Twilight, Sage, Clay, and Dove','Fenix_Lounge_arm_tw_web.jpg')+' '+FLUX_SCENE,
  OLD_ABOUT])

h='norix-flux-lounge-armless-chair-fen11'
add(tab='FEN11 - Flux Lounge Armless Chair',short='FEN11: Flux Lounge Armless Chair',handle=h,
 src='https://norix.com/product/flux-lounge-armless-chair/',
 specs=[('FEN11 Flux Lounge Armless Chair',U+'2026/01/FEN11-Flux-Lounge-Armless-Chair.pdf')],
 kw='Primary: behavioral health seating (80/mo). Ricky\'s note: armless version of the Flux lounge chair.',
 primary='behavioral health seating',kwlist=['behavioral health seating','ligature resistant','armless','ballast'],
 h1='Norix Flux Armless Lounge Chair for Behavioral Health Seating – FEN11',cur_h1=C(h)['cur_h1'],
 sub='One-Piece Molded Armless Lounge Chair with a Ballast Port and a Ligature Resistant Design, for Indoor and Outdoor Use',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Flux Lounge Armless Chair** is one-piece molded behavioral health seating for dayrooms, lounges, and TV rooms. It is the armless version of the Flux lounge chair, with the same low 17” seat and soft, organic shape, and a ligature resistant design with no internal openings.',
  'Without arms it is easy to get in and out of and fits side by side in a row. A recessed foot cavity lets residents bring their heels under their knees. '+flux_intro2()],
 bullets=flux_b('23.1”W×27.1”D×32.9”H','25 lbs','17” seat height'),
 models=['**FEN11 – Lounge Armless Chair:** 23.1”W×27.1”D×32.9”H, 25 lbs',
  '**Options:** Bolt-down kit (C011-062) and factory ballasting (50 lbs), specified at the time of order'],
 install=flux_inst(),
 apps=apps('Behavioral Health Seating Applications','The Norix Flux Lounge Armless Chair suits lounges that need relaxed, safe seating that can be set in rows or groups.',
  ['Dayrooms, TV rooms, and lounges in behavioral healthcare facilities and psychiatric hospitals','Waiting rooms and visitation areas','Courtyards and outdoor areas, since every Flux piece is rated for outdoor use','Dayrooms and common areas in correctional facilities and transitional housing']),
 faq=[('What should I look for in behavioral health seating?','Look for one-piece construction with no gaps or loose parts, a ligature resistant design, enough weight that a chair cannot easily be lifted or thrown, and a surface that takes hospital-grade disinfectants. The Flux Lounge Armless Chair has all four. '+SUPERV),
  ('Can it be set side by side?','Yes. Without arms the chair is 23.1” wide, so several can sit in a row in a lounge or along a wall.'),
  faq_out('Flux Lounge Armless Chair'),faq_ballast('chair'),FAQ_CLEAN],
 series=FLUX_SERIES,
 mt='Norix Flux Armless Behavioral Health Seating - FEN11 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Flux Lounge Armless Chair is one-piece molded behavioral health seating with a ligature resistant design and a ballast port, for indoor and outdoor lounges. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('behavioral health seating','the H1, the first sentence, the "Behavioral Health Seating Applications" heading, an FAQ, the meta title, and the meta description'),
  FLUX_COMP,
  FLUX_REF,
  FLUX_PRICE.format('$635','$508.00','$635'),
  FLUX_OPT,
  FLUX_OUT,
  'Images: the 4 current images are kept (Sage photo, Twilight photo, and the two color charts). The Twilight photo is small (349×428, below the 500×500 minimum). Norix has a 600×600 Twilight photo (Flux_Lounge_armless_tw_web.jpg) and the other colors (Cove, Clay, Sand, Dove). Would you like me to replace the small Twilight photo and add two or three colors?',
  OLD_ABOUT])

h='norix-flux-rocker-fen14'
add(tab='FEN14 - Flux Rocker',short='FEN14: Flux Rocker',handle=h,
 src='https://norix.com/product/flux-rocker/',
 specs=[('FEN14 Flux Rocker',U+'2026/04/FEN14-Flux-Rocker-1.pdf')],
 kw='Primary: heavy duty rocking chair (150/mo, KD0). Secondary: behavioral health rocking chair (10). Ricky\'s note: parent topic is log rocking chair (home intent); lead with behavioral health.',
 primary='heavy duty rocking chair',kwlist=['heavy duty rocking chair','behavioral health rocking chair','rocking','750 lbs'],
 h1='Norix Flux Heavy Duty Rocking Chair for Behavioral Health – FEN14',cur_h1=C(h)['cur_h1'],
 sub='One-Piece Molded Rocker with a Gentle Fidget Rocker Motion, a Ballast Port, and a Ligature Resistant Design',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Flux Rocker** is a heavy duty rocking chair for behavioral healthcare and correctional facilities, molded in one piece and tested to a 750 lb static load. Its Fidget Rocker design gives a gentle rocking motion meant to help soothe and comfort residents, and it has a ligature resistant design with no internal openings.',
  'As a behavioral health rocking chair, it rocks on its molded base, with no runners, springs, or moving parts. A recessed foot cavity lets residents bring their heels under their knees. '+flux_intro2(rock=True)],
 bullets=flux_b('28.1”W×28.9”D×32.8”H','32 lbs','16.9” seat height, 20.8” seat width','26”',rock=True),
 models=['**FEN14 – Rocker:** 28.1”W×28.9”D×32.8”H, 32 lbs',
  '**Options:** Factory ballasting (50 lbs), specified at the time of order'],
 install=flux_inst(),
 apps=apps('Where to Use a Heavy Duty Rocking Chair','The Norix Flux Rocker suits calming rooms and lounges, where a gentle rocking motion helps residents relax and the chair has to stand up to hard use.',
  ['Comfort rooms, sensory rooms, and lounges in behavioral healthcare facilities and psychiatric hospitals','Dayrooms and TV rooms, including youth and adolescent units','Courtyards and outdoor areas, since every Flux piece is rated for outdoor use','Dayrooms in correctional facilities and transitional housing']),
 faq=[('What makes the Flux a heavy duty rocking chair?','It is one piece of high-impact polyethylene, tested to a 750 lb static load and drop tested to twice the BIFMA X5.4 impact force. There are no runners, joints, or fasteners to loosen or break.'),
  ('Is it a behavioral health rocking chair?','Yes. It has a ligature resistant design with no internal openings and no moving parts, and it can be weighted with up to 100 lbs of sand. '+SUPERV),
  ('Can the rocker be bolted down?','No. Norix does not offer a bolt-down kit for the rocker, since it has to rock. Order factory ballasting (50 lbs) or ballast it on site with dry sand to make it heavier.'),
  faq_out('Flux Rocker'),FAQ_CLEAN],
 series=FLUX_SERIES,
 mt='Norix Flux Heavy Duty Rocking Chair - FEN14 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Flux Rocker is a one-piece molded heavy duty rocking chair for behavioral health, with a gentle rocking motion and a ligature resistant design, tested to 750 lbs. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('heavy duty rocking chair','the H1, the first sentence, the "Where to Use a Heavy Duty Rocking Chair" heading, an FAQ, the meta title, and the meta description','The secondary keyword "behavioral health rocking chair" is in the second paragraph and an FAQ. As Ricky suggested, the copy leads with behavioral health.'),
  'Research: the search results for "heavy duty rocking chair" are home and patio rockers (Semco Rockaway resin rocker rated to 600 lbs, solid wood rockers on Walmart and Lowe’s). Those pages sell on weight capacity, so I put the 750 lb static load test in the first sentence. None of them is ligature resistant or ballastable, which is where the Flux is different.',
  FLUX_REF,
  FLUX_PRICE.format('$700','$560.00','$700'),
  FLUX_OPT_R,
  'Bolt-down: our current page lists a bolt-down kit, but the spec sheet, the Norix web page, and the price list show factory ballasting only for the rocker, so I left the bolt-down kit out.',
  FLUX_OUT,
  'Rocking motion: I kept to Norix’s wording ("gentle rocking motion," "modest movement to help soothe and provide comfort"). I left out "releasing endorphins and improving blood flow" from our current page (a health claim Norix does not make).',
  flux_imgs('Dove and Sage photos','Twilight, Cove, Clay, and Sand','Fenix_rocker_tw_web.jpg')+' Norix also has a 1920×1080 photo of two Flux Rockers in a game room (Flux_Rocker_Healthcare_GameRoom.jpg).',
  OLD_ABOUT])

h='norix-flux-loveseat-fen20'
add(tab='FEN20 - Flux Loveseat',short='FEN20: Flux Loveseat',handle=h,
 src='https://norix.com/product/flux-loveseat/',
 specs=[('FEN20 Flux Loveseat',U+'2026/04/FEN20-Flux-Loveseat-1.pdf')],
 kw='Primary: behavioral health loveseat (0/mo). Secondary: behavioral health sofa (0-10). Ricky\'s note: not indexed; write for the product.',
 primary='behavioral health loveseat',kwlist=['behavioral health loveseat','behavioral health sofa','ligature resistant','ballast'],
 h1='Norix Flux Molded Behavioral Health Loveseat – FEN20',cur_h1=C(h)['cur_h1'],
 sub='Two-Seat One-Piece Molded Loveseat with a Ballast Port and a Ligature Resistant Design, for Indoor and Outdoor Use',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Flux Loveseat** is a one-piece molded behavioral health loveseat that seats two, for dayrooms, lounges, and family visiting areas. It has a 48.3” wide seat with arms, the soft, organic Flux shape, and a ligature resistant design with no internal openings.',
  'It works as a small behavioral health sofa, with no cushions, frame, or fasteners. '+flux_intro2(factory=100,what='loveseat')],
 bullets=flux_b('56.2”W×26.7”D×32.9”H','73 lbs','17” seat height, 48.3” seat width','26.1”'),
 models=['**FEN20 – Loveseat:** 56.2”W×26.7”D×32.9”H, 73 lbs',
  '**Options:** Bolt-down kit (C011-062) and factory ballasting (100 lbs), specified at the time of order'],
 install=flux_inst(factory=100),
 apps=apps('Where to Use a Behavioral Health Loveseat','The Norix Flux Loveseat suits rooms where two people sit together, such as a family visit or a quiet talk with staff.',
  ['Dayrooms, lounges, and TV rooms in behavioral healthcare facilities and psychiatric hospitals','Family visiting areas and lobbies','Courtyards and outdoor areas, since every Flux piece is rated for outdoor use','Dayrooms and visitation rooms in correctional facilities and transitional housing']),
 faq=[('Why choose a molded behavioral health loveseat over an upholstered sofa?','Upholstered sofas have seams, cushions, and frames that can be damaged, hide contraband, or soak up fluids. The Flux Loveseat is one piece of polyethylene with a ligature resistant design and no internal openings, and it takes bleach and hospital-grade disinfectants. '+SUPERV),
  faq_out('Flux Loveseat'),
  ('How do you keep the loveseat from being moved?','Fill the molded-in ballast port with up to 100 lbs of dry sand on site, or order it factory ballasted (100 lbs). An optional bolt-down kit fixes it to the floor.'),
  FAQ_CLEAN],
 series=FLUX_SERIES,
 mt='Norix Flux Behavioral Health Loveseat - FEN20 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Flux Loveseat is a one-piece molded behavioral health loveseat for two, with a ligature resistant design and a ballast port, for indoor and outdoor lounges. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('behavioral health loveseat','the H1, the first sentence, the "Where to Use a Behavioral Health Loveseat" heading, an FAQ, the meta title, and the meta description','The secondary keyword "behavioral health sofa" is in the second paragraph. I did not use "outdoor loveseat," which is the Goby Love Seat page\'s primary keyword.'),
  'Research: the search results for "behavioral health loveseat" are mostly upholstered loveseats from behavioral health makers (Knú, OFS Serony, Kwalu, Stance). The Flux is molded, so the FAQ explains why that matters (no seams or cushions, bleach cleanable).',
  FLUX_REF,
  FLUX_PRICE.format('$1,020','$816.00','$1,020'),
  'Options: the price list shows the bolt-down kit (C011-062) at $100 and factory ballasting at $84 (list). They are in the text but are not variants.',
  'Factory ballasting: our current page and the price list say 50 lbs. The spec sheet and the Norix web page say 100 lbs for the loveseat, so I used 100.',
  FLUX_OUT,
  flux_imgs('Cove and Clay photos','Twilight, Sage, Sand, and Dove','Flux_loveseat_tw_web.jpg')+' '+FLUX_SCENE,
  OLD_ABOUT])

h='norix-flux-side-table-fen40'
add(tab='FEN40 - Flux Side Table',short='FEN40: Flux Side Table',handle=h,
 src='https://norix.com/product/flux-side-table/',
 specs=[('FEN40 Flux Side Table',U+'2026/04/FEN40-Flux-Side-Table-1.pdf')],
 kw='Primary: behavioral health side table (0/mo). Ricky\'s note: not indexed; write for the product.',
 primary='behavioral health side table',kwlist=['behavioral health side table','ligature resistant','ballast'],
 h1='Norix Flux Molded Behavioral Health Side Table – FEN40',cur_h1=C(h)['cur_h1'],
 sub='One-Piece Molded Side Table with a Ballast Port and a Ligature Resistant Design, to Pair with Flux Seating Indoors or Outdoors',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Flux Side Table** is a one-piece molded behavioral health side table that sits beside Flux chairs, loveseats, and benches in dayrooms and lounges. It is 24”×20” and 18.1” high, with the same soft Flux shape and a ligature resistant design with no internal openings.',
  flux_intro2(what='table')],
 bullets=flux_b('24”W×20”D×18.1”H','18 lbs',foot=False),
 models=['**FEN40 – Side Table:** 24”W×20”D×18.1”H, 18 lbs',
  '**Options:** Bolt-down kit (C011-062) and factory ballasting (50 lbs), specified at the time of order'],
 install=flux_inst(),
 apps=apps('Where to Use a Behavioral Health Side Table','The Norix Flux Side Table suits lounges and dayrooms that need a surface beside the seating, without loose parts or sharp corners.',
  ['Dayrooms, lounges, and TV rooms in behavioral healthcare facilities and psychiatric hospitals','Lobbies, waiting rooms, and visitation areas','Courtyards and outdoor areas, since every Flux piece is rated for outdoor use','Dayrooms and common areas in correctional facilities and transitional housing']),
 faq=[('What makes it a behavioral health side table?','It is one piece of molded polyethylene with a ligature resistant design and no internal openings, so there are no drawers, legs, or fasteners to take apart or hide things in, and it can be weighted or bolted down.'),
  faq_out('Flux Side Table'),faq_ballast('table'),FAQ_CLEAN],
 series=FLUX_SERIES,
 mt='Norix Flux Behavioral Health Side Table - FEN40 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Flux Side Table is a one-piece molded behavioral health side table with a ligature resistant design and a ballast port, to pair with Flux seating indoors or out. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('behavioral health side table','the H1, the first sentence, the "Where to Use a Behavioral Health Side Table" heading, an FAQ, the meta title, and the meta description'),
  'Research: the search results for "behavioral health side table" are maker pages (Spec Furniture, Stance, Krug) and our Cortech Summit side table. They mostly give sizes and safety features, so the copy gives the size up front and the FAQ explains the safety features.',
  FLUX_REF,
  FLUX_PRICE.format('$545','$436.00','$545'),
  FLUX_OPT,
  'Left out: "recessed foot cavity" and "behavioral health chair" from our current page. The Norix web page shows the same foot cavity text on every Flux piece, but it describes a chair feature, not a table.',
  FLUX_OUT,
  'Images: the 4 current images are kept (Dove photo, Twilight photo, and the two color charts). The Twilight photo is small (373×319, below the 500×500 minimum). Norix has a 600×600 Twilight photo (Flux_sidetable_tw_web.jpg) and the other colors (Cove, Sage, Clay, Sand). Would you like me to replace the small Twilight photo and add two or three colors? '+FLUX_SCENE,
  OLD_ABOUT])

h='norix-flux-bench-fen151'
add(tab='FEN151 - Flux Bench',short='FEN151: Flux Bench',handle=h,
 src='https://norix.com/product/flux-bench/',
 specs=[('FEN15 Flux Bench',U+'2026/08/FEN15-Flux-Bench.pdf')],
 kw='Primary: behavioral health bench (0/mo). Ricky\'s note: not indexed; write for the product. (Outdoor bench is the Kube bench page\'s keyword.)',
 primary='behavioral health bench',kwlist=['behavioral health bench','ligature resistant','backless','ballast'],
 h1='Norix Flux Molded Behavioral Health Bench – FEN151',cur_h1=C(h)['cur_h1'],
 sub='48” Backless One-Piece Molded Bench with a Ballast Port and a Ligature Resistant Design, for Indoor and Outdoor Use',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Flux Bench** is a 48” backless, one-piece molded behavioral health bench for lobbies, hallways, dayrooms, and courtyards. It seats several people, matches the soft shape of the Flux chairs, and has a ligature resistant design with no internal openings.',
  flux_intro2(what='bench')],
 bullets=flux_b('48”W×20”D×18.1”H','36 lbs',foot=False),
 models=['**FEN151 – Bench:** 48”W×20”D×18.1”H, 36 lbs',
  '**Options:** Bolt-down kit (C011-062) and factory ballasting (50 lbs), specified at the time of order'],
 install=flux_inst(),
 apps=apps('Where to Use a Behavioral Health Bench','The Norix Flux Bench suits busy spaces that need seating for several people, with no back or arms to tie off on and nothing to take apart.',
  ['Dayrooms, hallways, and activity rooms in behavioral healthcare facilities and psychiatric hospitals','Lobbies, waiting rooms, and visitation areas','Courtyards and outdoor areas, since every Flux piece is rated for outdoor use','Dayrooms and common areas in correctional facilities and transitional housing']),
 faq=[('What makes it a behavioral health bench?','It is one piece of molded polyethylene with a ligature resistant design and no internal openings, no back or arms, and no fasteners, and it can be weighted or bolted down so it stays in place. '+SUPERV),
  faq_out('Flux Bench'),faq_ballast('bench'),FAQ_CLEAN],
 series=FLUX_SERIES,
 mt='Norix Flux Behavioral Health Bench - FEN151 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Flux Bench is a 48” backless, one-piece molded behavioral health bench with a ligature resistant design and a ballast port, for indoor and outdoor use. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('behavioral health bench','the H1, the first sentence, the "Where to Use a Behavioral Health Bench" heading, an FAQ, the meta title, and the meta description','I did not use "outdoor bench," which Ricky assigned to the Kube bench page.'),
  'Research: the search results for "behavioral health bench" are maker pages (Stance Onward bench, Spec Furniture) and our own behavioral healthcare collection. Stance sells a welded metal bench; the Flux is molded, so the copy explains the one-piece, ballastable design.',
  FLUX_REF,
  FLUX_PRICE.format('$695','$556.00','$695'),
  FLUX_OPT,
  'Model number: the Norix spec sheet is titled FEN15; the price list, our page, and the worksheet (row 395) use FEN151. I used FEN151.',
  'Left out: "recessed foot cavity" from our current page. The Norix web page shows the same foot cavity text on every Flux piece, but it describes a chair feature (heels under the knees), not a backless bench.',
  FLUX_OUT,
  'Images: the 4 current images are kept (Twilight photo, Sand photo, and the two color charts). The Twilight photo is small (431×253, below the 500×500 minimum). Norix has a 600×600 Twilight photo (Fenix_bench_tw_web.jpg) and the other colors (Cove, Sage, Clay, Dove). Would you like me to replace the small Twilight photo and add two or three colors? Norix also has a 2560×1440 lobby photo with Flux benches and lounge chairs (Flux_TV_Lobby_people_web-scaled.jpg).',
  OLD_ABOUT])

# ---------- Goby (3) ----------
GOBY_SERIES=[
('h3','[H2] About the Norix Goby Outdoor Series'),
('p','Goby is a Norix collection of one-piece rotationally molded outdoor seating and tables. Its curved shapes are meant to make courtyards and outdoor recreation areas feel calm and relaxed, a place for rest, quiet time, and conversation, while the solid molded build stands up to hard use and the weather.'),
('p','The Goby series includes:'),
('b1','**Lounge Chair:** A wide, low lounge chair (G10)'),
('b1','**Love Seat:** A two-seat version of the lounge chair (G20)'),
('b1','**Coffee Table:** A low table sized for the lounge chair and love seat (G50)'),
('b1','**Other Norix Outdoor Seating:** Coupe, Flux, Pax, Kube, and Riptide'),
]
GOBY_NEW='New series section: the three Goby products share a new "About the Norix Goby Outdoor Series" section based on the Norix Goby brochure and the Seating Guide. It has no links to individual products. Please review it here; any changes will be applied to all three Goby tabs.'
GOBY_REF='Series section: same "About the Norix Goby Outdoor Series" section as the G10 Goby Lounge Chair tab.'
GOBY_LIG='Ligature resistance: the Norix Seating Guide does not list Goby as ligature resistant (it lists Flux, for example), so the copy does not call it ligature resistant or anti-ligature.'
GOBY_OPT='Options: the price list shows bolt-down plates (C011-TK-001) at $250 (list). They are in the text but are not a variant. Goby ballast is on site only (no factory ballasting).'
GOBY_COMP='Research: as Ricky noted, the search results are home patio furniture (big-box and patio retailers, POLYWOOD, Grosfillex). Commercial outdoor pages sell on durability, UV resistance, and weight, so the copy leads with the commercial and behavioral health use, then gives those points: one-piece molded polyethylene, UV stabilizers, ballast, and bolt-down plates.'
GOBY_PHOTO='Norix also has a 2000×1133 photo of Goby lounge chairs, a love seat, and a coffee table in a courtyard (OutDoorSpace_web.jpg). Would you like it added to the three Goby pages?'
def goby_b(size,weight,seat=None,load=500,ballast=50,table=False):
    b=['**Construction:** One-piece, rotationally molded high-impact polyethylene with UV stabilizers',
       '**UV Resistance:** Enhanced UV resistant formulation for indoor and outdoor use',
       '**Glides:** Adjustable, removable glides level it on uneven ground',
       '**Rounded Edges:** Smooth, rounded edges for safety',
       TRU, CHEM, f'**Overall Size:** {size}']
    if seat: b.append(f'**Seat Height:** {seat}')
    b+=[f'**Weight:** {weight}',SEATC.replace('**Colors:**','**Colors:**'),f'**Static Load Testing:** Tested to {load} lbs',DROP]
    if not table: b.append('**Flammability Standards:** California Technical Bulletins 133 and 117; UL 1056; ASTM E1537')
    b+=[GG,MOLD_CLEAN,'**Warranty:** 5-year limited replacement warranty',INOUT,USA]
    return b
def goby_inst(ballast):
    return ['**Assembly:** None required',f'**Ballast:** Can be ballasted on site with up to {ballast} lbs of dry sand or gravel (not supplied by Norix)']
GOBY_APPS=['Courtyards and outdoor recreation areas in behavioral healthcare facilities and psychiatric hospitals','Outdoor recreation yards and courtyards in correctional and detention facilities','Patios and outdoor spaces at transitional housing, shelters, and residential treatment centers','Indoor dayrooms and lounges, since Goby is also rated for indoor use']

h='norix-g10-goby-outdoor-lounge-chair'
add(tab='G10 - Goby Outdoor Lounge Chair',short='G10: Goby Outdoor Lounge Chair',handle=h,
 src='https://norix.com/product/goby-lounge-chair/',
 specs=[('G10 Goby Lounge Chair',U+'2024/12/G10-Goby-Lounge-Chair.pdf')],
 kw='Primary: outdoor lounge chair (6,700/mo, KD5). Ricky\'s note: home intent; lead with commercial / behavioral health in the copy.',
 primary='outdoor lounge chair',kwlist=['outdoor lounge chair','commercial','behavioral health','uv'],
 h1='Norix Goby Molded Outdoor Lounge Chair – G10',cur_h1=C(h)['cur_h1'],
 sub='Wide One-Piece Molded Lounge Chair with UV Stabilizers and Adjustable Glides, for Courtyards and Outdoor Recreation Areas',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Goby Lounge Chair** is a commercial-grade, one-piece molded outdoor lounge chair for courtyards and outdoor recreation areas in behavioral healthcare, correctional, and residential facilities. Its wide, curved shape invites residents to sit back and relax, and it has no cushions, frames, or fasteners to wear out or take apart.',
  'The high-impact polyethylene has UV stabilizers to reduce fading, and adjustable glides level the chair on uneven ground. It can be ballasted on site with up to 50 lbs of dry sand or gravel, and bolt-down plates are available.'],
 bullets=goby_b('44”W×31.4”D×29.5”H','38 lbs','15.8”'),
 models=['**G10 – Lounge Chair:** 44”W×31.4”D×29.5”H, 38 lbs',
  '**Options:** Bolt-down plates (C011-TK-001), specified at the time of order'],
 install=goby_inst(50),
 apps=apps('Where to Use This Outdoor Lounge Chair','The Norix Goby Lounge Chair suits outdoor spaces where residents can rest and spend time outside, and where furniture has to stay outside in all weather.',GOBY_APPS),
 faq=[('Is the Goby an outdoor lounge chair for commercial use?','Yes. Norix sells the Goby for institutional use. It is one piece of high-impact polyethylene with UV stabilizers, tested to a 500 lb static load and drop tested to twice the BIFMA X5.4 impact force, with a 5-year limited replacement warranty.'),
  ('Can it stay outside all year?','Yes. The enhanced UV resistant formulation reduces fading, the polyethylene does not rust or rot, and it can be cleaned with bleach solutions.'),
  ('How do you keep it in place?','Fill it on site with up to 50 lbs of dry sand or gravel, or fix it to the ground with optional bolt-down plates. Adjustable glides keep it level on uneven ground.'),
  FAQ_CLEAN],
 series=GOBY_SERIES,
 mt='Norix Goby Molded Outdoor Lounge Chair - G10 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Goby Lounge Chair is a one-piece molded, commercial-grade outdoor lounge chair with UV stabilizers and adjustable glides, for facility courtyards. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('outdoor lounge chair','the H1, the first sentence, the "Where to Use This Outdoor Lounge Chair" heading, an FAQ, the meta title, and the meta description','As Ricky suggested, the copy leads with commercial and behavioral health use.'),
  GOBY_COMP,
  GOBY_NEW,
  'Prices checked: $993.60 is 80% of the Norix list price of $1,242 (compare-at $1,242). No change.',
  GOBY_OPT,
  GOBY_LIG,
  'Images: the 4 current images are kept (Dove, Clay, and Sage photos and the color chart). Norix has 600×600 photos in Twilight, Cove, and Sand (e.g. Goby_lng_twilight_web.jpg). '+GOBY_PHOTO,
  OLD_ABOUT])

h='norix-g20-goby-outdoor-love-seat'
add(tab='G20 - Goby Outdoor Love Seat',short='G20: Goby Outdoor Love Seat',handle=h,
 src='https://norix.com/product/goby-love-seat/',
 specs=[('G20 Goby Love Seat',U+'2024/12/G20-Goby-Love-Seat.pdf')],
 kw='Primary: outdoor loveseat (7,100/mo, KD0). Ricky\'s note: home intent; lead with commercial / behavioral health in the copy.',
 primary='outdoor loveseat',kwlist=['outdoor loveseat','love seat','commercial','behavioral health'],
 h1='Norix Goby Molded Outdoor Loveseat – G20',cur_h1=C(h)['cur_h1'],
 sub='Two-Seat One-Piece Molded Love Seat with UV Stabilizers and Adjustable Glides, for Courtyards and Outdoor Recreation Areas',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Goby Love Seat** is a commercial-grade, one-piece molded outdoor loveseat that seats two, for courtyards and outdoor recreation areas in behavioral healthcare, correctional, and residential facilities. It has the same wide, curved shape as the Goby lounge chair, with no cushions, frames, or fasteners to wear out or take apart.',
  'The high-impact polyethylene has UV stabilizers to reduce fading, and adjustable glides level it on uneven ground. It can be ballasted on site with up to 100 lbs of dry sand or gravel, and bolt-down plates are available.'],
 bullets=goby_b('75.5”W×31.4”D×29.5”H','72 lbs','15.8”'),
 models=['**G20 – Love Seat:** 75.5”W×31.4”D×29.5”H, 72 lbs',
  '**Options:** Bolt-down plates (C011-TK-001), specified at the time of order'],
 install=goby_inst(100),
 apps=apps('Where to Use This Outdoor Loveseat','The Norix Goby Love Seat suits outdoor spaces where two people sit together, such as a family visit, a group activity, or quiet time outside.',GOBY_APPS),
 faq=[('Is the Goby an outdoor loveseat for commercial use?','Yes. Norix sells the Goby for institutional use. It is one piece of high-impact polyethylene with UV stabilizers, tested to a 500 lb static load and drop tested to twice the BIFMA X5.4 impact force, with a 5-year limited replacement warranty.'),
  ('Can it stay outside all year?','Yes. The enhanced UV resistant formulation reduces fading, the polyethylene does not rust or rot, and it can be cleaned with bleach solutions.'),
  ('How do you keep it in place?','Fill it on site with up to 100 lbs of dry sand or gravel, or fix it to the ground with optional bolt-down plates. Adjustable glides keep it level on uneven ground.'),
  FAQ_CLEAN],
 series=GOBY_SERIES,
 mt='Norix Goby Molded Outdoor Loveseat - G20 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Goby Love Seat is a one-piece molded, commercial-grade outdoor loveseat for two, with UV stabilizers and adjustable glides, for facility courtyards. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('outdoor loveseat','the H1, the first sentence, the "Where to Use This Outdoor Loveseat" heading, an FAQ, the meta title, and the meta description','Norix spells it "Love Seat," so the product name keeps that spelling and the keyword uses "loveseat." The URL is unchanged.'),
  GOBY_COMP,
  GOBY_REF,
  'Prices checked: $1,449.60 is 80% of the Norix list price of $1,812 (compare-at $1,812). No change.',
  GOBY_OPT,
  'Ballast: our current page says on-site ballasting 50 lbs. The love seat spec sheet says up to 100 lbs, so I used 100.',
  GOBY_LIG,
  'Images: the 4 current images are kept (Sand, Cove, and Twilight photos and the color chart). Norix has 600×600 photos in Sage, Clay, and Dove (e.g. Goby_loveseat_sage_web.jpg). '+GOBY_PHOTO,
  OLD_ABOUT])

h='norix-g50-goby-outdoor-coffee-table'
add(tab='G50 - Goby Outdoor Coffee Table',short='G50: Goby Outdoor Coffee Table',handle=h,
 src='https://norix.com/product/goby-table/',
 specs=[('G50 Goby Table',U+'2024/12/G50-Goby-Table.pdf')],
 kw='Primary: outdoor coffee table (14,000/mo, KD0). Ricky\'s note: home intent; lead with commercial / behavioral health in the copy.',
 primary='outdoor coffee table',kwlist=['outdoor coffee table','commercial','behavioral health','uv'],
 h1='Norix Goby Molded Outdoor Coffee Table – G50',cur_h1=C(h)['cur_h1'],
 sub='Low One-Piece Molded Table with UV Stabilizers and Adjustable Glides, to Pair with Goby Seating in Courtyards',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Goby Coffee Table** is a commercial-grade, one-piece molded outdoor coffee table for courtyards and outdoor recreation areas in behavioral healthcare, correctional, and residential facilities. It is 43.5”×26” and 15.5” high, sized to sit in front of the Goby lounge chair and love seat.',
  'The high-impact polyethylene has UV stabilizers to reduce fading, and adjustable glides level the table on uneven ground. It can be ballasted on site with up to 100 lbs of dry sand or gravel, and bolt-down plates are available.'],
 bullets=goby_b('43.5”W×26”D×15.5”H','35 lbs'),
 models=['**G50 – Coffee Table:** 43.5”W×26”D×15.5”H, 35 lbs',
  '**Options:** Bolt-down plates (C011-TK-001), specified at the time of order'],
 install=goby_inst(100),
 apps=apps('Where to Use This Outdoor Coffee Table','The Norix Goby Coffee Table suits outdoor seating areas that need a low surface for drinks, games, or activities, and has to stay outside in all weather.',GOBY_APPS),
 faq=[('Is the Goby an outdoor coffee table for commercial use?','Yes. Norix sells the Goby for institutional use. It is one piece of high-impact polyethylene with UV stabilizers, tested to a 500 lb static load and drop tested to twice the BIFMA X5.4 impact force, with a 5-year limited replacement warranty.'),
  ('Can it stay outside all year?','Yes. The enhanced UV resistant formulation reduces fading, the polyethylene does not rust or rot, and it can be cleaned with bleach solutions.'),
  ('How do you keep it in place?','Fill it on site with up to 100 lbs of dry sand or gravel, or fix it to the ground with optional bolt-down plates. Adjustable glides keep it level on uneven ground.'),
  FAQ_CLEAN],
 series=GOBY_SERIES,
 mt='Norix Goby Molded Outdoor Coffee Table - G50 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Goby Coffee Table is a one-piece molded, commercial-grade outdoor coffee table with UV stabilizers and adjustable glides, to pair with Goby seating. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('outdoor coffee table','the H1, the first sentence, the "Where to Use This Outdoor Coffee Table" heading, an FAQ, the meta title, and the meta description','As Ricky suggested, the copy leads with commercial and behavioral health use.'),
  GOBY_COMP,
  GOBY_REF,
  'Prices checked: $856.80 is 80% of the Norix list price of $1,071 (compare-at $1,071). No change.',
  GOBY_OPT,
  'Ballast: our current page says on-site ballasting 50 lbs. The table spec sheet says up to 100 lbs, so I used 100.',
  GOBY_LIG,
  'Images: the 4 current images are kept (Twilight, Dove, and Sand photos and the color chart). The Twilight photo is 592×373 (below 500 high). Norix has 600×600 photos in Cove, Sage, and Clay (e.g. Goby_Table_cove_web.jpg). '+GOBY_PHOTO,
  OLD_ABOUT])

# ---------- Coupe (1) ----------
h='norix-cp10-coupe-outdoor-lounge-chair'
add(tab='CP10 - Coupe Indoor / Outdoor Lounge Chair',short='CP10: Coupe Indoor / Outdoor Lounge Chair',handle=h,
 src='https://norix.com/product/coupe/',
 specs=[('CP10 Coupe Lounge Chair',U+'2025/04/CP10-Coupe-Lounge-Chair.pdf')],
 kw='Primary: indoor outdoor furniture (600/mo, KD30). Ricky\'s note: KD 30, the hardest term in the set.',
 primary='indoor outdoor furniture',kwlist=['indoor outdoor furniture','drain','commercial','behavioral health'],
 h1='Norix Coupe Indoor/Outdoor Molded Lounge Chair – CP10',cur_h1=C(h)['cur_h1'],
 sub='One-Piece Molded Lounge Chair with UV Stabilizers, Adjustable Glides, and an Optional Drain Hole, for Dayrooms and Courtyards',cur_sub=C(h)['cur_sub'],
 intro=['The **Norix Coupe Lounge Chair** is one-piece molded indoor outdoor furniture for behavioral healthcare, correctional, and transitional housing facilities. The same chair can furnish a dayroom and a courtyard, with a simple, rounded shape and a base that sits fully on the floor.',
  'The high-impact polyethylene has an enhanced UV resistant formulation for outdoor use, takes bleach and hospital-grade disinfectants, and has adjustable glides that level it on uneven ground. For chairs that stay outside, order the CP10-D with a drain hole so rain does not collect in the seat.'],
 bullets=['**Construction:** One-piece, rotationally molded high-impact polyethylene with UV stabilizers',
  '**UV Resistance:** Enhanced UV resistant formulation for indoor and outdoor use',
  '**Drain Hole:** Optional drain hole in the seat (CP10-D)',
  '**Glides:** Adjustable, removable glides level it on uneven surfaces',
  '**Rounded Edges:** Smooth, rounded edges for safety',
  TRU, CHEM,
  '**Overall Size:** 27.7”W×27.3”D×30”H',
  '**Seat Height:** 17.1”',
  '**Weight:** 32 lbs (no drain hole) or 35 lbs (drain hole)',
  SEATC,
  '**Static Load Testing:** Tested to 750 lbs',DROP,
  '**Flammability Standards:** California Technical Bulletins 133 and 117; UL 1056; ASTM E1537',
  GG,MOLD_CLEAN,'**Warranty:** 5-year limited replacement warranty',INOUT,USA],
 models=['**CP10-N – No Drain Hole:** 27.7”W×27.3”D×30”H, 32 lbs',
  '**CP10-D – Drain Hole:** 27.7”W×27.3”D×30”H, 35 lbs',
  '**Options:** Bolt-down plates (C011-031) and factory ballasting (50 lbs), specified at the time of order'],
 install=['**Assembly:** None required','**Ballast:** Can be ballasted on site with up to 50 lbs of dry sand and gravel (not supplied by Norix), or order factory ballasting (50 lbs)'],
 apps=apps('Where to Use This Indoor Outdoor Furniture','The Norix Coupe Lounge Chair suits facilities that want one chair for inside and outside, so dayrooms, lounges, and courtyards match.',
  ['Dayrooms, lounges, and courtyards in behavioral healthcare facilities and psychiatric hospitals','Dayrooms and outdoor recreation areas in correctional and detention facilities','Common areas and patios at transitional housing, shelters, and residential treatment centers','Lobbies and waiting rooms']),
 faq=[('Is the Coupe indoor outdoor furniture?','Yes. Norix makes the Coupe from polyethylene with an enhanced UV resistant formulation that is suitable for both indoor and outdoor use, so the same chair works in a dayroom or a courtyard.'),
  ('What is the difference between the CP10-N and the CP10-D?','The CP10-D has a drain hole in the seat so rainwater runs out; it weighs 35 lbs. The CP10-N has no drain hole and weighs 32 lbs. Choose the CP10-D for chairs that will stay outside.'),
  ('How do you keep it in place?','Ballast it on site with up to 50 lbs of dry sand and gravel, order it factory ballasted (50 lbs), or fix it to the floor with optional bolt-down plates. Adjustable glides keep it level on uneven ground.'),
  FAQ_CLEAN],
 series=SEAT_SERIES,
 mt='Norix Coupe Chair, Indoor Outdoor Furniture - CP10 at Anchortex',cur_mt=C(h)['cur_mt'],
 md='Norix Coupe Lounge Chair is one-piece molded indoor outdoor furniture for facility dayrooms and courtyards, with UV stabilizers and an optional drain hole. Shop Anchortex.',cur_md=C(h)['cur_md'],
 notes=[kwnote('indoor outdoor furniture','the first sentence, the "Where to Use This Indoor Outdoor Furniture" heading, an FAQ, the meta title, and the meta description','The exact phrase does not fit naturally in the H1, so the H1 uses "Indoor/Outdoor" with the product name. I did not use "outdoor lounge chair" anywhere (including "Indoor Outdoor Lounge Chair" in the meta title), because it is the Goby Lounge Chair page\'s primary keyword.'),
  'Research: the search results for "indoor outdoor furniture" are home furniture stores (Lulu and Georgia, Living Spaces, West Elm, Herman Miller). They sell flexibility (one piece of furniture for both places) and weather resistance, so the copy leads with that, for facilities instead of homes. As Ricky noted, this is a hard keyword (KD 30), so the page is unlikely to rank for it alone; it should help with longer searches.',
  'Series section: same "About Norix Seating" section as the C920 Progress Chair tab (it already lists Coupe).',
  'Prices checked: $680 is 80% of the Norix list price of $850 for both versions (compare-at $850). No change.',
  'Options: the price list shows bolt-down plates (C011-031) at $87 and factory ballasting (50 lbs) at $84 (list). They are in the text but are not variants. The drain hole is already a variant.',
  'Ligature resistance: our current meta description says "anti-ligature," and the Coupe brochure says "Anti-Ligature Design." The spec sheet does not say ligature resistant, and the Norix Seating Guide does not list Coupe as ligature resistant. I left the claim out. Do you know which is right?',
  'Glides: the spec sheet and Seating Guide say adjustable, removable glides (as our page); the Coupe brochure says non-removable, steel encased glides. I used the spec sheet.',
  'Variant names: our variants are named "CP10-XXX-D - Drainage" and "CP10-XXX-N - No Drainage" (XXX is the Norix color code). The text uses CP10-D and CP10-N. Would you like the variant names shortened to match?',
  'Images: the 4 current images are kept (Sage, Dove, and Twilight photos and the color chart, which is named "Vesta Colors" but shows the same six colors). Norix has 600×600 photos in Clay, Cove, and Sand (e.g. Coupe_Clay.jpg) and a 1920×1080 close-up of the drain hole (Coupe_DrainHole.jpg). Would you like me to add them?',
  OLD_ABOUT])
