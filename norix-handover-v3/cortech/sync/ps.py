# Cortech Sync 270 / 272 / 274 / 276 on ANC (Dec 10). Doc "4 Sync Cortech Products" 1qzwjPzVeolUSaq2YAXAvsydlDl6_s9KhTo2-L70CRwE.
# Keywords: Worksheet_Norix "KW research" rows 83-86 (Ricky, Dec 6). Andrew: Sync is no longer Endurance (H1/body say "Cortech Sync").
# Sources: live/ (ANC JSON + HTML), site/ (cortechusa.com pages Dec 10), ../sheet_dec7/spec/Sync-*.txt (2026 spec sheets).
# Run from cortech/sync:  python3 -I ps.py            (checks)
#                         python3 -I ps.py build <i> <tabId>   -> req_s<i>.json
import json,re,sys,html
exec(open('../../scripts/doc-builder/build3.py').read())
A='https://www.anchortex.com/products/'
CP='https://cortechusa.com/products/furniture/seating/endurance-in-sync-modular-series/'
CU='https://cortechusa.com/wp-content/uploads/'
BH='https://www.anchortex.com/collections/bh-behavioral-healthcare-furniture'
CDF='https://www.anchortex.com/collections/cd-correctional-furniture'
CTX='https://www.anchortex.com/collections/cortech-usa'
CTF=('Cortech manufactures durable molded furniture for demanding environments, including behavioral healthcare facilities, psychiatric hospitals, '
     'correctional institutions, law enforcement facilities, and homeless and emergency shelters. Explore the full line of '
     '[Cortech Behavioral Health and Prison Furniture]('+CTX+') at Anchortex.')
END_COLL=f"Explore Anchortex's [Behavioral Healthcare Anti-Ligature Furniture]({BH}) and [Prison and Detention Furniture]({CDF}) collections for more institutional furniture."
COL18='**Colors:** Aqua, Black, Blue Gray, Brown, Burgundy, Canvas, Claylight, Gray, Green, Indigo, Midnight Blue, Moss, Overcast, Sand, Seagrass, Slate Blue, Stone Gray, or Tide (custom colors available on request)'
NOSTEEL='**Material:** One-piece rotationally molded high impact “no break” polyethylene; no steel or wood components'
PLINTH='**Base:** Integral plinth base for stability and floor mounting'
OUT='**Outdoor Use:** Rated for outdoor use and UV stabilized'
ISO22='**Antimicrobial Testing:** Tested to ISO 22196, showing a greater than 99% reduction in bacteria'
FLAME='**Flammability Standards:** Flame retardant; passes California Technical Bulletin 133 and UL 94 HB'
GGW='**Environmental Certification:** GREENGUARD Gold'
CLEAN2='**Easy Cleaning:** Sound dampening, and easy to clean, sanitize, and maintain'
LIFE='**Warranty:** Lifetime warranty against manufacturing defects'
ISO='**Country of Manufacture:** USA, made to ISO quality standards'
SEAT_APPS=['Dayrooms, lounges, and waiting areas in behavioral healthcare facilities and psychiatric hospitals',
 'Dayrooms, visitation rooms, and common areas in correctional facilities and jails',
 'Residential treatment centers, shelters, and other group spaces']
SYNC_SERIES=[
('h3','[H2] About the Cortech Sync Series'),
('p','Cortech Sync is an extension of the Endurance line, and Cortech sometimes refers to it as its Endurance ‘In Sync’ Modular Series. The Sync Series is a set of one-piece molded pieces for dayrooms, lounges, and common areas in behavioral health and correctional facilities. Each piece can stand alone or be bolted to the others to build straight, curved, or corner layouts that can be changed over time. Every Sync piece is high impact polyethylene with no steel or wood components, is rated for outdoor use, and comes in 18 colors.'),
('p','The Sync Series includes:'),
('b1','**Sync Chair (270 / 270S):** A 29” wide lounge and group seating chair'),
('b1','**Sync Slim Chair (272 / 272S):** A 25” wide chair for tighter spaces'),
('b1','**Sync Wedge (274 / 274S):** An angled piece for curved and corner layouts'),
('b1','**Sync Cube (276 / 276S):** A 31” square low table, ottoman, or connecting piece'),
]
SER_NEW=('New series section: the four Sync pages share a new "About the Cortech Sync Series" section in place of the old "About Cortech Endurance Furniture" and "About Cortech USA" paragraphs. '
         'It does not call Sync part of the Endurance Series. Please review it here; any changes will be applied to all four Sync tabs.')
