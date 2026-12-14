# ADS (americandetentionsupplies.com) rewrites of the 5 Evac+Chair / REX pages ADS sells (Andrew, Dec 10: "rewrite for ADS").
# Facts = the ANC pages as published Dec 10 (shopify-html/EVAC-P300/P750/P800/P900.html, REX-DCSCF.html); wording written separately for jails/prisons.
# Run `python3 -I pa.py` (from evac/) for checks + ANC/ADS 8-word overlap; `python3 -I pa.py <tabId1> ... <tabId5>` writes req_ads<n>.json.
import json,re,sys,os,html as H
exec(open('../scripts/doc-builder/build3.py').read())
AA='https://www.anchortex.com/products/'
DA='https://www.americandetentionsupplies.com/products/'
DC='https://www.americandetentionsupplies.com/collections/'
ADS_EVAC=f"[Evacuation Chairs & Stretchers]({DC}evacuation-chairs-and-evacuation-stretchers)"
ADS_RESTR=f"[Handcuffs and Restraints for Prisons and Corrections Facilities]({DC}restraints)"
SHOP='Shop American Detention Supplies.'
OPTS=['**313FP – Metal Storage Cabinet (option):** Wall or floor cabinet that keeps the chair out of sight and out of reach; made of yellow aluminum and sized for any current Evac+Chair',
      '**312 – EVAC+Alarm (option):** Battery siren, switched by key, that sounds if anyone takes the chair out of its housing']
EVAC_ADS_SERIES=[('h3','[H2] About Evac+Chair'),
 ('p','Evac+Chair has been building stairway evacuation chairs since 1982. Its chairs are designed in the United States; each one folds flat, hangs on the wall near the stairwell, and lets staff move a seated person on the stairs without lifting them.'),
 ('p','Evac+Chair models at American Detention Supplies:'),
 ('b1','**300H:** Lightweight 19 lb chair for one-person descent'),
 ('b1','**750H:** Aluminum chair with a 500 lb capacity and carry handles'),
 ('b1','**Power 800:** Battery powered chair for going up and down the stairs'),
 ('b1','**Power 900:** Battery powered chair with a 500 lb capacity and 4 speeds')]
def evac_apps(lead,extra=()):
    return [('h3','[H2] Uses in Correctional Facilities'),('p',lead),('p','Typical uses include:')]+[('b1',x) for x in extra]+[
     ('p',f"Explore our {ADS_EVAC} collection at American Detention Supplies.")]
P=[]
def add(**k): P.append(k)

