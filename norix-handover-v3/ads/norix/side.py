# Print ADS body and ANC body as plain lines for one SKU. usage: python3 -I ads/norix/side.py SKU
import json,sys,re,html
s=sys.argv[1]
def lines(b):
    b=re.sub(r'<li[^>]*>','\n- ',b); b=re.sub(r'<(p|h\d|br|div)[^>]*>','\n',b); b=re.sub(r'<[^>]+>','',b)
    return [html.unescape(x).strip() for x in b.split('\n') if x.strip()]
for k in ('ads','anc'):
    P=json.load(open(f'ads/norix/live_dec8/{k}/{s}.json'))
    print('=====',k.upper(),P['handle'],'|',P['title'])
    for l in lines(P['body_html']): print('  ',l)
    print('  IMAGES:',[ (i['src'].split('/')[-1].split('?')[0], i.get('alt')) for i in P['images']])
