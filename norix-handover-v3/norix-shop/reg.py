# Add a published Hondo/Forté product to scripts/registry.json using genh/genf data.
# Usage (from norix-handover-v3/): python3 -I norix-shop/reg.py <handle> <html> <baseline-after> "<subtitle>" "<mt>" "<md>"
import json,sys
h,html_,base,sub,mt,md=sys.argv[1:7]
r=json.load(open('scripts/registry.json'))
r=[x for x in r if x['handle']!=h]
r.append(dict(handle=h,html=html_,subtitle=sub,seo_title=mt,seo_desc=md,baseline=base))
json.dump(r,open('scripts/registry.json','w'),indent=1,ensure_ascii=False); print('registry',len(r))