SER_REF='Series section: same "About the Cortech Sync Series" section as the 270 Sync Chair tab.'
ENDUR=('Endurance: you said the Sync products are no longer part of the Endurance Series, so the H1, subtitle, and description say "Cortech Sync." '
       'Cortech still lists them in its "Endurance ‘In Sync’ Modular Series" on its spec sheets and website.')
HW='Hardware: I took out "with hardware of your choice" and ended the install bullets with "Hardware not included," as on the other Cortech pages.'
GGN='GREENGUARD Gold: this comes from the Cortech web page. The spec sheet does not mention it.'
WARN='Warranty: your current page says 10-year factory warranty. The Cortech spec sheet and web page say lifetime warranty, so I used that.'
COLN='Colors: your current page lists 12 colors. Cortech now lists 18, adding Canvas, Claylight, Moss, Overcast, Seagrass, and Tide. I used the Cortech list.'
OUTN=('Outdoor: the FAQ on the Cortech product page says it is rated for outdoor use and UV stabilized, so I added it to the description and an FAQ. '
      'Our title does not say Outdoor.')
OLD='Removed: the old "About Cortech Endurance Furniture" and "About Cortech USA" paragraphs; replaced with the Sync Series section and the standard About Cortech paragraph used on all Cortech pages.'
def W(n): return f'Weight: both variants are set to 255 lbs, which looks like a placeholder. The Cortech spec sheet says {n} lbs, the same as the worksheet, so I used {n} lbs.'
def kwnote(prim,where,extra=''): return f'Keywords: the primary keyword "{prim}" is in {where}.'+(' '+extra if extra else '')
def apps(head,first): return [('h3','[H2] Applications'),('p',first),('p','Typical applications include:')]+[('b1',x) for x in SEAT_APPS]+[('p',END_COLL)]
def chair_b(m,dims,load):
    return [NOSTEEL,PLINTH,f'**Dimensions:** {dims}, 19” seat height','**Weight:** 38 lbs',load,
      f'**Weighting:** Factory weighting optional; the {m}S has a ballast door for adding sandbags on site that closes with tamper-resistant screws. Do not use loose sand',
      OUT,ISO22,FLAME,GGW,CLEAN2,COL18,LIFE,ISO]
def chair_models(m,nm): return [f'**{m} – Standard:** {nm} without an access door',f'**{m}S – With Access Door:** Ballast door for adding sandbags on site']
def inst(m,kit=False):
    fl='Bolt to the floor through concealed pilot holes'+(', or with the optional bolt-down kit' if kit else '')+'; see Cortech instructions. Hardware not included'
    return [f'**Floor Mounting:** {fl}',
            '**Ganging:** Bolt Sync pieces together in place; see Cortech instructions. Hardware not included',
            f'**Weighting:** Can be factory weighted, or add sandbags on site through the access door on the {m}S; do not use loose sand. Hardware bit size is T27']
def faq_w(nm,m): return (f'Can the {nm} be weighted or secured?',f'Yes. It can be factory weighted, or the {m}S can be filled with sandbags on site through its access door. Do not use loose sand. Concealed pilot holes let you bolt it to the floor, and Sync pieces can be bolted together.')
def faq_out(nm): return (f'Can the {nm} be used outdoors?','Yes. Cortech rates it for outdoor use, and the polyethylene is UV stabilized.')
def imgs(n,live,cols,file,extra=''):
    return (f'Images: the page has {n} images ({live}) and the older 12-color Cortech chart. Cortech has photos of this piece in all 18 colors (for example {file}). '
            f'Would you like me to add a few ({cols}) and replace the chart with the 18-color chart, as on the other Cortech pages?'+(' '+extra if extra else ''))
