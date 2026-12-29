# ADS versions of the 4 Misc pages. Same FACTS as the ANC pages (Andrew-approved doc tabs),
# own wording (Andrew's ADS rule: do not copy ANC copy; Evac ADS pattern: 0 shared 8-word runs,
# "Applications in Correctional Facilities", MT "... at American Detention Supplies",
# MD ends "Shop American Detention Supplies.", link "Explore our <a>..</a> collection at American Detention Supplies.").
# usage: python3 -I misc/ads_copy.py            -> checks + writes ads/html/MISC-*-ADS.html
import re,html,sys
ADS='https://www.americandetentionsupplies.com/collections/'
BH='Behavioral healthcare facilities, including psychiatric hospitals and residential treatment centers'
DISC='<p>Product names, colors, box designs, and materials may change without notice.</p>'
def ul(items): return '<ul>\n'+''.join(f'  <li>{i}</li>\n' for i in items)+'</ul>'
def b(lbl,txt): return f'<strong>{lbl}:</strong> {txt}'
def faq(qs): return '<h2>Frequently Asked Questions</h2>\n'+'\n'.join(f'<p><strong>{q}</strong></p>\n<p>{a}</p>' for q,a in qs)
def link(h,t): return f'<p>Explore our <a href="{ADS}{h}">{t}</a> collection at American Detention Supplies.</p>'

P={}
P['LICE']=dict(
 anc='shopify-html/MISC-LICEFREEE.html',
 h1='Licefreee Pesticide-Free Lice Treatment Spray, Kit, and Shampoo',
 sub='Sodium Chloride Lice Spray and Gel Kit with a Nit Comb, Plus a Daily Shampoo for Follow-Up Care',
 mt='Licefreee Lice Spray, Kit, and Shampoo at American Detention Supplies',
 md='Licefreee lice spray, gel kit, and Everyday Shampoo treat head lice and nits with sodium chloride instead of pesticides, for jails and juvenile facilities. Shop American Detention Supplies.',
 body='\n'.join([
 '<p>When head lice turn up in a housing unit, medical staff need a treatment they can use on site without chemical pesticides. <strong>Licefreee</strong> uses sodium chloride to kill head lice, including super lice, along with their eggs (nits), and the spray and the kit each come with a nit comb for removing dead lice and nits.</p>',
 '<p>Treat with the spray or the gel kit, then switch to the Everyday Shampoo in place of regular shampoo to help prevent reinfestation. Licefreee is for adults and for children from 6 months of age.</p>',
 ul([b('Active Ingredient','Sodium chloride (Natrum muriaticum 1X HPUS 10%); homeopathic, no chemical pesticides'),
     b('Kills','Head lice, super lice, and lice eggs (nits)'),
     b('Nit Comb','Comes with the spray and with the kit'),
     b('Who Can Use It','Adults and children from 6 months; not for babies under 6 months'),
     b('Store At','15°C to 30°C (59°F to 86°F)'),
     b('Origin','Made in the U.S.A. using U.S. and imported ingredients')]),
 '<p><strong>Available Models and Options</strong></p>',
 ul([b('FG10241 – 6 oz Spray','Non-aerosol pump bottle, nit comb included; sold by the case of 24 bottles'),
     b('FG10287 – 12 oz Spray','Larger spray bottle, nit comb included'),
     b('FG10256 – 8 oz Everyday Shampoo','Daily maintenance shampoo for use after treatment'),
     b('FG10285 – Lice Treatment Kit','Licefreee Gel with a root applicator and a nit comb, plus an 8 oz Everyday Shampoo')]),
 '<h2>How to Use</h2>',
 ul([b('Spray','Soak dry hair and the whole scalp, then let the hair air dry; no rinsing is needed. Comb out the dead lice and nits, and wash and style the hair as normal once it is dry'),
     b('Gel (kit)','Use the root applicator to work the gel into dry hair and the whole scalp, beginning at the nape of the neck and behind the ears. Leave it under a plastic cap for 60 minutes or longer, comb out the dead lice and nits, and rinse. Licefreee recommends a second treatment 7 to 10 days later'),
     b('Everyday Shampoo','Begin one day after treating with the spray or gel, and use it every day instead of regular shampoo for 7 to 10 days or more. Lather and leave on for 2 minutes, rinse, then lather again for 3 minutes')]),
 '<h2>Applications in Correctional Facilities</h2>',
 '<p>Licefreee is a good fit for facilities that treat head lice in house and need to stop it from spreading:</p>',
 ul(['Jails, prisons, and detention centers','Juvenile detention centers and youth residential programs','Homeless and emergency shelters and group homes']),
 link('hair-care','Hair Care'),
 faq([('Which should I choose, the spray or the kit?','The spray is left in the hair to dry, with no rinsing. The kit uses a gel that stays on under a plastic cap for 60 minutes or more before it is combed out and rinsed, and it adds an Everyday Shampoo for daily follow-up. Both use sodium chloride and include a nit comb.'),
      ('Is Licefreee pesticide-free?','Yes. Licefreee works with sodium chloride in a homeopathic formula and contains no chemical pesticides.'),
      ('Are there age limits?','It is for adults and children 6 months and older. Check with a doctor first if the lice are in the eyebrows or eyelashes, or before using the Everyday Shampoo while pregnant.'),
      ('Does the Everyday Shampoo treat lice?','It is not the treatment itself. It replaces regular shampoo every day once the spray or gel treatment is done, to help prevent reinfestation.')]),
 '<p>Claims are based on traditional homeopathic practice, not accepted medical evidence. Not evaluated by the FDA.</p>',
 '<h2>About Licefreee</h2>',
 '<p>Licefreee head lice products contain no chemical pesticides. The line covers sprays, gels, shampoos, and nit combs, all made in the U.S.A. using U.S. and imported ingredients.</p>']))