add(code='300H',tab='ADS - 300H Evac+Chair Evacuation Stair Chair',handle='evac-chair-300h-evacuation-stair-chair',anc='EVAC-P300',
 ads_id='6557924589742',brand='EVAC',
 h1='Evac+Chair 300H Lightweight Evacuation Stair Chair',cur_h1='Evac+Chair 300H Evacuation Stair Chair',
 sub='19 lb Stair Chair for Evacuating Inmates, Staff, and Visitors with Limited Mobility from Upper Floors, with One Staff Member',
 cur_sub='Evac+Chair 1-300H Emergency Evacuation Stair Chair',
 intro=['The **Evac+Chair 300H** gives jail and prison staff a fast, simple way to bring a person who cannot walk down the stairs when the elevators are out of service. An elderly or injured inmate, a staff member, or a visitor sits in the chair, is strapped in, and one officer guides the chair down the steps on its braking tracks.',
  'The chair weighs just 19 lbs and holds up to 400 lbs. It hangs on the wall by the stairwell, opens in seconds, and needs no lifting, so a smaller officer can move a much larger passenger. The seat can be set flat or as a hammock to suit the person being moved.'],
 bullets=['**One-Person Use:** A single staff member guides the chair down the stairs; no carrying',
  '**Braking Tracks:** Reinforced Evac+Track friction tracks slow the chair automatically on every step',
  '**Seat:** Choose a flat seat (side panels zipped) or a hammock seat (panels unzipped and fastened underneath) each time',
  '**Passenger Straps:** Quick-release head, chest, and thigh belts, plus an over-thigh strap that works with either seat',
  '**Head Restraint:** Adjustable, to keep the passenger’s head still and secure',
  '**Handle:** Adjustable for opening the chair and for folding it away',
  '**Wheels:** Heavy duty wheels for rough ground outside the building, with rear wheel locks',
  '**Reflective Decals:** Help staff spot the chair in smoke or low light',
  '**Frame and Seat:** Blue textured powder coat frame; yellow fire retardant seat',
  '**Capacity:** 400 lbs',
  '**Chair Weight:** 19 lbs',
  '**Folded:** 20”W×8”D×41”H',
  '**Mounting:** Folds flat and hangs on the wall with the brackets supplied',
  '**Registration:** FDA registered',
  '**ADA:** Goes beyond the fire safety requirements and emergency response guidelines set to support the Americans with Disabilities Act',
  '**In the Box:** Head, chest, and thigh belts; photoluminescent sign; wall brackets; dust cover; user guide',
  '**Warranty:** Lifetime manufacturer’s warranty',
  '**Origin:** Designed in the United States'],
 models=['**300H – Evacuation Stair Chair:** 19 lbs, 400 lb capacity, flat or hammock seat, one staff member',
  '**310 – Comfy Seat (option):** Cushion that clips onto the seat, with leg straps, to make the ride more comfortable']+OPTS,
 apps=evac_apps('The 300H is a good fit for any correctional or court building with stairs, where someone who cannot use the stairs may need to be brought down during a fire or a power failure.',
  ['Multi-level housing units with older inmates or inmates with limited mobility',
   'Infirmaries and medical units above the ground floor',
   'Courthouses, sheriff’s offices, and administration buildings, for staff and visitors',
   'Juvenile detention centers and community corrections facilities']),
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**How many officers does the 300H need?**'),
  ('p','One. The officer stands behind the chair and guides it down; the tracks control the speed, so no one has to lift the passenger.'),
  ('p','**Can the 300H take someone up the stairs?**'),
  ('p','No, it is made for going down. For moving people up the stairs, look at the 750H, which can be carried, or the battery powered Power 800 and Power 900.'),
  ('p','**Where should it be kept?**'),
  ('p','On the wall at the top of the stairwell, in a spot staff can reach quickly. If chairs in housing areas are at risk of misuse, the 313FP metal cabinet and the 312 EVAC+Alarm help keep the chair secure.')],
 series=EVAC_ADS_SERIES,
 mt='Evac+Chair 300H Lightweight Evacuation Stair Chair',
 cur_mt='Evac+Chair 300H Evacuation Stair Chair | American Detention Supplies',
 md=f'Evac+Chair 300H is a 19 lb, 400 lb capacity evacuation stair chair that lets one officer move a person down the stairs. {SHOP}',  # Dec 14: shortened to 153 (Zeemal: too long; doc tab has the 182 version)
 cur_md='Government GSA pricing on Evac-Chair evacuation chairs and accessories and other top workplace safety brands.',
 notes=['Weight: ADS is 200 lbs (placeholder); ANC is 19 lbs. Change ADS to 19 to match ANC?',
  'Price: ADS $1,595 / compare-at $2,127 = same as ANC. No change.',
  'Images: ADS has the same 3 images as ANC. ANC also has the 1920×1080 stairwell photo (added Dec 2). Add it on ADS too?',
  'Subtitle: the current ADS subtitle says "1-300H". You asked to remove "1-" from all part numbers, so the new subtitle has no part number.'])