RESEARCH=('Research: the search results for behavioral health seating are maker and dealer pages (Spec Furniture, Furniture Concepts, Stance, Krug). '
          'They stress one-piece rotational molding, weight or ballast against lifting and throwing, and no hardware to tamper with, so the copy and FAQs lead with those points.')

def CUR(h):
    j=json.load(open(f'live/{h}.json'))['product']; s=open(f'live/{h}.html',encoding='utf8').read()
    g=lambda pat:html.unescape(re.search(pat,s,re.S).group(1).strip())
    return dict(cur_h1=j['title'],cur_sub=g(r'product-subtitle__new mpn">(.*?)<'),cur_mt=g(r'<title>(.*?)</title>'),cur_md=g(r'name="description" content="(.*?)"'))
P=[]
def add(**k): k.update(CUR(k['handle'])); P.append(k)

# 1. 270 Sync Chair
add(tab='270 - Cortech Sync Heavy Duty Chair',short='270 / 270S: Cortech Sync Chair',handle='cortech-270-endurance-sync-chair',
 src=CP+'sync-chair/',specs=[('270 / 270S',CU+'Sync-Chair-Spec-Sheet.pdf')],
 kw='Primary: heavy duty chair (400/mo, KD1). Secondary: durable chair (60, KD4). Ricky\'s note: parent topic is big and tall office chairs; lead with the product use case in the copy.',
 primary='heavy duty chair',kwlist=['heavy duty chair','durable chair','behavioral health','ballast'],
 h1='Cortech Sync Heavy Duty Chair – 270 / 270S',
 sub='One-Piece Molded Durable Chair for Dayrooms and Lounges, with an Optional Ballast Door',
 intro=['The **Cortech Sync Chair** is a heavy duty chair for lounge and group seating in dayrooms, lounges, and patient areas of behavioral health and correctional facilities. It can stand alone or be bolted to the Sync Slim Chair, Sync Wedge, and Sync Cube to build layouts that can change over time.',
  'The chair is rotationally molded in one piece from high impact “no break” polyethylene, with no steel or wood components and no gaps to tamper with. It can be weighted at the factory, or the 270S can be ballasted with sandbags on site.'],
 bullets=chair_b('270','29”W×32”D×33”H','**Static Load Testing:** 1,500 lbs (ANSI/BIFMA X5.1-2011)'),
 models=chair_models('270','Sync Chair'),install=inst('270'),
 apps=apps('Where to Use This Heavy Duty Chair','The Sync Chair suits rooms where seating is used hard every day and has to be difficult to break, lift, or tamper with.'),
 faq=[('What makes the Sync Chair a heavy duty chair?','It is molded in one piece from high impact “no break” polyethylene, with no steel or wood parts, joints, or fasteners to loosen or tamper with. Cortech tests it to a 1,500 lb static load (ANSI/BIFMA X5.1-2011).'),
  ('Is the Sync Chair an office chair?','No. It is a durable chair for dayrooms, lounges, and patient areas in behavioral health and correctional facilities, where a standard office or big and tall chair could be broken apart or used as a weapon.'),
  faq_w('Sync Chair','270'),faq_out('Sync Chair')],
 series=SYNC_SERIES,
 mt='Cortech Sync Heavy Duty Chair - 270 / 270S at Anchortex',
 md='Cortech Sync Chair is a heavy duty chair molded in one piece for behavioral health and correctional dayrooms, tested to a 1,500 lb static load, with an optional ballast door. Shop Anchortex.',
 notes=[kwnote('heavy duty chair','the H1, the first sentence, the "Where to Use This Heavy Duty Chair" heading, an FAQ, the meta title, and the meta description',
   'The secondary keyword "durable chair" is in the subtitle and an FAQ. As Ricky suggested, the copy leads with the use case, and an FAQ says it is not an office chair.'),
  RESEARCH,ENDUR,SER_NEW,W(38),
  'Static load: the spec sheet features list says 1,500 lbs (ANSI/BIFMA X5.1-2011), and the second page says "+1000 lbs." Your current page says 1,500, so I used 1,500 lbs (ANSI/BIFMA X5.1-2011).',
  WARN,COLN,HW,GGN,OUTN,
  'Removed: "Raised edge for easy clean up." The Cortech chair spec sheet and web page do not list it (only the Sync Cube spec sheet does).',
  imgs(5,'Midnight Blue, Gray, Brown, and Aqua photos','Claylight, Seagrass, and Tide','Cortech_Sync_Chair_270CL-scaled.jpg',
   'Cortech also has a common area photo with Sync chairs (Scene-9-Common-Area_Sync-Series-Steel-Leg-Tables-1-e1772659326219.jpg).'),OLD])

