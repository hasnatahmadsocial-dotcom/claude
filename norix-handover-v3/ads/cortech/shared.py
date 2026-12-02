# ADS Cortech shared sections (Dec 2). Used by every ADS Cortech product tab.
ADS='https://www.americandetentionsupplies.com/collections/'
ABOUT_CT=('Cortech USA (Correctional Technologies) makes durable molded furniture, food service equipment, and facility products '
 'for jails, prisons, detention centers, and other secure facilities. Its products are built to stand up to constant use and abuse '
 'in housing units, dayrooms, kitchens, and common areas, and to be easy to clean and maintain.')
# Applications templates by category: (key, title, intro, bullets, collection handle, collection name)
APPS={
 'dayroom':('Dayroom Seating and Tables',
   'is made for housing unit dayrooms and common areas, where furniture is used all day and has to hold up to rough treatment.',
   ['Dayrooms and common areas in jail and prison housing units','Visitation rooms','Dining and multipurpose rooms','Intake, booking, and holding areas'],
   'detention-furniture','Detention Furniture'),
 'cell':('Cell and Dormitory Furniture',
   'is made for inmate housing, where furniture has to be safe, secure, and hard to damage or hide contraband in.',
   ['Single and double cells in jails and prisons','Dormitory and open-bay housing units','Mental health and special management units','Juvenile detention centers'],
   'detention-furniture','Detention Furniture'),
 'storage':('Inmate Property Storage',
   'keeps inmate property organized and secure from intake to release.',
   ['Intake, booking, and property rooms','Cells and dormitory housing units','Inmate transfers between facilities'],
   'property-storage','Inmate Property Storage'),
 'food':('Food Service',
   'is made for correctional food service, where meals are prepared in a central kitchen and delivered to housing units.',
   ['Jail and prison kitchens','Meal delivery to housing units and cellblocks','Dining halls and dayrooms'],
   'kitchen-supplies','Food Service & Kitchen Supplies'),
 'janitorial':('Facility Maintenance',
   'is made for the heavy daily cleaning and waste handling in jails and prisons.',
   ['Kitchens and dining halls','Housing units and common areas','Laundry and maintenance areas'],
   'janitorial','Janitorial and Sanitation Supplies'),
 'hardware':('Detention Hardware',
   'is made for cells and other areas where fixtures must be tamper resistant and hard to use as a weapon or ligature point.',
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
