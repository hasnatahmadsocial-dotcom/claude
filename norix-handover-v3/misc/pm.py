# Miscellaneous Products batch 1 (Dec 22, 2026): Research and Merge Plan tab + Licefreee merged tab.
# COPY doc 1Fmji_2TgBPxAz8I5oHZi3rodKA5FhRBkJ7bju7arRfU only (main doc 1oe2fALl... = Andrew's, do not edit).
# Worksheet 1AMGdrA-ssZvYUXaGbkzXm9CgA9_KaHKAS8mXjozCiuE (Sheet1): Andrew's notes "merge into 1" (Licefreee rows 6-9),
#   "Merge these into 2-4 products - playing cards, board games, maybe others", "include N500384 cards in merged
#   playing card product, but do not delete", "G500006 was the original SKU ... no good supplier ... no prices".
# Sources: live pages misc/live (Dec 21-22), licefreee.com pages + products.json misc/site (lf_*), Quest Products SDS
#   articles (qp_*), Bob Barker Games & Puzzles + Hair Care category pages misc/comp (bb_*), web search Dec 22.
# Run: python3 -I pm.py                 -> checks
#      python3 -I pm.py build <i> <tabId> -> req_m<i>.json (0 plan, 1 Licefreee, 2 cards, 3 board games, 4 puzzle book, 5 G500006)
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
A='https://www.anchortex.com/products/'
C='https://www.anchortex.com/collections/'
TOIL=C+'prison-and-detention-toiletries-personal-care-supplies'
REC=C+'prison-and-detention-commissary-recreation-items'
LF='https://licefreee.com/products/'
QP='https://questproductsinc.freshdesk.com/support/solutions/articles/'

# ---------------- Research and Merge Plan ----------------
GAMES_CARDS=[('Bicycle Standard Playing Cards (pack of 2 decks)','G500067','anc-games-bicycle-standard-playing-cards-g500067'),
 ('Bicycle Playing Cards - Classic Pinochle','G500060','anc-games-bicycle-playing-cards-classic-pinochle-g500060'),
 ('UNO Card Game','G500124','anc-games-uno-card-game-g500124'),
 ('Rook Card Game','G500094','anc-games-rook-card-game-g500094'),
 ('Scrabble Slam Card Game','G500032','anc-games-scrabble-slam-card-game-g500032'),
 ('Duple Card Game','G500123','anc-games-duple-card-game-g500123')]
GAMES_BOARD=[('Classic Monopoly Game','G500061'),('Classic Scrabble Game Set','G500034'),('Risk Game','G500097'),('Sorry! Game','G500093'),
 ('Yahtzee Game','G500092'),('Classic Chess Set','G500058'),('Classic Checkers Set','G500057'),('Backgammon Set','G500056'),
 ('Checkers/Chess/Backgammon 3-in-1 Game Set','G500091'),('4-In-A-Row Checker Game','G500059'),('Double 6 Tournament Dominos Game Set','G500055'),
 ('Cribbage Board Game','G500120')]