P['CARDS']=dict(
 anc='shopify-html/MISC-CARDS.html',
 h1='Playing Cards and Card Games: Bicycle, NWI, UNO, Rook, and More',
 sub='Standard and Pinochle Decks, a 144-Deck Case, and Word and Party Card Games for Dayrooms and Commissary',
 mt='Playing Cards and Card Games at American Detention Supplies',
 md='Bicycle standard and Pinochle decks, a case of 144 NWI decks, and UNO, Rook, Scrabble Slam, and Duple card games for jail dayrooms and commissary. Shop American Detention Supplies.',
 body='\n'.join([
 '<p>Card games take up little room and are quick to learn, which makes them a dayroom staple in jails and prisons. This page has Bicycle standard and Pinochle decks, NWI decks by the case for commissary, and 4 card games: UNO, Rook, Scrabble Slam, and Duple.</p>',
 ul([b('Decks','Bicycle standard index deck, Bicycle Pinochle deck, and NWI decks in a case of 144'),
     b('Card Games','UNO, Rook, Scrabble Slam, and Duple'),
     b('Number of Players','2 to 10, depending on the game'),
     b('Ages','7 and up (UNO), 8 and up (Rook), 10 and up (Duple)')]),
 '<p><strong>Available Models and Options</strong></p>',
 ul([b('Bicycle Standard Playing Cards','Standard index decks, sold as a pack, for any card game; red or blue decks, selected at random'),
     b('Bicycle Pinochle Playing Cards','A single standard index Pinochle deck with extra pips along the top and rules for several versions of the game; red or blue, selected at random'),
     b('NWI Playing Cards, Case of 144 Decks','12 boxes of 12 full decks, each deck in its own box; red and blue print on plastic coated white card stock'),
     b('UNO Card Game','Color and number matching game for 2 to 10 players, alone or in teams; for ages 7 and up'),
     b('Rook Card Game','Tournament-quality deck sorted by colors rather than suits, plus a score pad and the wild Rook bird card; the deck also works for other card games; for ages 8 and up'),
     b('Scrabble Slam Card Game','Quick word game where players slap down cards to change words; 2 to 6 players'),
     b('Duple Card Game','Party game for word lovers: players race to come up with a word using the letters on 2 cards. Includes 64 letter, 44 category, 8 wild, and 4 All-Play cards; for ages 10 and up, 3 to 6 players; a game takes 20 to 30 minutes')]),
 DISC,
 '<h2>Applications in Correctional Facilities</h2>',
 '<p>Typical uses include:</p>',
 ul(['Dayrooms and housing units in jails, prisons, and detention centers','Recreation programs in juvenile detention centers','Commissary sales',BH]),
 link('games','Games'),
 faq([('What is the difference between the standard and Pinochle decks?','The standard Bicycle deck works for any card game. The Pinochle deck is printed for Pinochle, with extra pips along the top of each card, and comes with rules for several ways to play.'),
      ('Which of these are word games?','Scrabble Slam and Duple. In both, players race to build or name words.')])]))