add(code='750H',tab='ADS - 750H Evac+Chair Emergency Stair Chair',handle='evac-chair-750h-evacuation-stair-chair',anc='EVAC-P750',
 ads_id='8788703903918',brand='EVAC',
 h1='Evac+Chair 750H Emergency Stair Chair with Carry Handles',cur_h1='Evac+Chair 750H Evacuation Stair Chair',
 sub='500 lb Capacity Aluminum Stair Chair That One Officer Guides Down the Stairs and 2 to 4 Staff Can Carry Up, for Jails and Prisons',
 cur_sub='Evac+Chair 750H Evacuation Stair Chair',
 intro=['The **Evac+Chair 750H** is a manual stair chair with a high strength aluminum frame, rated for passengers up to 500 lbs. In a correctional facility, one officer can guide a heavy or injured inmate down the stairs, and when someone has to go up, 2 to 4 staff can carry the chair using its extra handles.',
  'Self-braking Evac+Trac tracks hold the speed down on every step, a 4-point harness and padded headrest keep the passenger in place, and the wipeable, anti-microbial finish is easy to clean between uses. It folds for wall mounting next to the stairwell.'],
 bullets=['**Frame:** High strength aluminum, built for repeated use',
  '**Tracks:** Adjustable, self-braking Evac+Trac tracks for a controlled descent',
  '**Operator Handles:** Height-adjustable, anti-slip main handle, plus extra handles for a second operator and for carrying',
  '**Going Down:** One staff member',
  '**Going Up:** 2 to 4 staff carry the chair with the passenger seated',
  '**Harness:** Quick release 4-point harness',
  '**Headrest:** Padded head support',
  '**Wheels:** Industrial rear wheels that lock',
  '**Cleaning:** Wipeable materials and anti-microbial paint',
  '**Reflective Decals:** Easy to find in an emergency',
  '**Stairs:** Straight stairs only (not spiral), with a minimum width of 23” and an angle of 20° to 40°',
  '**Capacity:** 500 lbs',
  '**Chair Weight:** 41 lbs',
  '**Folded:** 22.4”W×10.4”D×43.3”H',
  '**Certifications:** ISO 13485 certified; CE marked; FDA registered',
  '**In the Box:** 4-point harness, padded head support, photoluminescent sign, wall hooks, dust cover, user guide',
  '**Warranty:** Lifetime manufacturer’s warranty'],
 models=['**750H – Emergency Stair Chair:** 41 lbs, aluminum frame, 500 lb capacity, one staff member going down, carried going up']+OPTS,
 apps=evac_apps('The 750H suits facilities that need to move heavier people on the stairs, or move someone up as well as down.',
  ['Housing units and dormitories on upper floors',
   'Infirmaries and medical units that move patients between floors',
   'Booking and intake areas in multi-story jails',
   'Courthouses and administration buildings']),
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**How heavy a person can the 750H carry?**'),
  ('p','Up to 500 lbs. The chair itself weighs 41 lbs.'),
  ('p','**How many staff are needed?**'),
  ('p','One to go down the stairs. To go up, the chair is carried by 2 to 4 people using the carry and operator handles.'),
  ('p','**Does it work on spiral stairs?**'),
  ('p','No. Use it on straight staircases only, 23” wide or wider, with a slope between 20° and 40°.')],
 series=EVAC_ADS_SERIES,
 mt='Evac+Chair 750H Emergency Stair Chair with Carry Handles',
 cur_mt='Evac+Chair 750H Evacuation Stair Chair | American Detention Supplies',
 md=f'Evac+Chair 750H is a 500 lb capacity emergency stair chair with self-braking tracks and carry handles for going up the stairs. {SHOP}',  # Dec 14: shortened to 160 (doc tab has the 192 version)
 cur_md='Government GSA pricing on Evac-Chair evacuation chairs and accessories and other top workplace safety brands.',
 notes=['Weight: ADS is 200 lbs (placeholder); ANC is 41 lbs. Change ADS to 41 to match ANC?',
  'Price: ADS $2,350 with NO compare-at. ANC now has compare-at $3,133.00 (your "same discount" answer, Dec 10). Add $3,133.00 on ADS too?',
  'Images: ADS has the same 2 images as ANC. No change.'])