# 2. 272 Sync Slim Chair
add(tab='272 - Cortech Sync Slim Chair',short='272 / 272S: Cortech Sync Slim Chair',handle='cortech-272-endurance-sync-slim-chair',
 src=CP+'sync-slim-chair/',specs=[('272 / 272S',CU+'Sync-Slim-Chair-Spec-Sheet.pdf')],
 kw='Primary: cortech endurance sync 272 (model name, not indexed in Ahrefs). Support: heavy duty chair (400, KD1) as support only. Ricky\'s note: slim version of the 270.',
 primary='cortech endurance sync 272',kwlist=['cortech endurance sync 272','heavy duty chair','slim','behavioral health'],
 h1='Cortech Sync Slim Chair – 272 / 272S',
 sub='Narrow One-Piece Molded Chair That Bolts to Other Sync Pieces, with an Optional Ballast Door',
 intro=['The **Cortech Sync Slim Chair** (Cortech Endurance Sync 272) is the narrow chair in the Sync Series: 25” wide, 4” narrower than the standard Sync Chair, for dayrooms, lounges, and common areas where space is tight. It can stand alone or be bolted to the Sync Chair, Sync Wedge, and Sync Cube.',
  'Like the Sync Chair, it is a heavy duty chair rotationally molded in one piece from high impact “no break” polyethylene, with no steel or wood components and no gaps to tamper with. It can be weighted at the factory, or the 272S can be ballasted with sandbags on site.'],
 bullets=chair_b('272','25”W×32”D×33”H','**Static Load Testing:** 1,500 lbs (ANSI/BIFMA X5.1-2011)'),
 models=chair_models('272','Sync Slim Chair'),install=inst('272'),
 apps=apps('Where to Use the Sync 272 Slim Chair','The Sync Slim Chair suits compact or high-traffic rooms that need durable seating without the width of a full lounge chair.'),
 faq=[('Is this the Cortech Endurance Sync 272?','Yes. Cortech lists the Sync pieces in its Endurance ‘In Sync’ Modular Series, so the Sync Slim Chair is also called the Cortech Endurance Sync 272. It comes as the 272 (standard) or the 272S (with access door).'),
  ('How is the Sync Slim Chair different from the Sync Chair?','It has the same strength, height, depth, and 19” seat height, but it is 25” wide instead of 29”, so more chairs fit along a wall or in a smaller room.'),
  faq_w('Sync Slim Chair','272'),faq_out('Sync Slim Chair')],
 series=SYNC_SERIES,
 mt='Cortech Sync Slim Chair - 272 / 272S at Anchortex',
 md='Cortech Endurance Sync 272 is the Sync Slim Chair, a 25” wide one-piece molded chair for dayrooms and lounges that bolts to other Sync pieces, with an optional ballast door. Shop Anchortex.',
 notes=[kwnote('cortech endurance sync 272','the first sentence, an FAQ, the meta title, and the meta description',
   'It is a model name that people search, so I kept Cortech\'s "Endurance" in those places, but not in the H1 or the heading ("Where to Use the Sync 272 Slim Chair"), because you said Sync is no longer Endurance. Is that okay? As Ricky suggested, "heavy duty chair" is used once in the body as support only; it is the primary keyword of the 270 page.'),
  ENDUR,SER_REF,W(38),
  'Static load: the spec sheet features list says 1,500 lbs (ANSI/BIFMA X5.1-2011), and the second page says "+1000 lbs." Your current page says 1,500, so I used 1,500 lbs (ANSI/BIFMA X5.1-2011).',
  WARN,COLN,HW,GGN,OUTN,
  'Your current page calls it "a versatile, spacious chair," which is the Sync Chair wording. I described the Slim Chair as narrower, as Cortech does.',
  'Removed: "Raised edge for easy clean up." The Cortech chair spec sheet and web page do not list it (only the Sync Cube spec sheet does).',
  imgs(5,'Indigo, Burgundy, Black, and Aqua photos','Claylight, Seagrass, and Tide','Cortech_Sync_Slim_Chair_272CL-scaled.jpg'),OLD])

