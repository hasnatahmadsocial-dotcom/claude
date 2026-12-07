# Final summary tab for the Cortech ADS doc (Zeemal Dec 7: "make summary tab, let Andrew know everything, ask him the open things").
# Replaces the Dec 4 summary (summary.py) in the COPY doc tab t.wqlmybat9ysy.
import json,sys
exec(open('../../scripts/doc-builder/build3.py').read())
exec(open('act1.py').read()); exec(open('act2.py').read())
ALL=P+P2
GROUP={'seating':'Seating','dayroom':'Dayroom tables','cell':'Cell furniture, beds and bunks','storage':'Property storage','food':'Food service','janitorial':'Facility maintenance','hardware':'Hardware'}
def grp(lst):
    out=[]; seen=[]
    for p in lst:
        if p['cat'] not in seen: seen.append(p['cat'])
    for c in seen:
        n=[p['tab'] for p in lst if p['cat']==c]
        out.append(('b1',f"**{GROUP[c]} ({len(n)}):** "+', '.join(n)))
    return out
I=[('h1','Summary: Cortech ADS Quick Update'),
 ('p','Status as of December 7, 2026.'),
 ('h2','Published'),
 ('p',f'All {len(ALL)} products in this doc are now updated on ADS (americandetentionsupplies.com). 29 were published on December 3 and the other {len(ALL)-29} on December 7, 2026. Each page was checked live after saving, and on December 7 all {len(ALL)} pages were checked again: nothing has changed since publishing.')]
