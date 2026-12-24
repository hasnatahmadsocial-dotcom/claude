# Dec 24: Gemtor "Questions and Missing Information" tab (Andrew: "Add to Gemtor question list" / "Add to list").
import json,sys
exec(open('scripts/doc-builder/build3.py').read())
Q=[('h1','Questions and Missing Information: Gemtor'),
('p','One list of the open questions, so we can ask Gemtor everything at once. Questions I could answer from the Gemtor website, catalog, manuals, or spec sheets are not on the list.'),
('h2','Questions for Gemtor'),
('n1','**900 buckles:** The Gemtor website says "Pass thru leg straps and chest strap", but the Gemtor catalog lists the 900 under quick connect ("Quick connect leg and chest straps"). Which is right? Our page says pass-thru, so the buckle type is left out of the 900 tab until we know.'),
('n1','**832 chest buckle:** The Gemtor website says "Pass thru chest strap", but the Gemtor catalog says "Quick connect chest strap". Which is right?'),
('n1','**MRW 100 ft weight:** The Gemtor website and catalog say 45 lbs, but the Gemtor MRW manual says 40 lbs. Which is right? The live variant stays 45 lbs until we know.'),
('h2','Missing Information (for you)'),
('n1','**51C pulley and 5105 carabiner:** Their prices are not on our worksheet. Proposed SKUs: G600976-05 (51C pulley) and G600976-06 (5105 carabiner) on the RS3. Should the MRW and MW get them too?'),
('n1','**900H (hip D-rings):** Its price, to add it as a variant of the 900.'),
('n1','**MRW-50T / MRW-100T (Technora cable):** Their prices, to add them as variants. Proposed SKUs: G600977-05 and G600977-06.'),
('n1','**Worksheet SKU column (H):** On the 975 / 875 and 972 / 872 rows, the sheet clears the 12 missing H-model SKUs when I fill them (G600970 and G600971: -02, -03, -06, -07, -10, -11). Is that column protected?'),
('h2','Already Answered'),
('b1','**Union made / Teamsters:** Left out, unless we can verify it (your answer).'),
('b1','**NSA:** NSA announced on October 23, 2025 that it bought Gemtor. My suggestion is on the 975 / 875 tab.'),
('b1','**RS3 and MRW Technora cable:** Listed in the body (your answer).'),
]
for k,m in Q: assert '—' not in m
if __name__=='__main__':
    R,txt=build(sys.argv[1],Q); json.dump(R,open('gemtor/req_q24.json','w'),ensure_ascii=False); print(len(R),'requests',len(txt))