# 3. 274 Sync Wedge
add(tab='274 - Cortech Sync Wedge Modular Chair',short='274 / 274S: Cortech Sync Wedge',handle='cortech-274-endurance-sync-wedge-chair',
 src=CP+'sync-wedge-chair/',specs=[('274 / 274S',CU+'Sync-Wedge-Chair-Spec-Sheet.pdf')],
 kw='Primary: cortech endurance sync 274 (model name, not indexed in Ahrefs). Support: wedge chair (100, KD0) as support only. Ricky\'s note: "wedge chair" is used on the Pax wedge chair page.',
 primary='cortech endurance sync 274',kwlist=['cortech endurance sync 274','wedge chair','curved','corner'],
 h1='Cortech Sync Wedge Modular Angle Chair – 274 / 274S',
 sub='Angled One-Piece Molded Chair That Joins Sync Pieces into Curved or Corner Layouts, with an Optional Ballast Door',
 intro=['The **Cortech Sync Wedge** (Cortech Endurance Sync 274) is the angled piece in the Sync Series. Bolted between Sync Chairs, Sync Slim Chairs, and Sync Cubes, it turns straight rows into curved or corner layouts for dayrooms, lounges, and common areas, and it can also be used on its own.',
  'The wedge chair is rotationally molded in one piece from high impact “no break” polyethylene, with no steel or wood components and no gaps to tamper with. It can be weighted at the factory, or the 274S can be ballasted with sandbags on site.'],
 bullets=chair_b('274','31”W×32”D×33”H','**Static Load Testing:** More than 1,000 lbs'),
 models=chair_models('274','Sync Wedge'),install=inst('274',kit=True),
 apps=apps('Where to Use the Sync 274 Wedge','The Sync Wedge suits dayrooms and lounges that need seating arranged around a corner, a column, or a curve, without loose chairs that can be moved or thrown.'),
 faq=[('Is this the Cortech Endurance Sync 274?','Yes. Cortech lists the Sync pieces in its Endurance ‘In Sync’ Modular Series, so the Sync Wedge is also called the Cortech Endurance Sync 274. It comes as the 274 (standard) or the 274S (with access door).'),
  ('What is the Sync Wedge used for?','It connects Sync Series pieces, such as the Sync Chair, Sync Slim Chair, and Sync Cube, to form curved or corner layouts.'),
  faq_w('Sync Wedge','274'),faq_out('Sync Wedge')],
 series=SYNC_SERIES,
 mt='Cortech Sync Wedge Modular Angle Chair - 274 / 274S at Anchortex',
 md='Cortech Endurance Sync 274 is the Sync Wedge, an angled one-piece molded chair that joins Sync pieces into curved or corner dayroom layouts, with an optional ballast door. Shop Anchortex.',
 notes=[kwnote('cortech endurance sync 274','the first sentence, an FAQ, the meta title, and the meta description',
   'It is a model name that people search, so I kept Cortech\'s "Endurance" in those places, but not in the H1 or the heading ("Where to Use the Sync 274 Wedge"), because you said Sync is no longer Endurance. Is that okay? As Ricky noted, "wedge chair" is the primary keyword of the Pax wedge chair page, so it is used only once in the body here, and the H1 says "Sync Wedge Modular Angle Chair" (Cortech\'s web page calls it the Sync Wedge).'),
  ENDUR,SER_REF,W(38),
  'Static load: the spec sheet says "+1000 lbs" and does not list the 1,500 lb BIFMA test that the Sync Chair and Slim Chair spec sheets list. Your current page says 1,500, so I used "More than 1,000 lbs."',
  'Bolt-down kit: the spec sheet says both "bolted to the floor via concealed pilot holes" and "Bolt to floor with optional bolt down kit." The kit is not a variant and has no part number or price on our page. Is it something we sell?',
  WARN,COLN,HW,GGN,OUTN,
  'Removed: "Raised edge for easy clean up." The Cortech chair spec sheet and web page do not list it (only the Sync Cube spec sheet does).',
  imgs(6,'Aqua, Stone Gray, Green, and Sand photos and a sample configuration','Claylight, Seagrass, and Tide','Cortech_Sync_Wedge_274CL-scaled.jpg',
   'The sample configuration photo includes the text "10 Year Factory Warranty," which no longer matches. Would you like it removed?'),OLD])

