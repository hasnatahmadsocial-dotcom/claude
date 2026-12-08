# ADS Norix shared sections v1 (Dec 8). Mirrors the Andrew-approved ADS Cortech style (ads/cortech/shared.py v4):
# "The <name> is designed for ... where ... must ..." + "Typical applications include:" + bullets (BH bullet LAST where sheet ADS col J = Yes)
# + one ADS collection link. About Norix = strategy doc Tab 1 "Copy B" (identical on every ADS Norix page).
ADS='https://www.americandetentionsupplies.com/collections/'
ABOUT_NX=('Norix manufactures durable, institutional-grade furniture designed for correctional facilities, detention centers, behavioral healthcare '
 'facilities, and other demanding environments. Its product lines include detention beds, seating, tables, storage furniture, and specialized '
 'furnishings designed to address the needs of high-use institutional settings.')
BH='Behavioral healthcare facilities, including psychiatric hospitals and residential treatment centers'
FURN=('detention-furniture','Detention Furniture')
STOR=('property-storage','Inmate Property Storage')
HARD=('corrections-and-detention-hardware-and-equipment','Detention Facility Hardware and Equipment')
# key: (template title, intro after "The <name> ", bullets without BH, collection, BH tail or None)
APPS={
 'tables':('Dayroom and Dining Tables',
   'is designed for correctional facility dayrooms and dining areas, where tables must withstand frequent use and demanding conditions.',
   ['Dayrooms and common areas in jails, prisons, and detention centers','Dining halls, classrooms, and multipurpose rooms','Visitation rooms in correctional facilities'],
   FURN,None),
 'cafeteria':('Tables with Attached Seating',
   'is designed for correctional facility dining halls and dayrooms, where tables with attached seating must withstand frequent use and demanding conditions.',
   ['Dining halls in jails, prisons, and detention centers','Dayrooms and common areas in housing units'],
   FURN,None),
 'beam':('Beam Seating',
   'is designed for lobbies and waiting areas in correctional facilities, where seating must withstand heavy public use and demanding conditions.',
   ['Public lobbies and waiting rooms in jails, prisons, and detention centers','Visitation waiting areas in correctional facilities'],
   FURN,None),
 'stack':('Stackable Chairs',
   'is designed for staff areas and supervised programming rooms in correctional facilities, where stackable seating must withstand frequent use. It is not suitable for confined areas.',
   ['Staff offices, break rooms, and training rooms in jails, prisons, and detention centers','Classrooms and supervised programming rooms'],
   FURN,', where stackable seating is appropriate'),
 'lounge':('Dayroom and Lounge Seating',
   'is designed for correctional facility dayrooms and lounges, where seating must withstand frequent use and demanding conditions.',
   ['Dayrooms and common areas in jail and prison housing units','Lobbies, waiting rooms, and visitation areas','Other supervised areas where freestanding seating is appropriate'],
   FURN,None),
 'side':('Side Tables and Stools',
   'is designed for correctional facility dayrooms and lounges, where furniture must withstand frequent use and demanding conditions.',
   ['Dayrooms and common areas in jail and prison housing units','Lobbies, waiting rooms, and visitation areas'],
   FURN,None),
 'rocker':('Rocking Chairs',
   'is designed for mental health units and dayrooms in correctional facilities, where a rocking chair must be safe, stable, and able to withstand frequent use.',
   ['Mental health and special management units in jails and prisons','Dayrooms and group rooms in correctional facilities'],
   FURN,None),
 'attenda':('Attenda Room Furniture',
   'is designed for inmate housing in correctional facilities, where furniture must be durable, ligature resistant, and free of places to hide contraband.',
   ['Cells and housing units in jails, prisons, and detention centers','Mental health and special management units'],
   FURN,None),
 'bunk':('Temporary Bunks',
   'is designed for temporary bunking in correctional facilities, where extra sleeping space must be set up quickly when the population rises.',
   ['Overcrowded housing units in jails, prisons, and detention centers','Intake, holding, and other short-term housing areas','Emergency, disaster relief, and mass care shelters'],
   FURN,None),
 'storage':('Inmate Property Storage',
   'is designed to keep inmate property organized and secure from intake to release in correctional facilities and detention centers.',
   ['Intake, booking, and property rooms','Cells and dormitory housing units','Inmate transfers between facilities'],
   STOR,None),
 'dome_full':('Convex Security Mirrors: Full Dome',
   'is designed to help staff see into open areas and around hallway intersections in correctional facilities and detention centers, where clear sight lines support safety and security.',
   ['Dayrooms and other open areas in jails, prisons, and detention centers','Four-way hallway intersections and corridors'],
   HARD,None),
 'dome_half':('Convex Security Mirrors: Half Dome',
   'is designed to help staff see the blind corners of cells and rooms in correctional facilities and detention centers before they enter.',
   ['Cells and isolation rooms in jails, prisons, and detention centers','Holding cells and other rooms with blind corners beside the door'],
   HARD,None),
 'dome_quarter':('Convex Security Mirrors: Quarter Dome',
   'is designed to help staff see around blind corners in correctional facilities and detention centers.',
   ['Hallway corners and L intersections in jails, prisons, and detention centers','Cells and rooms with a blind corner'],
   HARD,None),
 'wallmirror':('Stainless Steel Wall Mirrors',
   'is designed for cells, restrooms, and other areas of correctional facilities and detention centers, where wall mirrors must be durable and tamper resistant.',
   ['Cells and holding cells','Restrooms and shower areas'],
   HARD,None),
}
def bullets(cat,bh):
    t,intro,bul,(h,cn),tail=APPS[cat]
    return bul+([BH+(tail or '')] if bh else [])
