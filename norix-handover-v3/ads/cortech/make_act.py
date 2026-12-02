# ADS Cortech product tab v2 (Dec 2, Andrew: only the new bottom sections + anything he should see)
exec(open('ads/cortech/shared.py').read())
def items(p):
    it=[('h1',p['h1']),('h2','New Bottom Sections'),
        ('p','These replace the "About Cortech USA by Correctional Technologies" paragraph at the end of the description:')]
    it+=apps_items(p['cat'],p['name'])+about_items()
    if p.get('see'): it+=[('h2','Also Note')]+[('b1',n) for n in p['see']]
    return it