# 4. 276 Sync Cube
add(tab='276 - Cortech Sync Cube Table and Ottoman',short='276 / 276S: Cortech Sync Cube',handle='cortech-276-endurance-sync-cube-table',
 src=CP+'sync-cube/',specs=[('276 / 276S',CU+'Sync-Cube-Spec-Sheet.pdf')],
 kw='Primary: cube table (250/mo, KD0). Secondary: behavioral health table (0-10). Ricky\'s note: parent topic is small cube table (home intent).',
 primary='cube table',kwlist=['cube table','behavioral health table','ottoman','sync'],
 h1='Cortech Sync Cube Table and Ottoman – 276 / 276S',
 sub='Low One-Piece Molded Behavioral Health Table, Ottoman, or Connecting Piece for the Sync Series',
 intro=['The **Cortech Sync Cube** is a one-piece molded cube table that also works as an ottoman or as a connecting piece between Sync chairs, for dayrooms, lounges, and group areas in behavioral health and correctional facilities. At 31” square and 15” high, it sits low and wide next to Sync seating.',
  'The cube is rotationally molded in one piece from high impact “no break” polyethylene, with no steel or wood components and no seams to tamper with. It can be weighted at the factory, or the 276S can be ballasted with sandbags on site.'],
 bullets=[NOSTEEL,'**Dimensions:** 31”W×31”D×15”H','**Weight:** 26 lbs','**Top:** Raised edge for easy clean up',
   '**Weighting:** Factory weighting optional; the 276S has underside ballast doors for adding sandbags on site that close with tamper-resistant screws. Do not use loose sand',
   OUT,ISO22,FLAME,GGW,CLEAN2,COL18,LIFE,ISO],
 models=['**276 – Standard:** Sync Cube without an access door','**276S – With Access Door:** Underside ballast doors for adding sandbags on site'],
 install=inst('276'),
 apps=apps('Where to Use This Cube Table','The Sync Cube suits dayrooms and lounges that need a low table or footrest that is hard to break, lift, or tamper with.'),
 faq=[('Can the Sync Cube be used as a cube table and an ottoman?','Yes. Cortech designed it as a low table, an ottoman, or a connecting piece that links Sync chairs into one layout.'),
  ('Is the Sync Cube a behavioral health table?','Yes. It is one piece of molded polyethylene with no exposed hardware, seams, or loose parts, it can be weighted or bolted down, and the surface is easy to clean and disinfect, which is what behavioral health dayrooms need.'),
  ('How does the Sync Cube compare to the Endurance Cube?','Both serve as low tables or connecting pieces. The Sync Cube is 31” square to match Sync seating; the Endurance Cube is 24” square to match Endurance seating.'),
  faq_w('Sync Cube','276'),faq_out('Sync Cube')],
 series=SYNC_SERIES,
 mt='Cortech Sync Cube Table and Ottoman - 276 / 276S at Anchortex',
 md='Cortech Sync Cube is a one-piece molded cube table and ottoman, 31” square and 15” high, that links Sync chairs in behavioral health and correctional dayrooms. Shop Anchortex.',
 notes=[kwnote('cube table','the H1, the first sentence, the "Where to Use This Cube Table" heading, an FAQ, the meta title, and the meta description',
   'The secondary keyword "behavioral health table" is in the subtitle and an FAQ. As Ricky noted, "cube table" is mostly home furniture, so the copy leads with behavioral health use.'),
  'Research: the search results for "cube table" are mostly home furniture. Behavioral health results (OFS, Kimball, Moduform) show weighted ottomans and tables, so the copy stresses one-piece molding, weighting, and easy cleaning.',
  ENDUR,SER_REF,W(26),
  'Static load: your current page says 1,500 lb static load (ANSI/BIFMA X5.1-2011). The Sync Cube spec sheet does not give a static load, so I left it out.',
  'Endurance Cube FAQ: the Cortech FAQ says the Sync Cube is "lower to the floor and wider" than the Endurance Cube. Our worksheet gives both cubes a 15” height, so the FAQ compares width only (31” vs 24”).',
  'Ballast: the spec sheet says "underside ballast doors" (plural) on the 276S, so I wrote doors.',
  WARN,COLN,HW,GGN,OUTN,
  imgs(5,'Midnight Blue, Gray, Brown, and Black photos','Claylight, Seagrass, and Tide','Cortech_Sync_Cube_276CL-scaled.jpg'),OLD])

