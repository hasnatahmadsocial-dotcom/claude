# Dec 24: apply Andrew's Misc answers IN THE MAIN DOC (Zeemal: "fix everything needed in main doc directly").
import sys,json,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),'../scripts'))
import docedit as de
P,L,C,B,Z='t.0','t.5lqu3z9ivol6','t.a3kppwr7ud3h','t.1gwosyvftdkt','t.9otco3g42crl'
A='https://www.anchortex.com/products/'
SPRAY=A+'licefreee-spray-lice-treatment'; GEL=A+'licefreee-gel-lice-treatment'; G6=A+'anc-games-assorted-games-and-recreation-g500006'
MT='Licefreee Head Lice Treatment Spray and Kit at Anchortex'
MD='Licefreee head lice treatment spray and kit kill lice and nits with sodium chloride, no chemical pesticides. Nit comb included. Plus Everyday Shampoo. Shop Anchortex.'
ops=[
# ---- Plan tab
('R',P,'There is no keyword sheet from Ricky','for these products yet, so','for these products (you confirmed Ricky will not send one), so'),
('R',P,'Licefreee: 4 pages into 1',' 4 pages into 1, with 4 variants (Gel, Spray, Everyday Shampoo, Kit).',' 4 pages into 1, with 3 variants (Spray, Everyday Shampoo, Kit). The Gel page is deleted and redirected, since you said not to keep the Gel.'),
('R',P,'Games: the 19 single game pages','the 19 single game pages into 3 products','the 19 single game pages and the G500006 Assorted page into 3 products'),
('R',P,'Board Games (12 variants):','Board Games (12 variants):','**Board Games (13 variants):**'),
('R',P,'Board Games (12 variants):','Cribbage Board Game','Cribbage Board Game, and the Scrabble Dictionary (from G500006)'),
('A',P,'That makes 4 products.','Noted. The games stay as 3 products for now; I can split the board games later if the collection page looks too bare.'),
('A',P,'Is the 3-product grouping for the games OK','Done. The game tabs stay as 3 products: Playing Cards and Card Games, Board Games, and the Puzzle Book page.'),
('A',P,'The Scrabble dictionary would not fit','Done. G500006 is merged: its Scrabble Dictionary is a new variant on the Board Games page (G500061-13, listed right after the Scrabble game). Its Scrabble game, checkers, and chess are already on the Board Games page, and its UNO and playing cards are on the Card Games page, so they are not added twice. The G500006 page is then deleted and redirected to the Board Games page. The G500006 tab now shows where each item goes. Only one point is still open: whether its Puzzle Book Variety Pack is the same as the Easy Pack (question on the Puzzle Book tab).'),
('A',P,'The Bob Barker prices above may help.','Done. No Bob Barker prices are used. Every variant will be $0.00 with no compare-at price (your note below).'),
('A',P,'Keywords: will Ricky send','Done. The tabs keep the keywords I picked from the product names and search results.'),
('A',P,'all of our prices are old and unreliable','Done. All variants on the merged Licefreee, Card Games, and Board Games pages and the Puzzle Book page will be $0.00 with no compare-at price, including the G500006 items (they were $10.80 to $67.50) and the NWI case of 144 decks on the Card Games page. The N500384 page itself keeps $131.30 / $154.50. Do you want it at $0 too?'),
('A',P,'would it make sense to have no variants','I suggest keeping the variants. On our store a $0.00 page shows "Get A Quote" and no Add to cart button (I checked the live Monopoly page), so nothing can be ordered with or without variants. With variants, each game keeps its own name, photo, and SKU, a quote request can say which game the buyer wants, each old page redirects to its own game, and when you get a price list you only need to add prices. Without variants, all 12 board games would share one SKU and the buyer could not choose a game.'),
# ---- Licefreee tab
('R',L,'Licefreee: Head Lice Treatment Spray, Gel, Kit','Spray, Gel, Kit, and Everyday Shampoo (4 Products, Merged Page)','Spray, Kit, and Everyday Shampoo (3 Products, Merged Page)'),
('R',L,'Page kept: https',GEL,f'[{SPRAY}]({SPRAY})'),
('R',L,'Licefreee! Spray Lice Treatment: https','Licefreee! Spray Lice Treatment: '+SPRAY,f'**Licefreee! Gel Lice Treatment (no Gel variant, page deleted and redirected):** [{GEL}]({GEL})'),
('R',L,'H1: Licefreee Head Lice','Spray, Gel, Kit, and Everyday','Spray, Kit, and Everyday'),
('R',L,'Current H1 (kept page): Licefreee! Gel','Licefreee! Gel Lice Treatment','Licefreee! Spray Lice Treatment'),
('R',L,'Current subtitle (kept page): LiceFreee FG10275','FG10275','FG10241'),
('R',L,'Choose the spray, the gel, or the kit','Choose the spray, the gel, or the kit','Choose the spray or the kit'),
('R',L,'The spray goes on dry hair','The gel is applied','The kit has the gel, which is applied'),
('R',L,'Nit Comb: Included with','the spray, the gel, and the kit,','the spray and the kit,'),
('D',L,'FG10275 – Licefreee Gel:'),
('R',L,'Gel: With the root applicator','Gel:','**Gel (in the kit):**'),
('R',L,'What is the difference between the Licefreee Spray and Gel?','Spray and Gel?','**Spray and Kit?**'),
('R',L,'The spray stays in the hair and dries','The gel stays on for at least 60 minutes under a plastic cap and is then combed out and rinsed.','The kit has the gel, which stays on for at least 60 minutes under a plastic cap and is then combed out and rinsed, plus an Everyday Shampoo for daily use after treatment.'),
('R',L,'Meta title (62 characters)','Meta title (62 characters): Licefreee Head Lice Treatment Spray, Gel, and Kit at Anchortex',f'**Meta title ({len(MT)} characters):** {MT}'),
('R',L,'Current meta title (kept page): Licefreee! Gel','Licefreee! Gel Lice Treatment | Anchortex','Licefreee! Spray Lice Treatment | Anchortex'),
('R',L,'Meta description (172 characters)','Meta description (172 characters): Licefreee head lice treatment spray, gel, and kit kill lice and nits with sodium chloride, no chemical pesticides. Nit comb included. Plus Everyday Shampoo. Shop Anchortex.',f'**Meta description ({len(MD)} characters):** {MD}'),
('R',L,'Merge: keep the Gel page','Merge: keep the Gel page (product ID 6236563046588, the row where you wrote "merge into 1") and change its URL handle to licefreee-lice-treatment with "Create a URL redirect" ticked, since the merged page is no longer only the gel. Add the Spray, Everyday Shampoo, and Kit as variants. Their 3 pages (listed at the top) then need to be deleted and redirected to the new URL.',
  'Merge (changed Dec 24, since the Gel is not kept): keep the Spray page (product ID 6236563275964) and change its URL handle to licefreee-lice-treatment with "Create a URL redirect" ticked. Add the Everyday Shampoo and Kit as variants. The Gel, Everyday Shampoo, and Kit pages (listed at the top) then need to be deleted and redirected to the new URL.'),
('R',L,'New SKUs (one SKU for the merged product','L500455-1 Gel, L500455-2 Spray, L500455-3 Everyday Shampoo, L500455-4 Kit (worksheet row order). Option name "Product", variant names "FG10275 - Gel, 8 oz", "FG10241 - Spray, 6 oz", "FG10256 - Everyday Shampoo, 8 oz", "FG10285 - Kit". Current SKUs: L500455, L500453, L500454, L500452.',
  'L500453-1 Spray, L500453-2 Everyday Shampoo, L500453-3 Kit. Option name "Product", variant names "FG10241 - Spray, 6 oz", "FG10256 - Everyday Shampoo, 8 oz", "FG10285 - Kit". Current SKUs: L500453 (Spray), L500454 (Everyday Shampoo), L500452 (Kit); the Gel SKU L500455 is no longer used.'),
('A',L,'What prices should I use? None','Done. All 3 variants stay $0.00 with no compare-at price.'),
('A',L,'Keep the Gel variant?','Done. No Gel variant. The Gel is out of the H1, intro, models, FAQ, and meta, and the Gel page is deleted and redirected. Since the Gel page was the kept page, I moved the merge to the Spray page (Merge and SKU notes above). The Kit still contains the gel, so the Kit line and "How to Use" still describe it.'),
('A',L,'Do you know the case packs and case weights?','OK, no change. "Case of 24 bottles" stays on the Spray line only (from our current Spray page), and the weights stay as they are now.'),
# ---- Card Games tab
('R',C,'N500384 variant: since its page stays','Price and compare-at copied from its page: $131.30 / $154.50, weight 35 lbs.','Price $0.00 like the other variants (your answer on the plan tab); its own page keeps $131.30 / $154.50. Weight 35 lbs.'),
('A',C,'Prices: the 6 game pages are $0.00','All $0.00 with no compare-at price (your answer on the plan tab).'),
('I',C,'Collection: all 7 are already in','G500006 merged (your answer on the plan tab): its UNO card game and playing cards are already covered by this page, so no variants are added for them.'),
# ---- Board Games tab
('R',B,'Classic Board Games (12 Products, Merged Page)','12 Products','13 Products'),
('R',B,'Pages merged into this one (11):','(11)','**(12)**'),
('I',B,'Cribbage Board Game: https',f'**G500006 Assorted Games and Recreation (its Scrabble Dictionary becomes a variant here):** [{G6}]({G6})'),
('I',B,'Classic Scrabble Game Set (Hasbro): English','**Scrabble Dictionary:** Word dictionary for checking plays in Scrabble'),
('R',B,'Merge: keep the Monopoly page','Add the other 11 games as variants. The 11 merged pages (listed at the top)','Add the other 11 games and the Scrabble Dictionary (from G500006) as variants. The 12 merged pages (listed at the top)'),
('R',B,'New SKUs (one SKU for the merged product, as you asked on Schaefer): G500061-1','-12 Cribbage (family games first, then 2-player games).','-12 Cribbage (family games first, then 2-player games), -13 Scrabble Dictionary (from G500006, listed right after the Scrabble game).'),
('R',B,'New SKUs (one SKU for the merged product, as you asked on Schaefer): G500061-1','G500055, G500120.','G500055, G500120, G500006-01.'),
('A',B,'Prices: all 12 pages are $0.00','All $0.00 with no compare-at price (your answer on the plan tab).'),
('R',B,'G500006 Assorted also sells Scrabble','G500006 Assorted also sells Scrabble, checkers, and chess (see question 2 on the plan tab).','G500006 merged (your answer on the plan tab): its Scrabble Dictionary is variant 13 here, and its Scrabble game, checkers, and chess are the same games already on this page. Its page is deleted and redirected here. Its only image is a Giant UNO box, so the Scrabble Dictionary has no photo.'),
# ---- Puzzle Book tab
('R',Z,'G500006 Assorted has a "Puzzle Book Variety Pack"','Is that the same product as this Easy Pack (G500125, 5 lbs)?','Is that the same product as this Easy Pack (G500125, 5 lbs)? Since G500006 is now merged, this decides where it goes: if it is the same, nothing changes here; if not, it becomes a 2nd variant on this page.'),
('A',Z,'What price should I use?','Done. It stays $0.00 with no compare-at price (your answer on the plan tab).'),
]
R=de.plan(os.path.join(os.path.dirname(__file__),'doc/main_dec24_before3.json'),ops)
json.dump(R,open(os.path.join(os.path.dirname(__file__),'req_fix24.json'),'w'),ensure_ascii=False)
print(len(R),'requests')