P['BOARD']=dict(
 anc='shopify-html/MISC-BOARD.html',
 h1='Board Games: Monopoly, Scrabble, Risk, Chess, Checkers, Dominoes, and More',
 sub='Hasbro Family Games and Pressman 2-Player Sets, from Sorry! and Yahtzee to Backgammon and 4-In-A-Row',
 mt='Board Games for Dayrooms at American Detention Supplies',
 md='Monopoly, Scrabble, Risk, Sorry!, Yahtzee, chess, checkers, backgammon, 4-In-A-Row, and dominoes for jail and prison dayrooms and recreation programs. Shop American Detention Supplies.',
 body='\n'.join([
 '<p>Board games give dayroom groups something structured to do together. This page has 12 classic games and a Scrabble dictionary in one place: family and strategy games from Hasbro, 2-player sets and dominoes from Pressman, and a Bicycle cribbage board.</p>',
 '<p>The Pressman chess, checkers, backgammon, and 3-in-1 sets have folding boards, and the dominoes are packed in a vinyl case. Depending on the game, 2 to 8 people can play.</p>',
 ul([b('Hasbro Games','Monopoly, Scrabble, Risk, Sorry!, and Yahtzee'),
     b('Pressman 2-Player Games','Chess, checkers, backgammon, a 3-in-1 set, and 4-In-A-Row'),
     b('Dominoes and Cribbage','Double six tournament set (Pressman) and a 3-track cribbage board (Bicycle)'),
     b('For Scrabble Players','A Scrabble dictionary to settle word challenges'),
     b('Number of Players','2 to 8, depending on the game')]),
 '<p><strong>Available Models and Options</strong></p>',
 ul([b('Classic Monopoly Game (Hasbro)',"Hasbro's Monopoly in its classic edition; 2 to 8 players"),
     b('Classic Scrabble Game Set (Hasbro)','Crossword game in English, with wooden letter tiles, wooden racks, and a folding textured board; 2 to 4 players'),
     b('Scrabble Dictionary','Word list for looking up plays and settling challenges during a Scrabble game'),
     b('Risk Game (Hasbro)','Strategy game of world conquest: 5 armies in war crates, dice, updated figures, and Mission cards; for ages 10 and up, 2 to 5 players'),
     b('Sorry! Game (Hasbro)','Game board, 45 cards, 16 pawns, and a guide; for ages 6 and up, 2 to 4 players'),
     b('Yahtzee Game (Hasbro)','Shaker, 5 dice, score pad, and game guide for the classic dice game; 2 or more players'),
     b('Classic Chess Set (Pressman)','32 black and ivory plastic Staunton pieces (2½” king) and a folding board; for ages 8 and up, 2 players'),
     b('Classic Checkers Set (Pressman)','24 interlocking plastic checkers in red and black, with a folding board; for ages 6 and up, 2 players'),
     b('Backgammon Set (Pressman)','Folding board and 2 dice; 2 players'),
     b('Checkers/Chess/Backgammon 3-in-1 Game Set (Pressman)','One 2-sided folding board in full color for all three games, with 30 interlocking plastic checkers, Staunton chess pieces (2½” king), and dice; for ages 8 and up, 2 players'),
     b('4-In-A-Row Checker Game (Pressman)','Line up 4 checkers in a row before your opponent does, while blocking their moves; 2 players'),
     b('Double 6 Tournament Dominos Game Set (Pressman)','Tournament-size set of 28 crystalline dominoes, plus instructions and a vinyl storage case; for ages 5 and up, 2 to 4 players'),
     b('Cribbage Board Game (Bicycle)','3-track board with 9 scoring pegs in red, blue, and white, plus short rules; for ages 10 and up, 2 or 3 players')]),
 DISC,
 '<h2>Applications in Correctional Facilities</h2>',
 '<p>Typical uses include:</p>',
 ul(['Dayrooms and housing units in jails, prisons, and detention centers','Recreation programs in juvenile detention centers','Commissary sales',BH]),
 link('games','Games'),
 faq([('Which games are for 2 players?','Chess, checkers, backgammon, the 3-in-1 set, and 4-In-A-Row. Cribbage takes 2 or 3 players.'),
      ('Which games work for bigger groups?','Monopoly takes 2 to 8 players and Risk takes 2 to 5. The dominoes, Scrabble, and Sorry! each take 2 to 4 players.'),
      ('Do the game boards fold?','Yes. The Pressman chess, checkers, backgammon, and 3-in-1 boards all fold.'),
      ('How big are the chess pieces?','They are Staunton style, with a 2½” king, in both the chess set and the 3-in-1 set.')])]))

