# Dec 24: Schaefer Questions tab rewritten after Pinnacle's answers (Zeemal "Yes update"). No Andrew marks on this tab (checked).
import json,sys; sys.path.insert(0,'scripts'); import docparas as dp
exec(open('scripts/doc-builder/build3.py').read())
TAB='t.pltl6y30w0uf'; SRC='schaefer/doc/sa_main_dec24_endnotes.json'
ITEMS=[('h1','Questions and Missing Information: Schaefer and Master'),
('p',"One list of what is still open for Schaefer and Master. Last updated Dec 24, after Pinnacle's answers (Dec 21, forwarded by you)."),
('h2','Still Open'),
('b1','**Redirects:** the 18 old URLs of the merged pages are drafts and show "not found" until the redirects are imported (CSV file sent to you).'),
('b1','**VKM36 / VKM36-B (non-OSHA drum fans):** Pinnacle says both are still available. To add them as variants on the VKM36-O page, I need their prices (proposed SKUs S601544-3 and S601544-4).'),
('b1','**PVM18:** you said "Add variant". I need its price, then I add it as SKU S600979-1 next to the PVM18C.'),
('b1','**PVM18C CFM:** the spec table says 2,200 CFM, but the feature list says up to 2,600. Pinnacle did not answer this one, so the page uses the spec table (2,200).'),
('b1','**Twister wall mounts (WMTA24-B / WMTA30-B):** to add as separate products after the January price list. The Twister page already says the mount is sold separately.'),
('b1','**Prices:** unchanged for now. The new Pinnacle price list (expected in January) will update prices and may show discontinued models.'),
('h2','Answered by Pinnacle (Dec 21)'),
('b1','**Still available:** 36DF, 36DF-3, 363P12DD-3, all six Twister pedestal models, and VKM36 / VKM36-B. The merged 36DF, 363P12DD, and TW-PRB pages stay as they are.'),
('b1','**Photos:** the new photos for VKM36-O, VKM24-O, and VKM42-2-B-O are on the pages.'),
('b1','**24CFO-B shipping:** 27×27×13 in, 35 lb (worksheet updated).'),
('b1','**VKC36 / VKC36-3 power cord:** in the box, not attached (most installs are hardwired). Added to the page.'),
('b1','**CFO speed control:** speeds are set with the pull chain; add-on speed controllers are not supported. The pages say nothing different.'),
('b1','**Washdown fans:** turn the fan off for cleaning. The pages make no "wash while operating" claim.'),
('b1','**363P12DD shipping:** palletized, 43×36×51 in, 155 lb (worksheet updated).'),
('b1','**24CFO-HL weight:** 35 lb (page and variant updated).'),
('b1','**WayCool:** 2-year warranty, 225 lb gross weight (page and variants updated).'),
('b1','**PVM18C warranty:** 2 years (added to the page).'),
('b1','**Master 8” warranty:** 1 year, the same as the 12” (page updated).'),
('h2','Answered Earlier'),
('b1','VK42 / VK42-3: discontinued (you redirected both pages to the collection)'),
('b1','VKWO36-B (black): there is no black model (you)'),
('b1','36CFO-Y (yellow): added to the CFO page at the same price (you)'),
('b1',"Master 12” photo: found in Pinnacle's photo library (1000×1000)"),
('b1',"VK24-3 black model name: VK24-B-3 (Pinnacle product list)"),
('b1',"Shipping weights and box sizes: from Pinnacle's product list for every model on it"),
('b1',"VK36 power cord and speed control: answered by Schaefer's current spec table"),
('b1','Master explosion proof: not claimed anywhere, so it stays off the page'),
('b1','Twister wall mount: not included; the spec sheets list the WMTA24-B / WMTA30-B as the recommended mount'),
('b1','30CFO-HL explosion proof: Schaefer calls the design spark proof and lists only the motor for Class I and II, Division 1, so the page does not call the fan explosion proof'),
('b1','Broken spec links (TW30B and 30CFO-HL sheets): left off; the pages link only working sheets'),
('b1','Wrong photos on the 24CFO-HL, 30CFO-HL, and 20PFR pages: replaced on the merged HL and PFR pages')]
for k,m in ITEMS: assert '—' not in m and '  ' not in m
T={t['id']:t for t in dp.load(SRC)}; P=T[TAB]['paras']
assert not any(dp.mark(r) for p in P for r in p['runs'])
end=P[-1]['e']-1
R=[{'deleteParagraphBullets':{'range':{'startIndex':1,'endIndex':end,'tabId':TAB}}},
   {'deleteContentRange':{'range':{'startIndex':1,'endIndex':end,'tabId':TAB}}},
   {'updateParagraphStyle':{'range':{'startIndex':1,'endIndex':2,'tabId':TAB},'paragraphStyle':{'namedStyleType':'NORMAL_TEXT'},'fields':'namedStyleType'}}]
r,txt=build(TAB,ITEMS); r[1]['updateTextStyle']['fields']='bold,italic,underline,strikethrough,link,foregroundColor,backgroundColor'
R+=r; json.dump(R,open('schaefer/req_q_dec24.json','w'),ensure_ascii=False)
print(json.dumps({'requiredRevisionId':json.load(open(SRC))['content']['revisionId']})); print(json.dumps(R,ensure_ascii=False))
