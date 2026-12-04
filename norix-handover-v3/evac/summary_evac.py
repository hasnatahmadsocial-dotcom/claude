# Summary tab for Andrew's Evac-Chair and REX doc (Andrew Dec 4: "make a summary tab at the bottom of the doc").
import json,sys
exec(open('../scripts/doc-builder/build3.py').read())
I=[('h1','Summary: Evac+Chair and REX Project'),
 ('p','Status as of December 4, 2026.'),
 ('h2','Published'),
 ('p','All updates for the collection page and all 18 products were published to ANC (anchortex.com) by December 2, 2026. The collection, REX DCS/CF and REX DCS first went live on November 23 and were updated on December 2 with the new H1, meta title and meta description rules. All 19 pages were checked live again on December 4, 2026, and nothing has changed since publishing.'),
 ('b1','**Collection:** Evacuation Chairs and Rescue Stretchers'),
 ('b1','**Rapid Extraction (3):** REX DCS/CF, REX DCS, REX ONE'),
 ('b1','**Evac+Chair chairs (7):** Power 800, Power 900, 700H, 600H, 300H, 400H, 750H'),
 ('b1','**Evac+Chair sleds, sheets and accessories (8):** Ulti-Mat, 220-ME Evac+Sled, 1-311 Transporter, 220-SHEET Evac+Sheet, 1-310 Comfy Seat, 1-313FP Storage Cabinet, 1-312 EVAC+Alarm, EBP-900 iEvac'),
 ('p','**What changed on these pages**'),
 ('b1','New descriptions, H1s, subtitles, meta titles and meta descriptions, using Ricky\'s keywords and your answers in each tab'),
 ('b1','Your corrections: capacities (Power 800 350 lbs, Power 900 500 lbs), warranties, 700H folded size, REX DCS sand tire variants deleted, 400H compare-at $2,867, 1-313FP returns note, Evac+Sheet vinyl and carpet versions, Elmridge on the iEvac page'),
 ('b1','Shipping weights: placeholder 200 lbs replaced with the product weight where you confirmed it was a placeholder (REX DCS/CF 58, REX DCS 52, Power 800 66, Power 900 66, 300H 19, 400H 30, Ulti-Mat standard 9, Evac+Sled 4.8, 1-313FP 57)'),
 ('b1','Photos added where you said yes (no alt text): stairwell photos on the chairs, REX ONE and REX DCS brochure photos, Evac+Sled, 1-313FP aluminum cabinet, iEvac side view; 600H images replaced with clean copies'),
 ('b1','Not changed: URLs, SKUs, and prices (except the 400H compare-at)'),
 ('h2','Open Questions and Issues'),
 ('n1','**500H (new product):** you asked to add the 500H with SKU E601258. The page has not been created yet; it needs copy and your review first.'),
 ('n1','**750H:** capacity 500 lbs (data sheet) or 440 lbs (brochure)? Straight stairs only? It has no compare-at price; should it have one (75%)? Would you like the larger versions of the 2 images? Shipping weight set to the chair weight (41 lbs), following your placeholder answers on the other tabs.'),
 ('n1','**700H:** should the stair size (16” minimum stair width, 20° to 40° stair angle) be added? Shipping weight set to the chair weight (32 lbs), following your placeholder answers on the other tabs.'),
 ('n1','**REX ONE:** weight 42 lbs (web page) or 48 lbs (brochure)? Open size 75”×18”, 75”×25” or 75”×26”? Both are left out of the copy. Shipping weight is still 75 lbs on all 8 variants.'),
 ('n1','**REX DCS:** size and weight are left out of the copy until confirmed (42 lbs suggested). Waiting for larger REX DCS photos from Rapid Extraction.'),
 ('n1','**REX DCS/CF:** the 2-page brochure PDF link is still on the page. Keep it?'),
 ('n1','**Ulti-Mat:** bariatric size and weight are not published; the bariatric variant is still 200 lbs.'),
 ('n1','**220-SHEET Evac+Sheet:** Evac+Chair gives no weight, so the variant is still 200 lbs (placeholder).'),
 ('n1','**1-311 Transporter:** no specs from Evac+Chair (capacity, size, warranty). You said you would ask.'),
 ('n1','**1-313FP Storage Cabinet:** which chair models fit in the cabinet? (You said you would check.)'),
 ('n1','**Ricky:** he reviewed the collection and the first products. He offered to review the rest only if asked.')]
if __name__=='__main__':
    s=json.dumps(I,ensure_ascii=False); print('em dash' if '—' in s else 'no em dash', len(I))
    if len(sys.argv)>1:
        R,txt=build(sys.argv[1],I); json.dump(R,open('req_summary.json','w'),ensure_ascii=False); print('req',len(R))
