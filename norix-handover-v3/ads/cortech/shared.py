# ADS Cortech shared sections v4 (Dec 4: Andrew feedback: all templates in his 86484 style 'is designed for ... where ... must ...' (strategy doc R1); dayroom 'Intake, booking, and holding areas' out (R2/D5); cell contraband sentence rewritten)
# v3 (Dec 3: Andrew's About Cortech + Seating Applications from his 86484 marks)
# v2 (Dec 2, Andrew: add "correctional facilities", "detention centers", "institutional furniture used in correctional and detention environments")
ADS='https://www.americandetentionsupplies.com/collections/'
ABOUT_CT=('Cortech USA (Correctional Technologies) manufactures durable molded furniture, correctional food service equipment, and facility products '
 'for prisons, jails, detention centers, behavioral healthcare facilities, and other institutional environments. Its products are designed to withstand '
 'heavy daily use while addressing the durability, security, and maintenance needs of correctional and detention facilities.')
APPS={
 'seating':('Seating',
   'is designed for correctional facility dayrooms and common areas where seating must withstand frequent use and demanding conditions.',
   ['Dayrooms and common areas in jail and prison housing units','Inmate visitation rooms','Dining and multipurpose rooms','Other supervised areas where freestanding seating is appropriate'],
   'detention-furniture','Detention Furniture'),
 'dayroom':('Dayroom Tables',
   'is designed for correctional facility dayrooms and common areas where furniture must withstand frequent use and demanding conditions.',
   ['Dayrooms and common areas in jails, prisons, and detention centers','Visitation rooms in correctional facilities','Dining and multipurpose rooms'],
   'detention-furniture','Detention Furniture'),
 'cell':('Cell and Dormitory Furniture',
   'is designed for inmate housing in correctional facilities, where furniture must be durable, tamper resistant, and free of places to hide contraband.',
   ['Single and double cells in jails, prisons, and detention centers','Dormitory and open-bay housing units in correctional facilities','Mental health and special management units','Juvenile detention centers'],
   'detention-furniture','Detention Furniture'),
 'storage':('Inmate Property Storage',
   'is designed to keep inmate property organized and secure from intake to release in correctional facilities and detention centers.',
   ['Intake, booking, and property rooms','Cells and dormitory housing units','Inmate transfers between facilities'],
   'property-storage','Inmate Property Storage'),
 'food':('Food Service',
   'is designed for correctional food service, where meals are prepared in a central kitchen and delivered to housing units.',
   ['Kitchens in jails, prisons, and detention centers','Meal delivery to housing units and cellblocks','Dining halls and dayrooms'],
   'kitchen-supplies','Food Service & Kitchen Supplies'),
 'janitorial':('Facility Maintenance',
   'is designed for cleaning and waste handling in correctional facilities and detention centers, where equipment must withstand heavy daily use.',
   ['Kitchens and dining halls','Housing units and common areas','Laundry and maintenance areas'],
   'janitorial','Janitorial and Sanitation Supplies'),
 'hardware':('Detention Hardware',
   'is designed for cells and other areas of correctional facilities and detention centers, where fixtures must be tamper resistant and reduce ligature and weapon risks.',
   ['Cells and holding cells','Dayrooms, corridors, and common areas','Mental health and suicide watch areas'],
   'corrections-and-detention-hardware-and-equipment','Detention Facility Hardware and Equipment'),
}
def apps_items(cat,name):
    t,intro,bul,h,cn=APPS[cat]
    it=[('h3','[H2] Applications'),('p',f'The {name} {intro}'),('p','Typical applications include:')]
    it+=[('b1',b) for b in bul]
    it.append(('p',f'Explore our [{cn}]({ADS}{h}) collection at American Detention Supplies.'))
    return it
def about_items():
    return [('h3','[H2] About Cortech'),('p',ABOUT_CT)]
def shared_items():
    it=[('h1','Shared Sections: About Cortech and Applications (ADS)'),
     ('p','These sections replace the current "About Cortech USA by Correctional Technologies" paragraph at the end of every Cortech product page on ADS. They are written for corrections buyers and do not repeat the ANC wording. Each product tab shows the exact sections it will get.'),
     ('h2','About Cortech (same on every ADS Cortech page)'),
     ('h3','[H2] About Cortech'),('p',ABOUT_CT),
     ('h2','Applications (one template per product category)'),
     ('p','Each product gets the template for its category, with the product name in the first sentence. The link goes to the ADS collection the product is already in. Keywords used: jails, prisons, detention centers, correctional facilities, and institutional furniture used in correctional and detention environments.')]
    for k,(t,intro,bul,h,cn) in APPS.items():
        it.append(('p',f'**Template: {t}**')); it+=apps_items(k,'[Product name]')
    it+=[('h2','Other changes on each page'),
     ('p','Factual corrections we already made on ANC (weights, variant names, colors, specs that disagree with the Cortech spec sheet, images, merged products) will also be applied on ADS. Titles and the main description are not rewritten in this phase. Each product tab mentions only what you may want to see.')]
    return it