add(code='Power 800',tab='ADS - Power 800 Evac+Chair Battery Stair Chair',handle='evac-chair-power-800-evacuation-stair-chair',anc='EVAC-P800',
 ads_id='8515897229486',brand='EVAC',
 h1='Evac+Chair Power 800 Battery-Powered Stair Chair',cur_h1='Evac+Chair Power 1-800 Battery Powered Stair Chair for Daily Care and Emergency Evacuations',
 sub='Motorized Stair Chair That Moves a Seated Passenger Up or Down the Stairs with One Staff Member, for Evacuations and Daily Moves Between Floors',
 cur_sub='Evac+Chair 1-800 Battery Powered Stair Evacuation Chair',
 intro=['The **Evac+Chair Power 800** does the climbing for staff. A seated passenger is strapped in, and one officer drives the chair up or down the stairs with a simple control panel, so an inmate, patient, or visitor with limited mobility can be moved between floors without anyone lifting them.',
  'It runs on a lithium-ion battery that recharges in 1.5 hours and lasts for 30 round trips on a 5-story building. If the battery is flat, a manual override lets the chair be used as a manual stair chair, which matters during a power failure.'],
 bullets=['**Operation:** One staff member, powered up and down the stairs',
  '**Control Panel:** Single speed, with power on/off and up and down buttons',
  '**Battery:** Rechargeable lithium-ion; full charge in 1.5 hours; 30 trips up and down a 5-story building',
  '**Without Power:** Manual override for use as a manual stair chair',
  '**Passenger:** Extra long, quick release 4-point harness and a padded headrest that adjusts for height',
  '**Track:** Adjustable stair track with tension control (tool included)',
  '**Handles:** Adjustable operator handle and extra handles for a second operator',
  '**Wheels:** Rear wheels lock',
  '**Lighting:** LED safety light and photoluminescent branding',
  '**Frame:** High strength aluminum',
  '**Cleaning:** Wipeable, flame retardant materials and anti-microbial paint',
  '**Capacity:** 350 lbs',
  '**Chair Weight:** 66 lbs',
  '**Folded:** 19.5”W×10.6”D×45”H',
  '**Certifications:** CE and ISO 9001 certified; FDA registered',
  '**ADA:** Goes beyond the fire safety requirements and emergency response guidelines set to support the Americans with Disabilities Act',
  '**In the Box:** Battery, charger, 2 keys, headrest, passenger straps, photoluminescent wall sign, wall hooks, dust cover, user guide',
  '**Warranty:** 1-year warranty'],
 models=['**Power 800 – Battery-Powered Stair Chair:** Up and down the stairs, one staff member, 350 lb capacity']+OPTS,
 apps=evac_apps('The Power 800 is for facilities where people with limited mobility need help on the stairs, in emergencies and in the daily routine.',
  ['Moving inmates between floors for medical, court, or program appointments when there is no elevator',
   'Evacuating upper floors during a fire or a power failure',
   'Infirmaries, medical units, and long-term care wings',
   'Courthouses and administration buildings']),
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**Does the Power 800 climb stairs on its own?**'),
  ('p','Yes. The motorized track carries the passenger up or down; the officer steers and uses the controls.'),
  ('p','**How much battery time does it have?**'),
  ('p','A full charge takes 1.5 hours and covers about 30 trips up and down a 5-story building.'),
  ('p','**What happens in a power failure?**'),
  ('p','Use the manual override. The chair then works as a manual stair chair.')],
 series=EVAC_ADS_SERIES,
 mt='Evac+Chair Power 800 Battery-Powered Stair Climbing Chair',
 cur_mt='Evac+Chair Power 1-800 Battery Stair Chair - Emergency Evacuation or Daily Care | American Detention Supplies',
 md=f'Evac+Chair Power 800 is a battery-powered stair chair that lets one staff member move a seated person up or down the stairs. {SHOP}',  # Dec 14: shortened to 158 (doc tab has the 195 version)
 cur_md='Government GSA pricing on Evac-Chair evacuation chairs and accessories and other top workplace safety brands.',
 notes=['Title: you asked to remove "1-" from all part numbers. The current ADS title, subtitle, and meta title say "Power 1-800"; the new H1 is "Power 800" (same as ANC). The URL already says power-800 (no change).',
  'Weight: ADS is 200 lbs (placeholder); ANC is 66 lbs. Change ADS to 66 to match ANC?',
  'Price: ADS $3,225 / compare-at $4,300 = same as ANC. No change.',
  'Images: ADS has 1 image (427×600, the same features image as ANC). ANC also has the 1920×1080 stairwell photo. Add it on ADS too?'])

