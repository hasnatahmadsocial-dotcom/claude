# ADS body lines (up to About Norix Furniture) + images + variants. usage: python3 -I ads/norix/adstext.py SKU...
import json,sys,re,html
def lines(b):
    b=re.sub(r'<li[^>]*>','\n- ',b); b=re.sub(r'<(p|h\d|br|div)[^>]*>','\n',b); b=re.sub(r'<[^>]+>','',b)
    return [html.unescape(x).strip() for x in b.split('\n') if x.strip() and x.strip()!='-']
for s in sys.argv[1:]:
    P=json.load(open(f'ads/norix/live_dec8/ads/{s}.json'))
    print('=====',s,P['handle'],'|',P['title'])
    for l in lines(P['body_html']):
        if l.startswith('About Norix Furniture'): break
        print('  ',l)
    print('  VARIANTS:',[(v['title'],v['sku'],v['price'],v['compare_at_price'],round(v['grams']/453.592,1)) for v in P['variants']])
    print('  IMAGES:',[i['src'].split('/')[-1].split('?')[0] for i in P['images']])
