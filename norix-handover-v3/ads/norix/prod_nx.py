# ADS Norix product tabs (copy doc). Batch 1 = 16 tables (Dec 8). Needs shared_nx.py exec'd first.
# Each tab: H1 "<models>: <ADS title>", ADS page link, Factual Corrections (old -> new, with source), New Bottom Sections, optional Also Note.
import json as _json
ADSP='https://www.americandetentionsupplies.com/products/'
PAIRS=_json.load(open('ads/norix/pairs59.json'))
NOFIX='No factual errors found. Everything on this page matches the Norix spec sheet, the Norix price list, and the updated Anchortex page.'
SOLID='Intro: "{q}" → "{r}". Norix calls the standard top a plain top; the game top is the other option (Norix price list; same as the Anchortex page)'
MMCHART=('Image: the base finish chart (Norix_Max-Master_Base_Palette) labels the second leg color "Stainless Steel". Max-Master legs come in '
 'Black or Metallic Silver (Norix design guide and price list; the page text already says this). Replace it with the corrected chart used on Anchortex')
SSRECT=('Stainless steel top: "Stainless Steel edge + Stainless Steel top wrapped around Quietcore (S05)" → "Stainless Steel top: 10-gauge 304 stainless steel '
 'with a 1½” drop edge (table height 30.5”)". The Quietcore top is only made for the 42” and 54” round tables (Norix spec sheet and price list)')
P=[]
def add(sku,models,short,see=None,fix=None):
    h=PAIRS[sku][1]; d=_json.load(open(f'ads/norix/live_dec8/ads/{sku}.json'))
    P.append(dict(sku=sku,tab=f'{models} - {short}',h1=f'{models}: {d["title"]}',name=d['title'],handle=h,cat=CAT[sku],
                  bh=sku not in NO_BH,fix=fix or [],see=see or []))

add('N700234','CY3600 / CY4200 / CY4800','Jupiter Round Table',
 fix=[SOLID.format(q='Available with solid top or game top',r='Available with plain top or game top')])
add('N700235','CY3636 / CY4242 / CY4242-DF','Jupiter Square Table',
 fix=[SOLID.format(q='Available with solid top or game top',r='Available with plain top or game top')])
add('N700153','LS3072 / LS3096','Leg Style Rectangle Table',
 fix=['Typo: "Includes standard hardware: TorxTamper-resistant screws" → "Includes standard hardware: Torx Tamper-resistant screws" (missing space). The facts on this page match the Norix spec sheet and price list'])
add('N700151','LS4800','Leg Style Round Table')
add('N700149','LS3636 / LS4242','Leg Style Square Table')
add('N700157','MP1860 / MP2460 / MP3060','Multi-Purpose Rectangle',
 fix=['Remove the line "Black edge + Titanium Evolve Game Top". Norix does not offer a game top on the 18”×60”, 24”×60”, or 30”×60” Multi-Purpose tables '
      '(Norix price list), and this page only sells plain top variants'])
add('N700155','MP3600 / MP4200','Multi-Purpose Round Table')
add('N700156','MP3636 / MP4242','Multi-Purpose Square Table')
XBFIX=['Base: "Base type and color: Molded, Black" → "Base type and color: Laminate, Black". This is the Laminate X-Base table: the base is two interlocking '
       'panels of black laminate over particle board, not a molded base (Norix spec sheet and price list; the page\'s own Fabrication text says the same)']
add('N700147','XB3600 / XB4200 / XB4800','X-Base Round Table',
 fix=[SOLID.format(q='with solid top or game top',r='with plain top or game top')]+XBFIX+['Typo: "29.3"H,142 lbs" → "29.3"H, 142 lbs" (XB4200 line, missing space)'])
add('N700145','XB3636 / XB4242','X-Base Square Table',
 fix=[SOLID.format(q='with solid top or game top',r='with plain top or game top')]+XBFIX)