add(code='Power 900',tab='ADS - Power 900 Evac+Chair Electric Stair Chair',handle='evac-chair-power-900-battery-powered-evacuation-stair-chair',anc='EVAC-P900',
 ads_id='8515897917614',brand='EVAC',
 h1='Evac+Chair Power 900 Electric Stair Climber Chair',cur_h1='Evac+Chair Power 900 Battery Powered Stair Chair',
 sub='500 lb Capacity Battery Powered Stair Chair with 4 Speeds for Moving Inmates and Patients Up or Down the Stairs with One Staff Member',
 cur_sub='Evac+Chair 1-900 Battery Powered Stair Evacuation Chair and Stair Assistance Chair for Daily Care and Evacuation Use',
 intro=['The **Evac+Chair Power 900** is Evac+Chair’s heavy capacity powered stair chair, rated for passengers up to 500 lbs. One officer drives it up or down the stairs at one of 4 speeds while the passenger stays seated and strapped in, so heavier inmates and patients can be moved between floors without lifting.',
  'The lithium-ion battery recharges in 1.5 hours and has burnout protection, and the electrical parts are non-sparking. If there is no power, staff can switch it to manual mode, so it still works in a blackout.'],
 bullets=['**Operation:** One staff member, powered up and down the stairs',
  '**Speeds:** 4-speed control panel with power on/off and up and down buttons',
  '**Capacity:** 500 lbs',
  '**Battery:** Rechargeable lithium-ion with burnout protection; full charge in 1.5 hours; 30 trips up and down a 5-story building',
  '**Without Power:** Manual stair chair mode',
  '**Track:** Automatic EVAC+TRACK release and an adjustable stair track with tension control (tool included)',
  '**Passenger:** Extra long, quick release 4-point harness and a padded orthopedic head support that adjusts for height',
  '**Electrical:** Non-sparking components to lower the risk of fire',
  '**Handles:** Adjustable operator handle and extra handles for a second operator',
  '**Wheels:** Rear wheels lock',
  '**Lighting:** LED safety light',
  '**Frame:** High strength aluminum',
  '**Cleaning:** Wipeable, flame retardant materials and anti-microbial paint',
  '**Chair Weight:** 66 lbs',
  '**Folded:** 19.5”W×10.6”D×45”H',
  '**Certifications:** CE and ISO 9001 certified; FDA registered',
  '**ADA:** Goes beyond the fire safety requirements and emergency response guidelines set to support the Americans with Disabilities Act',
  '**In the Box:** Battery, charger, 2 keys, headrest, passenger straps, photoluminescent wall sign, wall hooks, dust cover, user guide',
  '**Warranty:** Lifetime manufacturer’s warranty',
  '**Origin:** Designed in the United States'],
 models=['**Power 900 – Electric Stair Climber Chair:** 500 lb capacity, 4 speeds, up and down the stairs, one staff member']+OPTS,
 apps=evac_apps('The Power 900 suits facilities that need to move heavier people up and down the stairs, every day or in an emergency.',
  ['Infirmaries, medical units, and long-term care wings in jails and prisons',
   'Moving inmates between floors where there is no elevator, or when it is out of service',
   'Evacuating upper floors during a fire or a power failure',
   'Courthouses and administration buildings']),
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What is the difference between the Power 900 and the Power 800?**'),
  ('p','The Power 900 carries up to 500 lbs (the Power 800 carries 350 lbs), has 4 speeds instead of one, adds the automatic EVAC+TRACK release, and comes with a lifetime manufacturer’s warranty.'),
  ('p','**Is the Power 900 a wheelchair?**'),
  ('p','No. It is a folding stair chair for moving a seated person between floors; it is not meant to replace an everyday wheelchair.'),
  ('p','**Can it be used during a power outage?**'),
  ('p','Yes, in manual stair chair mode.')],
 series=EVAC_ADS_SERIES,
 mt='Evac+Chair Power 900 500 lb Electric Stair Climber Chair',
 cur_mt='Evac+Chair Power 900 Battery Stair Chair - Emergency Evacuation or Daily Care | American Detention Supplies',
 md=f'Evac+Chair Power 900 is a 500 lb capacity electric stair climber chair with 4 speeds that moves people up or down the stairs. {SHOP}',  # Dec 14: shortened (doc tab has the 189 version)
 cur_md='Government GSA pricing on Evac-Chair evacuation chairs and accessories and other top workplace safety brands.',
 notes=['Weight: ADS is 200 lbs (placeholder); ANC is 66 lbs. Change ADS to 66 to match ANC?',
  'Price: ADS $3,795 / compare-at $5,060 = same as ANC. No change.',
  'Images: ADS has 1 features image (1567×2048, a larger copy than ANC’s 784×1024). ANC also has the 1920×1080 stairwell photo. Add it on ADS too?',
  'Subtitle: the current ADS subtitle says "1-900"; the new one has no part number.'])