P['PUZZLE']=dict(
 anc='shopify-html/MISC-PUZZLE.html',
 h1='Puzzle Book Easy Pack: 2 Dozen 80-Page Puzzle Books',
 sub='24 Books in Mixed Levels of Difficulty, 8”×11”, for Housing Units, Dayrooms, and Commissary',
 mt='Puzzle Book Easy Pack at American Detention Supplies',
 md='Puzzle Book Easy Pack: 24 assorted 80-page puzzle books, 8 x 11 inches, in mixed levels of difficulty for jail housing units, dayrooms, and commissary. Shop American Detention Supplies.',
 body='\n'.join([
 '<p>Puzzle books are quiet, solo recreation that works in a cell or a dayroom. The <strong>Puzzle Book Easy Pack</strong> holds 2 dozen assorted books of 80 pages each, in mixed levels of difficulty, so beginners and experienced solvers both have something to work on.</p>',
 ul([b('Books per Pack','24'),b('Pages','80 per book'),b('Size','8”×11”'),b('Difficulty','Mixed levels')]),
 DISC,
 '<h2>Applications in Correctional Facilities</h2>',
 '<p>Typical uses include:</p>',
 ul(['Housing units and dayrooms in jails, prisons, and detention centers','Recreation programs in juvenile detention centers','Commissary sales',BH]),
 link('games','Games'),
 faq([('How many books come in the pack?','There are 24 books. Each has 80 pages and measures 8”×11”.'),
      ('Are all the books the same level?','No, the books vary in difficulty.')])]))

def runs(h,n=8):  # 8-word runs inside each <p>/<li>/<h2> block (not across blocks)
    s=set()
    for x in re.findall(r'<(?:p|li|h2)>(.*?)</(?:p|li|h2)>',h):
        w=re.findall(r"[a-z0-9½”×!']+",html.unescape(re.sub(r'<[^>]+>',' ',x)).lower()); s|={' '.join(w[i:i+n]) for i in range(len(w)-n+1)}
    return s
ALLOWED={'active ingredient sodium chloride natrum muriaticum 1x hpus','ingredient sodium chloride natrum muriaticum 1x hpus 10','card games uno rook scrabble slam and duple'}  # ingredient name / product names
EXEMPT='claims are based on traditional homeopathic practice not accepted medical evidence not evaluated by the fda'
ok=True
for k,p in P.items():
    body=p['body']; anc=open(p['anc']).read()
    sh=sorted(r for r in runs(body)&runs(anc) if r not in EXEMPT and r not in ALLOWED)
    t=lambda s: len(s)
    iss=[]
    if '—' in body+p['h1']+p['sub']+p['mt']+p['md']: iss.append('EM DASH')
    if len(p['md'])>195: iss.append('MD>195')
    if not p['md'].endswith('Shop American Detention Supplies.'): iss.append('MD end')
    if not p['mt'].endswith('at American Detention Supplies'): iss.append('MT end')
    if 'Anchortex' in body: iss.append('Anchortex in body')
    if re.search(r'\S  +\S',body): iss.append('double space')
    hs=re.findall(r'<h2>(.*?)</h2>',body)
    print(f"## {k}: H1 {t(p['h1'])} | SUB {t(p['sub'])} | MT {t(p['mt'])} | MD {t(p['md'])} | H2 {hs}")
    print('   shared 8-word runs with ANC:',len(sh), sh[:5])
    print('   issues:',iss or 'none')
    if sh or iss: ok=False
    open(f'ads/html/MISC-{k}-ADS.html','w').write(body+'\n')
print('ALL OK' if ok else 'CHECK')