add('N700126','M44200','Max-Master 4 Seat Round Table',
 fix=[MMCHART,'Image: remove the Oasis top finish chart (Norix_Oasis_Top_Palette). It is the Oasis chart and shows a Stainless Steel Inlay top, which is not a '
      'Max-Master option (the 42” round Max-Master has a Stainless Steel Quietcore top instead; Norix price list). Anchortex does not show this chart on its Max-Master pages'])
add('N700129','M63072','Max-Master 6 Seat Rectangle Table',
 fix=['Remove the line "Black edge + Titanium Evolve Game Top". Norix: "Game Top not available on laminate for 30” x 72”" (Norix price list). '
      'This page only sells plain top variants',
      SSRECT,
      'Weight: "Weight 280 lbs laminate top, approximately 235 lbs Stainless Steel Top" → "Weight 280 lbs laminate top". Norix publishes no weight for the '
      'stainless steel top on this table (Norix spec sheet and price list)',
      MMCHART])
add('N700128','M65400','Max-Master 6 Seat Round Table',fix=[MMCHART])
add('N700131','M83096','Max-Master 8 Seat Rectangle Table',
 fix=[SSRECT,
      'Weight: "Weight 375 lbs laminate top, approximately 340 lbs Stainless Steel Top" → "Weight 375 lbs laminate top". Norix publishes no weight for the '
      'stainless steel top on this table (Norix spec sheet and price list)',
      MMCHART])
add('N700130','M86000','Max-Master 8 Seat Round Table',
 fix=['Edge style: "Laminated tops have Molded Edge, Stainless Steel top has Self Edge" → "Molded Edge". The 60” round has no stainless steel top '
      '(Norix price list: stainless steel tops are only made for the 30”×72”, 30”×96”, 42” round, and 54” round tables)',
      '"Additional charge applies for Stainless Steel top, Stainless Steel seats, or Game Top" → "Additional charge applies for Stainless Steel seats or Game Top" (same reason)',
      MMCHART])
add('N700233','O43048 / O43072','Oasis Cafeteria Table',
 fix=['"Ergonomic seats provide back support and swivel for easy access" → "Ergonomic seats provide back support, and swivel seats are available for easy access". '
      'Fixed seats are standard and swivel seats are an option (Norix spec sheet and price list)',
      'Last paragraph: "Oasis innovative swivel seats allow easy access" → "Optional swivel seats allow easy access" (same reason)',
      '"Black edge + Titanium Evolve Game Top (additional charge applies)" → "Black edge + Titanium Evolve Game Top (30”×48” only, additional charge applies)". '
      'Norix offers the game top only on the 30”×48” size (Norix price list), and only the 30”×48” has a game top variant on this page',
      'Typo: "220 lbs || 30"x72", 280 lbs" → "220 lbs, or 30"x72", 280 lbs"'],
 see=['Anchortex also shows 3 Norix photos of the table in current seat colors (Twilight, Cove, Clay). We can add the same 3 photos here (no alt text) if you want them.'])
assert len(P)==16 and all(len(p['tab'])<=50 for p in P), [p['tab'] for p in P if len(p['tab'])>50]

def prod_items(p):
    it=[('h1',p['h1']),('p',f'ADS page: [{ADSP}{p["handle"]}]({ADSP}{p["handle"]})'),('h2','Factual Corrections')]
    if p['fix']:
        it.append(('p','These are the factual errors on the current ADS page. Each one will be corrected in Shopify:'))
        it+=[('b1',f) for f in p['fix']]
    else: it.append(('p',NOFIX))
    it+=[('h2','New Bottom Sections'),('p','These replace the "About Norix Furniture" paragraph at the end of the description:')]
    it+=apps_items(p['cat'],p['name'],p['bh'])+about_items()
    if p['see']: it+=[('h2','Also Note')]+[('b1',n) for n in p['see']]
    return it
def prod(sku): return next(p for p in P if p['sku']==sku)