def apps_items(cat,name,bh=True):
    t,intro,bul,(h,cn),tail=APPS[cat]
    it=[('h3','[H2] Applications'),('p',f'The {name} {intro}'),('p','Typical applications include:')]
    it+=[('b1',b) for b in bullets(cat,bh)]
    it.append(('p',f'Explore our [{cn}]({ADS}{h}) collection at American Detention Supplies.'))
    return it
def about_items():
    return [('h3','[H2] About Norix'),('p',ABOUT_NX)]
# which template each of the 59 products uses (base SKU -> category); BH = sheet ADS col J (only Stack-A-Bunk = No)
CAT={}
for s in 'N700234 N700235 N700153 N700151 N700149 N700157 N700155 N700156 N700147 N700145'.split(): CAT[s]='tables'
for s in 'N700126 N700129 N700128 N700131 N700130 N700233'.split(): CAT[s]='cafeteria'
for s in 'N700139 N700140'.split(): CAT[s]='beam'
CAT['N700115']='stack'
for s in ['N7003%d'%i for i in (83,84,85,86)]+['N7004%02d'%i for i in range(0,13)]: CAT[s]='lounge'
CAT['N700387']='side'; CAT['N700216']='rocker'
for s in 'N700186 N700193 N700215 N700192 N700187 N700189 N700188 N700190 N700191 N700212 N700194'.split(): CAT[s]='attenda'
CAT['N700173']='bunk'
for s in 'N700177 N700178 N700214 N700213'.split(): CAT[s]='storage'
CAT['N700169']='dome_full'; CAT['N700170']='dome_half'; CAT['N700171']='dome_quarter'
CAT['N700391']='wallmirror'; CAT['N700392']='wallmirror'
NO_BH={'N700173'}
def shared_items():
    it=[('h1','Shared Sections: About Norix and Applications (ADS)'),
     ('p','These sections replace the current "About Norix Furniture" paragraph at the end of every Norix product page on ADS. They are written for corrections buyers and do not repeat the ANC wording. Each product tab shows the exact sections it will get.'),
     ('h2','About Norix (same on every ADS Norix page)'),
     ('h3','[H2] About Norix'),('p',ABOUT_NX),
     ('h2','Applications (one template per product type)'),
     ('p','Each product gets the template for its type, with the product name in the first sentence, in the same style as the approved ADS Cortech pages. The behavioral healthcare bullet comes last and is used where the worksheet ADS tab says "Yes" (every product in this group except Stack-A-Bunk). The link goes to the ADS collection the product is already in.')]
    for k,(t,intro,bul,col,tail) in APPS.items():
        it.append(('p',f'**Template: {t}**')); it+=apps_items(k,'[Product name]',k!='bunk')
    it+=[('h2','Other changes on each page'),
     ('p','Series sections already on the page (Attenda, Hondo Nuevo, Vesta) stay, with factual errors corrected. Factual corrections already made on ANC (weights, variant names, prices, specs that disagree with the Norix spec sheet, images) will also be applied on ADS. Titles and the main description are not rewritten in this phase.')]
    return it