add(code='REX DCS/CF',tab='ADS - REX DCS/CF Correctional Stretcher',handle='rex-dcs-cf-multi-purpose-extraction-stretcher-for-correctional-facilities',anc='REX-DCSCF',
 ads_id='7410258608302',brand='REX',
 h1='Rapid Extraction Multi-Purpose Correctional Stretcher – REX DCS/CF',cur_h1='REX DCS/CF – Multi-Purpose Extraction Stretcher for Correctional Facilities',
 sub='Tri-Fold Restraint Stretcher with Humane Restraint Cuffs and a Stair Descent Brake for Cell Extractions, Man-Down Calls, and Evacuations',
 cur_sub='Rapid Extraction Rex DCS/CF Patient Evacuation Stretcher for Corrections and Detention Facilities',
 intro=['The **Rapid Extraction REX DCS/CF** is the REX stretcher built for corrections. It is a folding, wheeled stretcher with Humane Restraint ankle and wrist cuffs and a hand-operated descent brake, so a single officer can restrain an inmate and move them through the facility, down the stairs, or outside in an emergency.',
  'The three-panel aluminum frame folds small enough to store almost anywhere and is ready in under 30 seconds. It has no parts that can be turned into weapons, and the parking brake stops a restrained inmate from rolling the stretcher by shifting their weight.'],
 bullets=['**Frame:** T-6 aerospace aluminum, three folding panels',
  '**Open Size:** 75”L×26”W',
  '**Folded Size:** 25”L×18”W',
  '**Stretcher Weight:** 48 lbs',
  '**Capacity:** 400 lbs',
  '**Ready Time:** Under 30 seconds',
  '**Positions:** Works as a backboard, a rolling stretcher, or a treatment cot; supine or Fowler’s position',
  '**Restraints:** Humane Restraint ankle and wrist cuffs fasten to the frame; quick-release polypropylene chest, waist, and leg straps are pre-installed',
  '**Descent Control System:** Hand brake for stairs and steep ground; parking brake; two braking rods and an automatic emergency lock',
  '**Wheels:** Airless, puncture-proof all-terrain tires on quick-release wheels',
  '**Security:** No parts that can be used as weapons',
  '**Cleaning:** Can be hosed down',
  '**Also Has:** Flip-up headrest, adjustable pull handle, fenders, and kickstands front and rear',
  '**Colors:** Black, Blue, Red, or Yellow',
  '**Includes:** Carry case',
  '**Warranty:** 1 year',
  '**Made:** Designed and built in the USA'],
 models=['**REX DCS/CF – Correctional Facility Stretcher:** Choice of Black, Blue, Red, or Yellow'],
 apps=[('h3','[H2] Uses in Correctional Facilities'),
  ('p','The REX DCS/CF is made for jails, prisons, and detention centers where an injured, sick, or combative inmate has to be moved safely by as few officers as possible.'),
  ('p','Typical uses include:'),
  ('b1','**Cell Extractions:** Restrain the inmate on the stretcher and wheel them out of the cell'),
  ('b1','**Man-Down Calls:** Get an injured inmate or officer to medical, from a yard injury to a mass-casualty event'),
  ('b1','**Infirmary Transport:** Low loading height for moving patients inside the medical unit'),
  ('b1','**Evacuation:** Take inmates down the stairs of multi-level housing units in a fire or other emergency'),
  ('b1','**Response Teams:** One officer can do a move that would otherwise tie up several, leaving more staff free'),
  ('p',f"Explore our {ADS_EVAC} and {ADS_RESTR} collections at American Detention Supplies.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**Can a single officer handle a restrained inmate on this stretcher?**'),
  ('p','Yes. Once the inmate is restrained, one officer can roll the stretcher through the facility and use the descent brake to take it down the stairs.'),
  ('p','**What does "CF" add to the REX DCS?**'),
  ('p','The CF model is the correctional version: it comes with Humane Restraint ankle and wrist cuffs that fasten to the frame.'),
  ('p','**Can an inmate move the stretcher by rocking or shifting?**'),
  ('p','The parking brake is designed to prevent that. Always follow your facility’s policy for watching restrained inmates.')],
 series=[('h3','[H2] About Rapid Extraction'),
  ('p','REX stretchers are made in the USA by REX EMS, LLC (Rapid Extraction). Every REX folds in three and rolls on airless all-terrain wheels; the REX DCS adds the Descent Control System brake, and the REX DCS/CF adds restraints for corrections.')],
 mt='Rapid Extraction REX DCS/CF Correctional Restraint Stretcher',
 cur_mt='REX DCS/CF Multi-Purpose Extraction Stretcher for Corrections Facilities | American Detention Supplies',
 md=f'Rapid Extraction REX DCS/CF is a folding restraint stretcher with a stair descent brake that lets one officer move an inmate. {SHOP}',  # Dec 14: shortened (doc tab has the 193 version)
 cur_md='REX DCS/CF Multi-Purpose Extraction Stretcher for Corrections Facilities.',
 notes=['Weight: ADS is 50 lbs; ANC is 58 lbs (your answer: shipping weight 58). Change ADS to 58?',
  'Price: ADS $3,285 vs ANC $3,275 (no compare-at on either). Should they match?',
  'Open size: the current ADS copy says 75”×18” assembled. The new copy uses 75”×26” open, from the CF brochure, same as ANC.',
  'Brochure: the ADS page links the same REX corrections brochure PDF as ANC, and the PDF has the Anchortex logo. I left the link out of the new ADS copy. Keep it out, or add it back?',
  'Images: 7 images, same as ANC. No change.',
  'Collections: links go to the ADS Evacuation Chairs & Stretchers and Restraints collections.'])


# ADS 500H (Dec 14, step 3 of Andrew's message "make the ADS version of 500H"): new product on ADS. Facts = ANC EVAC-P500.html (pe19.py, Andrew's marks).
EVAC_ADS_SERIES_500=EVAC_ADS_SERIES[:4]+[('b1','**500H:** Bariatric chair with a 500 lb capacity and a front grip handle for a second officer')]+EVAC_ADS_SERIES[4:]
add(code='500H',tab='ADS - 500H Evac+Chair Bariatric Evacuation Chair',handle='evac-chair-500h-bariatric-evacuation-chair',anc='EVAC-P500',
 ads_id='(new)',brand='EVAC',no_mt_note=True,url_label=' (suggested, page not created yet)',anc_date='Dec 14',
 h1='Evac+Chair 500H Bariatric Evacuation Stair Chair',cur_h1='(new product on ADS, no page yet)',
 sub='500 lb Capacity Stair Chair for Jails, Prisons, and Detention Centers, with a Front Grip Handle So Two Officers Can Bring a Heavier Person Down the Stairs',
 cur_sub='(new product on ADS)',
 intro=['The **Evac+Chair 500H** is the bariatric chair in the Evac+Chair line, rated for passengers up to 500 lbs. In jails, prisons, and detention centers, it gives staff a safe way to bring a heavy, injured, or elderly inmate down the stairs when the elevators are out of service, without anyone carrying the person.',
  'One officer guides the chair down on its self-braking tracks. For a bariatric passenger, Evac+Chair recommends a second officer, who steadies the chair from the front with the fold-away grip handle and footrest. The 500H handles steep stairwells from 28° to 45°, folds flat, and hangs on the wall next to the stairs.'],
 bullets=['**Staffing:** One officer going down; a second officer can help from the front, as Evac+Chair recommends for bariatric passengers',
  '**Braking Tracks:** Reinforced, self-braking Evac+Track friction tracks slow the chair on every step',
  '**Stairs:** Steep stairwells from 28° to 45°; for going down only',
  '**Seat:** Flat seat (side panels zipped) or hammock seat (panels released and fastened underneath), set each time',
  '**Front Grip and Footrest:** Fold away when they are not needed',
  '**Passenger Straps:** 4 quick-release belts for the head, chest, thighs, and feet, plus an over-thigh strap that works with either seat',
  '**Head Restraint:** Adjustable, to keep the passenger’s head still',
  '**Handle:** Adjustable, for opening the chair and folding it away',
  '**Wheels:** Heavy duty wheels for rough ground, with rear wheel locks',
  '**Reflective Decals:** Help staff spot the chair in smoke or low light',
  '**Capacity:** 500 lbs',
  '**Chair Weight:** 29 lbs',
  '**Folded:** 20”W×9”D×45”H',
  '**Mounting:** Folds flat and hangs on the wall with the brackets supplied',
  '**Registration:** FDA registered',
  '**ADA:** Goes beyond the fire safety requirements and emergency response guidelines set to support the Americans with Disabilities Act',
  '**In the Box:** 4 passenger belts; photoluminescent sign; wall brackets; dust cover; user guide',
  '**Warranty:** Lifetime manufacturer’s warranty',
  '**Origin:** Designed in the United States'],
 models=['**500H – Bariatric Evacuation Chair:** 29 lbs, 500 lb capacity, flat or hammock seat, one or two staff members',
  '**310 – Comfy Seat (option):** Cushion that clips onto the seat, with leg straps, to make the ride more comfortable']+OPTS,
 apps=evac_apps('The 500H is for correctional buildings with stairs, where a heavier person may need to be brought down during a fire, a power failure, or another emergency.',
  ['Jails, prisons, and detention centers with multi-level housing units',
   'Infirmaries, medical units, and long-term care wings above the ground floor',
   'Housing for older inmates or inmates with limited mobility',
   'Courthouses, sheriff’s offices, and administration buildings, for staff and visitors']),
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**Is the 500H a bariatric evacuation chair?**'),
  ('p','Yes. It is rated for passengers up to 500 lbs, 100 lbs more than the 300H.'),
  ('p','**How many officers does the 500H need?**'),
  ('p','One can guide it down the stairs. With a bariatric passenger, Evac+Chair recommends a second officer at the front grip handle.'),
  ('p','**Can the 500H take someone up the stairs?**'),
  ('p','No, it is made for going down. For moving people up the stairs, look at the 750H, which can be carried, or the battery powered Power 800 and Power 900.')],
 series=EVAC_ADS_SERIES_500,
 mt='Evac+Chair 500H Bariatric Stair Chair',
 cur_mt='(new product on ADS)',
 md=f'Evac+Chair 500H is a 500 lb capacity bariatric evacuation chair with a front grip handle for a second officer on the stairs. {SHOP}',
 cur_md='(new product on ADS)',
 notes=['New product on ADS (no page yet). Suggested URL handle, same as ANC: evac-chair-500h-bariatric-evacuation-chair.',
  'SKU: the other ADS Evac+Chair pages use "ADS-" plus the ANC SKU (ADS-E601401 for the 300H, ADS-E601106 for the 750H). Use ADS-E601258 for the 500H?',
  'Price: ANC is $2,021.25 / compare-at $2,695. Use the same on ADS, like the other 4 ADS chairs?',
  'Weight: 29 lbs (same as ANC).',
  'Image: the same 1920×1080 stairwell photo as ANC, no alt text. Vendor Evac+Chair; collection Evacuation Chairs & Stretchers.',
  '"Jails, prisons, and detention centers" is used here (subtitle, intro, Applications), as you asked on the 500H tab ("Let’s use these keywords only on the ADS version").',
  'Meta title: Shopify keeps only 70 characters of the SEO title, so the part before " at American Detention Supplies" is kept short (same on the other 4 ADS chair pages).',
  'Once the 500H is live on ADS, add a "500H" line to the "Evac+Chair models at American Detention Supplies" list on the 300H, 750H, Power 800, and Power 900 ADS pages?'])

