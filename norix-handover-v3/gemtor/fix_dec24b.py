# Dec 24 late: Andrew "I commented on everything for Gemtor ... Add any remaining questions to the list."
import json,sys
sys.path.insert(0,'scripts'); from docedit import plan
Q='t.67phdtqjr6yt'; H975='t.fagaks8806l3'; H972='t.exkarhgoqpit'; H900='t.d20ysd7zez0'
RS3='t.whk57fisiesk'; MRW='t.r1010nxe39o'; MW='t.77pmzipt0aru'; QP1='t.u583knvzm70w'
PUL='**51C Pulley and 5105 Carabiner:** For running the cable over a TP-7 or TP-9 tripod head, sold separately'
ops=[
('A',Q,'51C pulley and 5105 carabiner: Their prices','Done. The April 2025 price list has both: 51C pulley list $93.75, our price $84.40; 5105 carabiner list $34.50, our price $31.10 (90%, like the rest of the worksheet). Shipping weights 1.25 lbs and 0.5 lbs. SKUs: RS3 G600976-05 / -06, MRW G600977-05 / -06, MW G600978-05 / -06. Both are now listed in Available Models on the RS3, MRW, and MW tabs.'),
('A',Q,'900H (hip D-rings): Its price','The price list has it: 900H-2 $85.60, 900H-4 $90.65, 900H-9 $99.25 list, so our prices are $77.00, $81.60, and $89.30. Proposed SKUs G600974-04, -05, -06, after the 3 current sizes. Weight 3.25 lbs.'),
('A',Q,'MRW-50T / MRW-100T (Technora cable)','Not on the April 2025 price list, so no variant for now (same as the RS3).'),
('I',Q,'MRW-50T / MRW-100T (Technora cable)','**875-4 (875, XL) price:** The price list says $329.50 list. The worksheet and the live page have $322.60 compare-at and $290.30 price, the same as the 875-2 (Universal). At 90% it would be $296.60 / $329.50. Should I change it?\n**5105 carabiner part number:** The price list has the 5105 at $34.50 (in 3 places) and a 5105-1 at $32.50 in the winch section, right after the 51C pulley. The Gemtor catalog and the CSRS3 kit list say 5105, so I used $34.50. OK?'),
('A',Q,'Worksheet SKU column (H)','Done. I unmerged G and H on those rows and filled the 12 SKUs (G600970 and G600971: -02, -03, -06, -07, -10, -11). They match the live pages.'),
('A',Q,'added a tab with Gemtor','Thank you. I checked all 67 worksheet prices against it. They all match (our price = 90% of list) except the 875-4, which is now in the list above. The 51C, 5105, and 900H prices are in their answers above. The Technora models are not on it.'),
('I',Q,'MRW 100 ft weight:','**QP-1 specs:** The Gemtor website and catalog say 310 lbs working load, base 48 lbs, boom 57 lbs. The Gemtor QP-1 owner\'s manual (Rev. 4-21) says 350 lbs (personnel) / 600 lbs (materials), base 46 lbs, boom 41 lbs. Which is right? The QP-1 tab uses the website numbers until we know.\n**QP-1 mounting bolts:** Are mounting bolts included with the QP-B permanent base? Gemtor does not say, so the QP-1 tab says "mounting bolts sold separately".'),
('R',Q,'NSA: NSA announced','My suggestion is on the 975 / 875 tab.','Your version of the About Gemtor text is now on every Gemtor page (your answer).'),
('A',H975,'Gemtor was bought recently by NSA','Done. Your version of the About Gemtor text is now on all 16 pages (the collection and the 15 products).'),
('U',H975,'Reset the SKU','The worksheet is fixed too: I unmerged G and H and filled the 6 SKUs.'),
('U',H972,'Fix, use -01, -02','The worksheet is fixed too: I unmerged G and H and filled the 6 SKUs.'),
('U',H900,'Gemtor also makes the 900H','The April 2025 price list has the 900H. Prices and proposed SKUs are on the Questions tab.'),
('U',RS3,'Pulley and carabiner: the Gemtor catalog','You said yes for the MRW and MW too. Prices from the April 2025 list: 51C $84.40, 5105 $31.10 (Questions tab).'),
('I',MRW,'MRW-50T / MRW-100T:',PUL),
('A',MRW,'Pulley and carabiner: the Gemtor catalog','Done (your yes on the Questions tab). Added to Available Models. Variants: G600977-05 (51C pulley, $84.40) and G600977-06 (5105 carabiner, $31.10).'),
('U',MRW,'Options: Gemtor also makes the MRW with Technora','Not on the April 2025 price list, so no variant for now.'),
('I',MW,'MW-100S:',PUL),
('A',MW,'Pulley and carabiner: the Gemtor catalog','Done (your yes on the Questions tab). Added to Available Models. Variants: G600978-05 (51C pulley, $84.40) and G600978-06 (5105 carabiner, $31.10).'),
('A',QP1,'SPECS CONFLICT','Added to the Questions tab.'),
('A',QP1,'Base plate size and bolt holes','Added to the Questions tab.'),
('A',QP1,'Made in the US','OK, it stays out, same as your answer on the TP-7 and QP-4 tabs.'),
]
OLD="Gemtor, Inc. is an American owned and operated, ISO 9001 registered manufacturer of fall protection, confined space retrieval, and rescue equipment. Its products are designed to meet OSHA and ANSI standards."
NEW="Gemtor, Inc. is an ISO 9001 registered manufacturer of fall protection, confined space retrieval, and rescue equipment. It is part of the National Safety Apparel (NSA) family of Personal Protective Equipment (PPE) brands. Its products are designed to meet OSHA and ANSI standards."
if __name__=='__main__':
    U=[(i,o) for i,o in enumerate(ops) if o[0]=='U']
    ops2=[('A',)+o[1:] if o[0]=='U' else o for o in ops]
    upd={o[3] for _,o in U}
    R=plan(sys.argv[1],ops2)
    for r in R:
        it=r.get('insertText')
        if it and it['text'].startswith(' Answer: ') and it['text'][9:] in upd: it['text']=' Update: '+it['text'][9:]
    R.append({'replaceAllText':{'containsText':{'text':OLD,'matchCase':True},'replaceText':NEW}})
    for r in R: assert '—' not in json.dumps(r,ensure_ascii=False)
    json.dump(R,open('gemtor/req_fix24b.json','w'),ensure_ascii=False); print(len(R),'requests')
