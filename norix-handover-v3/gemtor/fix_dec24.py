# Dec 24: apply Andrew's Gemtor marks in the MAIN doc (Zeemal: "fix everything which needed in main doc directly").
import json,sys,os
sys.path.insert(0,'scripts'); from docedit import plan
COMP='t.m09xwjumw45y'; COLL='t.2jdrv4jgun1o'; CS='t.cyzn5qph2zwz'; H975='t.fagaks8806l3'; H900='t.d20ysd7zez0'
H972='t.exkarhgoqpit'; H832='t.p5toovx41utm'; RS3='t.whk57fisiesk'; MRW='t.r1010nxe39o'
Q='Added to the new Questions and Missing Information tab.'
ops=[
('A',COMP,'Add to Gemtor question list',Q),
('A',COMP,'No, take it out unless we can verify','Done. It stays out of the 900 tab.'),
('A',COLL,'Make the change','OK. The collection title becomes "Gemtor Harnesses and Confined Space Retrieval Equipment" when we publish.'),
('A',COLL,'Teamsters / union made','OK, it stays out.'),
('A',COLL,'Collections check: the fall protection','OK. I will add the 3005 / 3015 to that collection (with the Fall Protection tag) when we publish its page.'),
('A',COLL,'I will probably redirect it','OK. I will publish it as a brand page for now.'),
('A',CS,'Ask Claude if we can use words on Gemtor','Yes in the body text, but not as the main target. "Confined space tripod" and "7-foot tripod" are generic searches, so a Gemtor page and a French Creek page would compete for the same search, and Google usually ranks only one of them. Brand searches like "Gemtor tripod" or "TP-7 tripod" are different and fine here. So I suggest each primary stays in only one page\'s H1 and meta title, and the other brand\'s pages use it once in the body where it reads naturally (for example "TP-7 confined space tripod" on this tab and the TP-7 / TP-9 tabs). Should I add that?'),
('A',H975,'For all products - move Standard Features','Done on all 6 harness tabs that have it (975 / 875, 900, 3000 / 3010, 3005 / 3015, 972 / 872, 832). It now comes right after Available Models and Options, before Applications. The vest harness, winch, tripod, quadpod, and davit tabs have no Standard Features section.'),
('A',H975,'Gemtor was bought recently by NSA','Yes, I suggest one short line. NSA (National Safety Apparel) announced the purchase on October 23, 2025. It tells buyers the brand is still supported and ties Gemtor to the NSA brands you carry. Suggested About Gemtor text for every Gemtor page: "Gemtor, Inc. is an ISO 9001 registered manufacturer of fall protection, confined space retrieval, and rescue equipment, based in Matawan, New Jersey, and part of National Safety Apparel (NSA) since 2025. Its products are designed to meet OSHA and ANSI standards." Should I make this change?'),
('A',H975,'Reset the SKU','Done. The live page already uses G600970-01 to -12 in order, with no gaps or duplicates, so nothing changes in Shopify. In the worksheet I fixed the Row # 29 MPN to 875-4. The 6 missing H SKUs are G600970-02, -03, -06, -07, -10, and -11, but the sheet clears those SKU cells when I fill them. Is that column protected?'),
('A',H972,'Fix, use -01, -02','Done. The live page already uses G600971-01 to -12 in order, so nothing changes in Shopify. The 6 missing H SKUs are G600971-02, -03, -06, -07, -10, and -11; the sheet clears those cells when I fill them (same as the 975 / 875).'),
('A',H900,'BUCKLES CONFLICT',Q),
('I',H900,'900-9:','**900H:** The same harness with hip D-rings'),
('A',H900,'Gemtor also makes the 900H','Done. Added to Available Models as a mention. To sell it as a variant I need its price (Questions tab).'),
('A',H832,'CHEST BUCKLE CONFLICT',Q),
('I',RS3,'RS3-100S:','**RS3-50T / RS3-100T:** 50 ft or 100 ft of non-conductive Technora synthetic cable\n**51C Pulley and 5105 Carabiner:** For running the cable over a TP-7 or TP-9 tripod head, sold separately'),
('A',RS3,'Pulley and carabiner: the Gemtor catalog','OK. I listed them in Available Models as separate items, so the customer can add them to the cart as their own line items. For the variants I need their prices (not on our worksheet, Questions tab). Proposed SKUs: G600976-05 (51C pulley) and G600976-06 (5105 carabiner), after the 4 RS3 models. The MRW and MW need the same pulley and carabiner; should they get these variants too?'),
('A',RS3,'Options: Gemtor also makes the RS3 with Technora','Done. Added to Available Models (RS3-50T / RS3-100T), no variant.'),
('A',MRW,'Is it redundant?','Yes, it is redundant. Applications already says it, in the intro ("where there is no ladder or other safe way in and out") and the "Retrieval systems" bullet, so I did not add it again.'),
('A',MRW,'WEIGHT CONFLICT (100 ft)',Q),
('I',MRW,'MRW-100S:','**MRW-50T / MRW-100T:** 50 ft or 100 ft of Technora synthetic cable'),
('A',MRW,'Options: Gemtor also makes the MRW with Technora','Done. Added to Available Models. To add it as a variant I need its price (Questions tab); proposed SKUs G600977-05 and -06.'),
]
if __name__=='__main__':
    R=plan(sys.argv[1],ops)
    for r in R:
        s=json.dumps(r,ensure_ascii=False); assert '—' not in s
    json.dump(R,open('gemtor/req_fix24.json','w'),ensure_ascii=False); print(len(R),'requests')