# Andrew (doc HL, seen Dec 14): every ADS meta title ends ' at American Detention Supplies'; the theme's duplicate site name is an error his developer will remove.
for _d in P: _d['mt']+=' at American Detention Supplies'
# Shopify keeps 70 chars of the SEO title, so the part before ' at American Detention Supplies' is max 39 (Dec 14).
MT70={'300H':'Evac+Chair 300H Evacuation Stair Chair','750H':'Evac+Chair 750H Emergency Stair Chair','Power 800':'Evac+Chair Power 800 Stair Chair','Power 900':'Evac+Chair Power 900 Stair Climber','REX DCS/CF':'Rapid Extraction REX DCS/CF Stretcher'}
for _d in P:
    if _d['code'] in MT70: _d['mt']=MT70[_d['code']]+' at American Detention Supplies'

def content(d):
    url=DA+d['handle']; anc=AA+d['handle']
    p=[('h1',f"{d['h1']} (American Detention Supplies)"),
       ('p',f"**Product URL{d.get('url_label','')}:** [{url}]({url})"),
       ('p',f"**Same product on ANC:** [{anc}]({anc})"),
       ('p',f"**Facts:** taken from the ANC page as published on {d.get('anc_date','Dec 10')} (your answers applied). The wording is new, written for jails, prisons, and detention centers, so the two sites do not repeat each other."),
       ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {d['h1']}"),('p',f"**Current H1:** {d['cur_h1']}"),
       ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle:** {d['cur_sub']}"),
       ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    p.append(('p','**Available Models and Options**')); p+=[('b1',x) for x in d['models']]
    p+=d['apps']+d['faq']+d['series']
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description ({len(d['cur_md'])} characters):** {d['cur_md']}")]
    notes=([] if d.get('no_mt_note') else ['ADS meta title has no site name, because the ADS theme adds "AmericanDetentionSupplies" to every page title (the current ADS meta titles also type "| American Detention Supplies", so the name shows twice).'])+d['notes']
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in notes]
    return p