I+=grp(ALL)
I+=[('p','**What changed on these pages**'),
 ('b1','New bottom sections: Applications (with one link to an ADS collection) and About Cortech. They replace "About Cortech USA by Correctional Technologies" and, where it was on the page, "About Cortech Endurance Furniture" or the HookMax series paragraph'),
 ('b1','Factual corrections to match ANC and the Cortech spec sheets'),
 ('b1','Variant names as on ANC, and weights from Cortech in place of the 255 lb placeholders (the same as ANC)'),
 ('b1','Sync 270, 272, 274, 276: SKUs changed to -01 / -02 so each variant has its own SKU, as on ANC'),
 ('b1','Images as on ANC: photos added (no alt text) and the old color charts replaced with the 18-color chart, placed last'),
 ('b1','Cobra Can: the 3 ADS pages were merged into the Cobra Can Food Grade / General Use page (URL kept), now titled "Cortech Cobra Can Trash Receptacle", with 18 variants: 9 General Use (Blue) at the original prices and 9 Flame Retardant (Gray) with the SKUs and prices from the Flame Retardant page. The dolly is mentioned as an option, not as a variant'),
 ('b1','HM / HMP HookMax: merged into the HM page (URL kept), now titled "Cortech Ligature Resistant Wall Hooks - HookMax / HookMax+ / HM / HMP" (your ANC title), with 10 variants ADS-C601082-01 to -10 at the existing price'),
 ('b1','Not changed: URLs, prices and compare-at prices, SKUs (except Sync and the two merges), and page titles (except the two merges)'),
 ('h2','Your Steps in Shopify'),
 ('p','These are the steps from the doc that only you can do. Please let us know when they are done, and we will check the pages live:'),
 ('n1','**Delete and redirect** the page "Cortech Cobra Can Flame Retardant Trash Receptacle" to the merged page "Cortech Cobra Can Trash Receptacle". Until then, the 9 Flame Retardant SKUs (ADS-C601098-01 to -09) are on both pages'),
 ('n1','**Delete and redirect** the page "Cortech Cobra Trash Can Dolly" to "Cortech Cobra Can Trash Receptacle"'),
 ('n1','**Delete and redirect** the page "Cortech HMP Ligature Resistant HookMax+ Wall Hooks" to the merged HookMax page "Cortech Ligature Resistant Wall Hooks - HookMax / HookMax+ / HM / HMP"'),
 ('n1','**Corner Guards variants:** the ADS page still has its 92 older variants, all with the same SKU (ADS-C601647-01), including the 2 names with a double space that you fixed on ANC. We left them for your import, as the CG tab says'),
 ('h2','Open Questions'),
 ('p','Nothing below has been changed on ADS. Please type your answer under each question (highlighted, as you usually do). We will then make the changes on ADS and check each page live.'),
 ('n1','**484S price:** ADS has $512.00 (compare-at $640). ANC has $94.40 (compare-at $118), the same as the bolt-down kit. On Nov 13 you approved $544.00 / $680 for ANC. Which price should both sites use?'),
 ('n1','**7605 compare-at price:** the 7605 All Plastic variant has a compare-at of $1,470 on ADS and $1,376 on ANC (the price, $1,100.80, is the same). Should we change ADS to $1,376?'),
 ('n1','**Meal Tray Drying Rack prices:** on ADS, all 6 variants are priced at list (price = compare-at, for example $6,910 / $6,910). On ANC they are 80% of list (for example $5,528 / $6,910), except the 96090, which you priced at list on purpose. Should ADS match ANC?'),
 ('n1','**Collections:** the merged HookMax page is in no ADS collection, and Tiger Plates and Corner Guards are only in Janitorial and Sanitation Supplies. Should we add all three to Detention Facility Hardware and Equipment, which is where their Applications link points?'),
 ('n1','**Tray and lid weights differ between the sites:** ADS has 20 lb for the Rock tray (2000), the X-Tray (3000) and the Rock tray with Cor-Flex (2000F), and 10 lb for the Rock lid (2000CL) and the Cor-Flex lid (2000CLF). ANC has 24 lb and 15 lb. The Cortech spec gives about 2 lb per tray, so a case of 10 is about 20 lb. We left both sites as they are. Which weights should we use?'),
 ('n1','**Placeholder weights (255 lb) still on both sites:** Sync 270, 272, 274, 276 (the Cortech spec gives 38 lb for the 274 Sync Wedge Chair), the two 30”×72” Steel Leg Laminate Table variants, all 18 Cobra Can variants and all 10 Cobra Mini Can variants (for the Cobra cans you asked for a note on the worksheet). Should we set real weights when Cortech provides them?'),
 ('n1','**Cobra Mini Can colors:** the variants are still Black, Grey, Blue, Green and Brown on both sites. When you decide the colors on ANC, should we make the same change on ADS?'),
 ('n1','**Older text that ANC no longer has:** we fixed only confirmed errors, so some older ADS text that is not in the Cortech spec sheets is still there, for example "Patent Pending" and the noise test (Solstice 100), "patent pending" and "lightest in the industry" (X-Tray), "virtually indestructible" (BevMax), "chemically resistant to hazardous fluids" (Chuckwagon carts), 6” casters on the Drying Rack (the spec says 5”), "individually numbered" (Barracuda Box) and "236 nominal thickness" (Ventura Mirror). Should we remove these to match ANC?'),
 ('n1','**ANC additions not copied to ADS:** we did not add the extra details that ANC has and ADS does not, such as warranties where ADS shows none, the "ligature resistant design" bullet (7201), and the model, installation and cleaning sections. Should we add them?'),
 ('n1','**18 Cortech products are on ANC but not on ADS:** 7611, 8601, 8602, 8700, the 11 Summit products (300, 301, 310, 311, 320, 321, 330, 331, 342 / 343, 353 / 354, 361 / 363 / 364), Sequoia 210 and 215, and SafeBin 35. Should we add them to ADS?'),
 ('n1','**484 images:** the old alt text on the 12 color photos reads "Cortech 484 / 448S Endurance Wedge Table" (448S should be 484S). We left the old alt text as it is. Should we fix it?')]
if __name__=='__main__':
    s=json.dumps(I,ensure_ascii=False)
    print(len(ALL),'em dash' if '—' in s else 'no em dash')
    for k,t in I: print(k,t)
    if len(sys.argv)>1:
        R,txt=build(sys.argv[1],I)
        R=[{'deleteContentRange':{'range':{'startIndex':1,'endIndex':int(sys.argv[2])-1,'tabId':sys.argv[1]}}}]+R
        json.dump(R,open('req_summary_final.json','w'),ensure_ascii=False); print('req',len(R))
