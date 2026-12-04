# Summary tab for the Cortech ADS copy doc (Andrew Dec 4: "make a summary tab at the bottom of the doc").
import json,sys
exec(open('../../scripts/doc-builder/build3.py').read())
exec(open('act1.py').read()); exec(open('act2.py').read())
DONE=[p['tab'] for p in P]+[p['tab'] for p in P2[:20]]
TODO=P2[20:]
GROUP={'seating':'Seating','dayroom':'Dayroom tables','cell':'Cell furniture, beds and bunks','storage':'Property storage','food':'Food service','janitorial':'Facility maintenance','hardware':'Hardware'}
def grp(lst):
    out=[]; seen=[]
    for p in lst:
        c=p['cat'];
        if c not in seen: seen.append(c)
    for c in seen: out.append(('b1',f"**{GROUP[c]}:** "+', '.join(p['tab'] for p in lst if p['cat']==c)))
    return out
pub=P+P2[:20]
I=[('h1','Summary: Cortech ADS Quick Update'),
 ('p','Status as of December 4, 2026.'),
 ('h2','Published'),
 ('p',f'All updates for the following {len(DONE)} products were published to ADS (americandetentionsupplies.com) on December 3, 2026. All {len(DONE)} pages were checked live again on December 4, 2026, and nothing has changed since publishing.')]
I+=grp(pub)
I+=[('p','**What changed on these pages**'),
 ('b1','New bottom sections: Applications (with one link to an ADS collection) and About Cortech, replacing "About Cortech USA by Correctional Technologies" (and "About Cortech Endurance Furniture" where it was on the page)'),
 ('b1','Factual corrections to match ANC and the Cortech spec sheets: lifetime warranty, 18 colors, static load and other spec fixes, "(hardware not included)", "do not use loose sand", typos'),
 ('b1','Variant names as on ANC (for example "Plain Top", Anchor "U-legs", 7703, EZ Bunk Blue Gray / Slate Blue, Structured Seating 42)'),
 ('b1','Weights from Cortech (replacing the 255 lb placeholders), the same as ANC'),
 ('b1','Sync 270, 272, 274, 276: SKUs changed to -01 / -02 so each variant has its own SKU, as on ANC'),
 ('b1','Images as on ANC: color photos added (no alt text) and the old color charts replaced with the 18-color chart, placed last'),
 ('b1','Not changed: URLs, page titles, prices, and the rest of each description'),
 ('h2','Not Yet Published'),
 ('p',f'The following {len(TODO)} products have tabs in this doc but have not been updated on ADS yet:')]
I+=grp(TODO)
I+=[('h2','Open Questions and Issues'),
 ('n1','**484S price:** ADS has $512.00 (compare-at $640), ANC has $94.40 (compare-at $118), the same as the bolt-down kit. You approved $544.00 / $680 on Nov 13, but ANC still shows $94.40. Prices on both sites are unchanged. Which price should both sites use?'),
 ('n1','**Sync 270, 272, 274, 276 weights:** still 255 lb (placeholder) on ADS and ANC. We left them as on ANC. The Cortech spec sheet gives 38 lb for the 274 Sync Wedge Chair. Should we set real weights on both sites?'),
 ('n1','**Steel Leg Laminate Table:** the two 30”×72” variants are still 255 lb on both sites (you said to keep the weights; Cortech gives no weight for them).'),
 ('n1','**7603 / 7605 Wall Mount Desk:** the 7605 compare-at price is $1,470 on ADS and $1,376 on ANC. We plan to match ANC.'),
 ('n1','**Meal Tray Drying Rack:** on ADS, 5 of the 6 variants are priced at full list price (price = compare-at). ANC uses 80% of list, except the 96090. We plan to match ANC unless you prefer otherwise.'),
 ('n1','**Cobra Can (3 ADS pages):** to be merged into one page as on ANC. After that, the other 2 pages need to be deleted and redirected to the merged page (your step), as you did on ANC.'),
 ('n1','**HM / HMP HookMax:** to be merged into one page with 10 variants as on ANC. After that, the HMP page needs to be deleted and redirected (your step). Neither page is in an ADS collection; we suggest Detention Facility Hardware and Equipment.'),
 ('n1','**Tiger Plates and Corner Guards collections:** both are only in Janitorial and Sanitation Supplies on ADS. We suggest also adding them to Detention Facility Hardware and Equipment.'),
 ('n1','**Corner Guards variants:** the ADS page has 92 older variants that all use the same SKU (ADS-C601647-01). We suggest replacing them with the ANC variants through your next import.'),
 ('n1','**18 Cortech products are on ANC but not on ADS:** 11 Summit products, Sequoia 210 and 215, SafeBin 35, 7611, 8601, 8602, and 8700. Should we add them to ADS?'),
 ('n1','**484 images:** the old alt text on the 12 color photos reads "484 / 448S" (typo). We left the old alt text as is.')]
if __name__=='__main__':
    s=json.dumps(I,ensure_ascii=False)
    print('done',len(DONE),'todo',len(TODO),'em' if '—' in s else 'no em dash')
    for k,t in I: print(k,t)
    if len(sys.argv)>1:
        R,txt=build(sys.argv[1],I); json.dump(R,open('req_summary.json','w'),ensure_ascii=False); print('req',len(R))
