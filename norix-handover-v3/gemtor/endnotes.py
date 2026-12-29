# Dec 29: End Notes tab, Gemtor main doc (Andrew asked; Zeemal: "just do end notes").
import json,sys
exec(open('scripts/doc-builder/build3.py').read())
ITEMS=[('h1','End Notes'),
('p','Everything was published on ANC on Dec 24: the Gemtor collection page and all 15 product pages. No pages were merged, so there were no old URLs to redirect or delete, and the URLs, SKUs, and prices stayed the same. I also added the 3005 / 3015 to the fall protection collection, like you said.'),
('p',"Where Gemtor's website, catalog, and manuals don't agree (the 900 and 832 buckles, the MRW 100 ft weight, and the QP-1 and QP-4 specs), I used the website numbers or left the detail out. Those questions are on the Questions tab for Gemtor."),
('p',"Still open: the 51C pulley and 5105 carabiner are listed on the RS3, MRW, and MW pages but aren't variants yet, and the 900H isn't a 900 variant yet. I can add them with the SKUs on the Questions tab. The 875-4 price also needs your OK ($290.30 now, $296.60 at 90% of list).")]
R,t=build(sys.argv[1],ITEMS); json.dump(R,open('gemtor/req_endnotes.json','w'),ensure_ascii=False); print(json.dumps(R,ensure_ascii=False))