def words_anc(code):
    t=open(f'../shopify-html/{code}.html').read(); t=H.unescape(re.sub('<[^>]+>',' ',t)); return t.lower().split()
def words_ads(d):
    return re.sub(r'\*\*|\[|\]\([^)]*\)','',' '.join(d['intro']+d['bullets']+d['models']+[t for k,t in d['apps']+d['faq']+d['series']])).lower().split()

if __name__=='__main__':
    ids=sys.argv[1:]
    for i,d in enumerate(P):
        c=content(d); s=json.dumps(c,ensure_ascii=False); e=[]
        if '—' in s: e.append('EMDASH')
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith(SHOP): e.append('MD end')
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if '–' in t and not (t.startswith(('**H1:**','**Current')) or k=='h1' or re.match(r'\*\*[A-Z0-9][^*]* – [^*]*:\*\*',t)): e.append('ENDASH:'+t[:50])
            if re.search(r'\d"',t) and not t.startswith('**Current') and k!='n1': e.append('STRAIGHTQ:'+t[:50])
        a,b=words_anc(d['anc']),words_ads(d); A={' '.join(a[j:j+8]) for j in range(len(a)-7)}; B={' '.join(b[j:j+8]) for j in range(len(b)-7)}
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),'| shared 8-word runs with ANC:',len(A&B),e or 'ok')
        for x in sorted(A&B): print('    ',x)
        if ids:
            R,txt=build(ids[i],c); json.dump(R,open(f'req_ads{i+1}.json','w'),ensure_ascii=False); print('  req',ids[i],len(R))