def content(d):
    URL=A+d['handle']; sp=', '.join(f'[{n}]({u})' for n,u in d['specs'])
    p=[('h1',d['short']),('p',f"**Product URL:** [{URL}]({URL})"),('p',f"**Manufacturer page:** [{d['src']}]({d['src']})"),
       ('p',f"**Spec sheet:** {sp}"),('p','**Keywords (Ricky\'s sheet):** '+d['kw']),
       ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {d['h1']}"),('p',f"**Current H1:** {d['cur_h1']}"),
       ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle:** {d['cur_sub']}"),
       ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    p.append(('p','**Available Models and Options**')); p+=[('b1',x) for x in d['models']]
    p.append(('p','**Installation and Options**')); p+=[('b1',x) for x in d['install']]
    p+=d['apps']+d['series']+[('h3','[H2] Frequently Asked Questions')]
    for q,a in d['faq']: p+=[('p',f'**{q}**'),('p',a)]
    p+=[('h3','[H2] About Cortech'),('p',CTF)]
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}")]
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in d['notes']]
    return p

ALLPRIM=['stacking chair','steel dorm bed','ligature resistant grab bar','anti ligature grab bar','anti ligature towel hook','recessed toilet paper holder','detention bench','ada shower seat','floor mounted stool','anti ligature hook','package pass through','pass through drawer','security speaker port','pistol locker','prison bed','jail bed','recessed shelf','behavioral health bed','behavioral health mattress','healthcare mattress','sealed seam mattress','mattress with built in pillow','jail mattress','prison mattress','institutional mattress','dorm mattress','seamless mattress','detention mattress','college dorm mattress','behavioral health outdoor furniture','soft trash can','anti ligature door','guest chair','behavioral health chair','behavioral health lounge chair','behavioral health seating','heavy duty rocking chair','outdoor corner chair','outdoor bench','behavioral health loveseat','commercial outdoor furniture','behavioral health side table','behavioral health bench','indoor outdoor furniture','outdoor lounge chair','outdoor loveseat','outdoor coffee table','wedge chair','outdoor ottoman','sealed seam pillow','steel bunk bed','steel locker','dorm nightstand','under bed storage','dorm bed','bunkable bed','dorm bunk bed','dorm room bed','metal bunk bed','lift deck bed','dorm desk','steel desk','study carrel','dorm locker','steel nightstand','dorm room dresser','steel dresser','metal dresser','wardrobe locker','metal wardrobe','heavy duty chair','cube table','cortech endurance sync 272','cortech endurance sync 274']
SUPPORT={'272':['heavy duty chair'],'274':['wedge chair']}   # Ricky: "as support only" on these pages
def checks():
    for d in P:
        c=content(d); s=json.dumps(c,ensure_ascii=False); e=[]
        if '—' in s: e.append('EMDASH')
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith('Shop Anchortex.') or not d['mt'].endswith(' at Anchortex') or not d['md'].startswith('Cortech '): e.append('ANCHORTEX/MD')
        if re.search(r'\binch',d['md']+d['mt']): e.append('INCH')
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        if d['h1'].count('–')!=1 or not d['h1'].startswith('Cortech '): e.append('H1')
        if 'endurance' in (d['h1']+d['sub']).lower(): e.append('ENDURANCE in H1/sub')
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if '–' in t and not (t.startswith(('**H1:**','**Current')) or re.match(r'\*\*[A-Z0-9][^*]* – [^*]*:\*\*',t)): e.append('ENDASH:'+t[:50])
            if re.search(r'\d"',t) and not t.startswith('**Current') and k!='n1': e.append('STRAIGHTQ:'+t[:50])
            if t.rstrip().endswith('.') and k=='b1': e.append('BULLETDOT:'+t[:40])
            if 'hardware of your choice' in t and k!='n1': e.append('HWCHOICE')
        links=re.findall(r'\]\(([^)]+)\)',s)
        if any('anchortex.com/products/' in l and not l.endswith(d['handle']) for l in links): e.append('PRODUCTLINK')
        k=d['primary']; first=re.sub(r'\*','',d['intro'][0]).split('. ')[0].lower()
        heads=' '.join(t for kk,t in c if kk=='h3').lower(); faq=' '.join(q+' '+a for q,a in d['faq']).lower()
        pl={'H1':k in d['h1'].lower(),'first':k in first,'heading':k in heads,'FAQ':k in faq,'MT':k in d['mt'].lower(),'MD':k in d['md'].lower()}
        model=k.startswith('cortech endurance sync')
        if not((pl['H1'] or pl['first']) and (pl['heading'] or model) and pl['FAQ'] and pl['MT'] and pl['MD']): e.append('KW-PLACEMENT')
        body=' '.join(t for kk,t in c if kk!='n1' and not t.startswith(('**Keywords','**Current','**Meta'))).lower()+' '+d['mt'].lower()+' '+d['md'].lower()
        for x in ALLPRIM:
            if x!=k and x in body:
                n=body.count(x); sup=x in SUPPORT.get(d['tab'][:3],[])
                head=x in (d['h1']+' '+d['mt']+' '+d['md']+' '+heads).lower()
                if not sup or n>1 or head: e.append(f'CANNIBAL {x!r} x{n}')
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok')
        print('   ',pl,{x:body.count(x.lower()) for x in d['kwlist']})
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        i=int(sys.argv[2]); tid=sys.argv[3]
        r,txt=build(tid,content(P[i])); json.dump(r,open(f'req_s{i}.json','w'),ensure_ascii=False); print(len(r),'requests')
    else: checks()
