# Build doc tab items for ADS Cortech product tabs. usage in python: items(p)
exec(open('ads/cortech/shared.py').read())
def items(p):
    it=[('h1',p['h1']),
        ('p',f"ADS page: [{ADSU}{p['ads']}]({ADSU}{p['ads']})"),
        ('p',f"ANC page (already corrected): [{ANCU}{p['anc']}]({ANCU}{p['anc']})"),
        ('h2','Factual Corrections'),
        ('p','For your information, these are the corrections we already made on ANC. We will apply them on ADS:')]
    it+=[('n1',f) for f in p['facts']]
    it+=[('h2','Variants')]+[('b1',v) for v in p['variants']]
    it+=[('h2','Images')]+[('b1',v) for v in p['images']]
    it+=[('h2','New Ending Sections'),('p','The "About Cortech USA by Correctional Technologies" paragraph at the end of the description is replaced with these two sections (see the Shared Sections tab):')]
    it+=apps_items(p['cat'],p['name'])+about_items()
    if p.get('notes'): it+=[('h2','Notes and Questions')]+[('n1',n) for n in p['notes']]
    return it