PLAN=[('h1','Miscellaneous Products: Competitor Research and Merge Plan'),
 ('p','Checked December 22, 2026. Sources: your notes in the worksheet, our 24 live pages (4 Licefreee and 20 games) plus the N500384 playing card page, the Licefreee website (licefreee.com) and its safety data sheet pages, the Bob Barker website, and web search results. Search results come from a web search tool, not a Google rank tracker, so they show who competes, not exact rankings.'),
 ('p','There is no keyword sheet from Ricky for these products yet, so the keywords in the tabs are my picks from the product names and search results.'),
 ('h2','1. What the worksheet asks for'),
 ('b1','**Licefreee (4 pages):** merge into 1 product'),
 ('b1','**Games (20 pages):** merge into 2 to 4 products (playing cards, board games, maybe others)'),
 ('b1','**N500384 playing cards:** include in the merged playing card product, but do not delete its page'),
 ('b1','**G500006 Assorted Games and Recreation:** the original SKU; the single game pages have no prices because there is no good supplier'),
 ('h2','2. What our current pages look like'),
 ('b1','**Licefreee:** 4 pages (Gel, Spray, Everyday Shampoo, Kit), all $0.00 with no compare-at price, one 500×370 image each, and the same general meta description on all 4. All 4 are in the Toiletries and Personal Care Supplies collection.'),
 ('b1','**Games:** 19 single game pages, all $0.00 with no compare-at price, 1 lb each (the puzzle book pack 5 lb), plus the G500006 Assorted page. All 20 have the same general meta description ("behavorial" is misspelled in it). Only the G500006 Assorted page has prices ($10.80 to $67.50 for its 7 variants). All are in the Commissary and Recreation Items collection.'),
 ('b1','**N500384:** "Playing Cards - CARDS144", NWI brand, a case of 144 individually boxed decks, $131.30 (compare-at $154.50), in the Commissary and Recreation Items collection'),
 ('b1','**Errors on the current game pages:** the UNO subtitle says "Games - Duple Game", Scrabble says "wooden titles" (tiles), Rook says "card came", and 4-In-A-Row says "Compare to Connect 4" (a comparison with another brand). These go away with the merge.'),
 ('h2','3. Who sells these products'),
 ('p','**Licefreee:** I did not find any correctional or institutional supplier that sells Licefreee. The Licefreee website sends buyers to retail stores (Walmart, Target, H-E-B, Dollar General, Rite Aid, and others). Bob Barker, a large correctional supplier, sells other lice brands (Liceall, Pre-Emptive Strike, Claire, and Lice Trap Shampoo), not Licefreee. Our own store also sells Lice B Gone shampoo.'),
 ('p','**Licefreee prices on licefreee.com (December 22):** Spray 6 oz $11.99, Spray 12 oz $19.99, Kit $24.99, Everyday Shampoo 8 oz $11.99. The website no longer sells the Gel on its own (it comes inside the Kit), but Licefreee still has a safety data sheet for the Gel, updated in May 2026.'),
 ('p','**Games:** Bob Barker has one "Games & Puzzles" category with 31 products, and lists each game as its own product. Its prices (December 22):'),
 ('b1','**Card games:** UNO $10.92, Rook $10.39, Skip-Bo $16.28, Phase 10 $16.25'),
 ('b1','**Playing cards:** Economy Playing Cards $22.30 (12 per case), Aviator Playing Cards $36.24 (12 per case)'),
 ('b1','**Board games:** Monopoly $40.26, Risk $53.44, Sorry $33.76, Yahtzee $18.06, Chess $11.74, Backgammon $11.73, and silicone chess, checkers, and dominoes sets'),
 ('b1','**Puzzles and books:** Word Puzzle Variety Pack and Logic Puzzle Variety Pack $68.84 each (24 per case), Scrabble Dictionary $14.10'),
 ('p','Searches like "board games for correctional facilities" and "playing cards for jails" show news stories, prison policies, and wholesale card sites, but no correctional supplier product pages. So there is little competition for these searches.'),
 ('h2','4. My recommendation'),
 ('p','**Licefreee:** 4 pages into 1, with 4 variants (Gel, Spray, Everyday Shampoo, Kit). The full draft is on the next tab.'),
 ('p','**Games:** the 19 single game pages into 3 products (2 merged pages, and the puzzle book page on its own):'),
 ('b1','**Playing Cards and Card Games (7 variants):** '+', '.join(n for n,_,_ in GAMES_CARDS)+', and the NWI Playing Cards case of 144 decks (N500384, its own page stays as you said)'),
 ('b1','**Board Games (12 variants):** '+', '.join(n for n,_ in GAMES_BOARD)),
 ('b1','**Puzzle Books:** the Puzzle Book Easy Pack (G500125, 24 books) stays as its own page, since there is only one puzzle book product. If you want it merged too, it could go with the board games.'),
 ('p','If 12 board games is too many for one page, they can be split into 2: "Family Board Games" (Monopoly, Scrabble, Risk, Sorry!, Yahtzee) and "Chess, Checkers, and Dominoes" (the other 7). That makes 4 products.'),
 ('h2','5. Questions'),
 ('n1','Is the 3-product grouping for the games OK, or do you prefer 4 (board games split in 2)?'),
 ('n1','G500006 Assorted Games and Recreation: its 7 variants (Scrabble dictionary, Scrabble game, UNO, checkers, chess, playing cards, puzzle book variety pack) overlap the merged products. Should it be merged into them, kept as it is, or deleted and redirected? The Scrabble dictionary would not fit in any of the 3 groups.'),
 ('n1','Prices: every game variant except G500006 is $0.00, and so is every Licefreee page. Do you want to set prices before the merged pages go live? The Bob Barker prices above may help.'),
 ('n1','Which page should each merged product keep? For the games I suggest the Bicycle Standard Playing Cards page (G500067) and the Monopoly page (G500061), with new URLs and redirects, and SKUs from the kept page (G500067-1, -2... and G500061-1, -2...), the same way as Schaefer.'),
 ('n1','Keywords: will Ricky send a keyword sheet for these products? If so, I will update the tabs to his keywords.')]

# ---------------- Licefreee merged ----------------
KEPT='licefreee-gel-lice-treatment'
LFD=dict(key='lf',brand='Licefreee',tab='Licefreee - Lice Treatment (Merged)',
 short='Licefreee: Head Lice Treatment Spray, Gel, Kit, and Everyday Shampoo (4 Products, Merged Page)',
 handle='licefreee-lice-treatment',kept=KEPT,pid=6236563046588,
 merged=[('Licefreee! Spray Lice Treatment','licefreee-spray-lice-treatment'),('Licefreee! Everyday Shampoo','licefreee-everyday-shampoo'),
         ('Licefreee! Lice Treatment Kit','licefreee-kit-lice-treatment')],
 src=[LF+'licefreee-spray',LF+'licefreee-kit',LF+'licefreee-everyday-shampoo'],
 specs=[('Gel',QP+'60001234129-licefreee-gel'),('Spray',QP+'60001234130-licefreee-spray'),('Kit',QP+'60001234131-licefreee-kit-gel-everyday-shampoo-'),
        ('Everyday Shampoo',QP+'60001644630-licefreee-everyday-shampoo-tec-lice-shampoo')],
 kw='No keyword sheet from Ricky. Main term used: "lice treatment" (with "head lice", "lice spray", "nit comb", and "lice shampoo").',
 primary='lice treatment',
 h1='Licefreee Head Lice Treatment Spray, Gel, Kit, and Everyday Shampoo',
 cur_h1='Licefreee! Gel Lice Treatment',
 sub='Pesticide-Free Lice Treatments with a Nit Comb, Plus an Everyday Shampoo to Help Avoid Reinfestation',
 cur_sub='LiceFreee FG10275',
 intro=['Licefreee head lice treatments kill lice and their eggs (nits) with sodium chloride instead of chemical pesticides. Choose the spray, the gel, or the kit to treat head lice, and the Everyday Shampoo to help avoid reinfestation after treatment.',
        'The spray goes on dry hair and is left to air dry, with no rinsing. The gel is applied with a root applicator and combed out after 60 minutes. Both come with a nit comb and can be used on adults and children 6 months and older.'],
 bullets=['**Active Ingredient:** Sodium chloride (Natrum muriaticum 1X HPUS 10%), in a homeopathic formula with no chemical pesticides',
          '**Treats:** Head lice, including super lice, and nits',
          '**Nit Comb:** Included with the spray, the gel, and the kit, for removing dead lice and nits',
          '**Ages:** Adults and children 6 months and older; not for children under 6 months',
          '**Storage:** 59°F to 86°F (15°C to 30°C)',
          '**Made In:** The U.S.A., from U.S. and imported ingredients'],
 models=['**FG10275 – Licefreee Gel:** 8 oz bottle with a root applicator and a nit comb; one bottle can be used for up to two treatments, depending on hair thickness and length. Case of 24 bottles.',
         '**FG10241 – Licefreee Spray:** 6 oz non-aerosol pump spray bottle with a nit comb. Case of 24 bottles.',
         '**FG10256 – Licefreee Everyday Shampoo:** 8 oz daily lice shampoo',
         '**FG10285 – Licefreee Kit:** Licefreee Gel, an 8 oz Licefreee Everyday Shampoo, a root applicator, and a nit comb'],
 use=[('h3','[H2] How to Use'),
      ('b1','**Spray:** Spray dry hair and the entire scalp until fully soaked, and let it air dry without rinsing. Dead lice and nits can be combed out. Once the hair is dry, wash and style it as usual.'[:-1]),
      ('b1','**Gel:** With the root applicator, apply to dry hair and the entire scalp, starting at the back of the neck and behind the ears. Cover the hair with a plastic cap for at least 60 minutes, comb out the dead lice and nits, then rinse. A second treatment in 7 to 10 days is recommended'),
      ('b1','**Everyday Shampoo:** Start the day after a spray or gel treatment, in place of regular shampoo. Leave the lather on for 2 minutes, rinse, and repeat for 3 minutes. Use daily for at least 7 to 10 days')],
 apps=[('h3','[H2] Applications'),
       ('p','Licefreee products suit facilities that need to treat head lice on site:'),
       ('b1','**Correctional facilities:** Jails, prisons, and juvenile detention centers'),
       ('b1','**Shelters and group homes:** Homeless and emergency shelters and residential programs'),
       ('b1','**Schools, camps, and childcare:** Head lice outbreaks and follow-up care'),
       ('p',f"Explore Anchortex's [Toiletries and Personal Care Supplies]({TOIL}) collection for more personal care products.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
      ('p','**What is the difference between the Licefreee Spray and Gel?**'),
      ('p','The spray stays in the hair and dries, with no rinsing. The gel stays on for at least 60 minutes under a plastic cap and is then combed out and rinsed. Both are a lice treatment with sodium chloride, and both come with a nit comb.'),
      ('p','**Does Licefreee contain pesticides?**'),
      ('p','No. The active ingredient is sodium chloride in a homeopathic formula, with no chemical pesticides.'),
      ('p','**Who can use it?**'),
      ('p','Adults and children 6 months and older. Ask a doctor before use for lice in the eyebrows or eyelashes, and before using the Everyday Shampoo during pregnancy.'),
      ('p','**What is the Everyday Shampoo for?**'),
      ('p','It is used daily after a spray or gel treatment, in place of regular shampoo, to help avoid reinfestation. It is not the main treatment.'),
      ('p','Claims are based on traditional homeopathic practice, not accepted medical evidence. Not evaluated by the FDA.')],
 about=[('h3','[H2] About Licefreee'),
        ('p','Licefreee makes head lice treatments and lice prevention products with no chemical pesticides, including sprays, gels, shampoos, and nit combs. Its products are made in the U.S.A. from U.S. and imported ingredients.')],
 mt='Licefreee Head Lice Treatment Spray, Gel, and Kit at Anchortex',
 cur_mt='Licefreee! Gel Lice Treatment | Anchortex',
 md='Licefreee head lice treatment spray, gel, and kit kill lice and nits with sodium chloride, no chemical pesticides. Nit comb included. Plus Everyday Shampoo. Shop Anchortex.',
 cur_md='Low prices and fast shipping on Licefreee lice treatments and shampoos and other personal care and hygiene products for institutional use.',
 notes=[f'Merge: keep the Gel page (product ID 6236563046588, the row where you wrote "merge into 1") and change its URL handle to licefreee-lice-treatment with "Create a URL redirect" ticked, since the merged page is no longer only the gel. Add the Spray, Everyday Shampoo, and Kit as variants. Their 3 pages (listed at the top) then need to be deleted and redirected to the new URL.',
        'New SKUs (one SKU for the merged product, as you asked on Schaefer): L500455-1 Gel, L500455-2 Spray, L500455-3 Everyday Shampoo, L500455-4 Kit (worksheet row order). Option name "Product", variant names "FG10275 - Gel, 8 oz", "FG10241 - Spray, 6 oz", "FG10256 - Everyday Shampoo, 8 oz", "FG10285 - Kit". Current SKUs: L500455, L500453, L500454, L500452.',
        'Prices: all 4 pages are $0.00 with no compare-at price. Licefreee.com prices (December 22): Spray 6 oz $11.99, Kit $24.99, Everyday Shampoo 8 oz $11.99 (the Gel is not sold there on its own). Our Gel and Spray pages say they are sold by the case of 24, so they need a case price. What prices should I use?',
        'Gel: licefreee.com no longer sells the Gel on its own (it comes inside the Kit), but Licefreee updated the Gel safety data sheet in May 2026. Keep the Gel variant?',
        'Licefreee also makes a 12 oz Spray (FG10287). We only sell the 6 oz. Add it?',
        'Case packs and weights: our Gel and Spray pages say "case packed 24 bottles, must purchase in full cases"; the Kit and Everyday Shampoo pages give no case pack, so I left it out for those two. Current weights are 1 lb (Gel), 14 lbs (Spray, looks like a full case), 3 lbs (Everyday Shampoo), and 1 lb (Kit). No change made. The Gel size (8 oz) and "up to two treatments" also come from our current Gel page, since Licefreee no longer has a Gel page. Do you know the case packs and case weights?',
        'Left out from the current pages: "safe to use", "safe to use after traditional pesticide products", "patented nit comb", "stainless steel nit comb", and "helps relieve scalp itching". The current Licefreee pages do not say these about these products (itching is a separate Licefreee product, AfterLice). I added Licefreee\'s own note that the claims are based on homeopathic practice and are not evaluated by the FDA, as it appears on every Licefreee product page.',
        'Name: Licefreee writes "Licefreee" in its product names (the bottles say "Licefreee!"). I used "Licefreee" in the H1 and meta, so the name is the same everywhere.',
        'The kit\'s gel bottle size is not given by Licefreee, so the kit line does not give it.',
        'Images: each page has one 500×370 image. The Licefreee photos of these products are 450×450, below 500×500, so no photo is offered.',
        'Collection: all 4 pages are already in the Toiletries and Personal Care Supplies collection, so the merged page stays there.']
)

def pcontent(d):
    keptURL=A+d['kept']; newURL=A+d['handle']
    srcs=', '.join(f'[{u}]({u})' for u in d['src'])
    sp=', '.join(f'[{n}]({u})' for n,u in d.get('specs',[]))
    p=[('h1',d['short']),('p',f"**Page kept:** [{keptURL}]({keptURL})"),('p',f"**New URL (proposed):** {newURL}"),
       ('p',f"**Pages merged into this one ({len(d['merged'])}):**")]
    p+=[('b1',f"**{m}:** [{A+h}]({A+h})") for m,h in d['merged']]
    p+=[('p',f"**{d.get('srclabel','Manufacturer pages')}:** {srcs}")]
    if sp: p.append(('p',f"**Safety data sheets:** {sp}"))
    p+=[('p','**Keywords:** '+d['kw']),
        ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {d['h1']}"),('p',f"**Current H1 (kept page):** {d['cur_h1']}"),
        ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle (kept page):** {d['cur_sub']}"),
        ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    p.append(('p','**Available Models and Options**')); p+=[('b1',x) for x in d['models']]
    if d.get('after_models'): p.append(('p',d['after_models']))
    p+=d.get('use',[])+d['apps']+d['faq']+d.get('about',[])
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title (kept page):** {d['cur_mt']}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description:** {d['cur_md']}")]
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in d['notes']]
    return p

exec(open(os.path.join(HERE,'pm_games.py'),encoding='utf-8').read())
PAGES=[(dict(key='plan',tab='Research and Merge Plan'),PLAN),(LFD,pcontent(LFD)),(GC,gcontent(GC)),(GB,gcontent(GB)),(PZ,scontent(PZ))]
exec(open(os.path.join(HERE,'pm_g6.py'),encoding='utf-8').read()); PAGES.append((AS,scontent(AS)))

def norm(s): return re.sub(r'[\s\-–/]+',' ',re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('*','').lower())
def checks():
    H2OK=('[H2] Applications','[H2] Frequently Asked Questions','[H2] How to Use','[H2] About Licefreee')
    for d,c in PAGES:
        e=[]; hdr=True; models=set('**'+m.split('**')[1] for m in d.get('models',[]))
        for k,t in c:
            if k=='h2': hdr=False
            if '—' in t: e.append('EMDASH:'+t[:40])
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if t!=t.strip(): e.append('TRAIL:'+t[:40])
            if re.search(r'\d"',t): e.append('STRAIGHTQ:'+t[:50])
            if re.search(r"\d'",t): e.append('FOOTMARK:'+t[:50])
            ism=any(t.startswith(m) for m in models)
            if k=='b1' and t.rstrip().endswith('.') and d['key']!='plan' and not ism: e.append('BULLETDOT:'+t[:40])
            if k=='h3' and t.startswith('[H2]') and t not in H2OK: e.append('H2:'+t)
            if '–' in t and not (k=='h1' or (ism and d['key']=='lf')): e.append('ENDASH:'+t[:50])
            if k!='n1' and not hdr and re.search(r'anchortex\.com/products/',t): e.append('PRODUCTLINK:'+t[:40])
            if 'placeholder' in t.lower(): e.append('PLACEHOLDER')
        if d['key']=='plan': print(d['tab'],'| paras',len(c),e or 'ok'); continue
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if not d['md'].endswith('Shop Anchortex.') or not d['mt'].endswith(' at Anchortex'): e.append('ANCHORTEX')
        b=d.get('brand')
        if b and not (d['md'].startswith(b+' ') and d['mt'].startswith(b+' ') and d['h1'].startswith(b+' ')): e.append('BRAND FIRST')
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        kk=norm(d['primary']); faq=norm(' '.join(t for _,t in d['faq'])); first=norm(d['intro'][0]).split('. ')[0]
        pl={'H1':kk in norm(d['h1']),'sub':kk in norm(d['sub']),'first':kk in first,'FAQ':kk in faq,'MT':kk in norm(d['mt']),'MD':kk in norm(d['md'])}
        if not all(v for x,v in pl.items() if x!='sub'): e.append('KW-PLACEMENT')
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok'); print('   ',pl)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='build':
        exec(open(os.path.join(HERE,'../scripts/doc-builder/build3.py')).read())
        i=int(sys.argv[2]); tid=sys.argv[3]
        R,txt=build(tid,PAGES[i][1]); out=os.path.join(HERE,f'req_m{i}.json')
        json.dump(R,open(out,'w'),ensure_ascii=False); print(out,len(R),len(json.dumps(R)))
    else: checks()
