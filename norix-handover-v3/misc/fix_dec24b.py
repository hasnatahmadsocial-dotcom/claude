# Dec 24 (2nd pass, main Misc doc): Card Games 3 ops, Board Games race repair, Andrew's new answers, G500006 merge block (keeps his answers).
import sys,json,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../scripts'))
import docedit as de, docparas as dp
exec(open(os.path.join(H,'../scripts/doc-builder/build3.py')).read())
P,C,B,Z,G='t.0','t.a3kppwr7ud3h','t.1gwosyvftdkt','t.9otco3g42crl','t.pzdhidhf2fv2'
SRC=os.path.join(H,'doc/main_dec24_now.json')
GREEN={'color':{'rgbColor':{'red':0.85098039,'green':0.91764706,'blue':0.82745098}}}
CLEAR='bold,italic,underline,strikethrough,link,foregroundColor,backgroundColor'
ops=[
('R',C,'N500384 variant: since its page stays','Price and compare-at copied from its page: $131.30 / $154.50, weight 35 lbs.','Price $0.00 like the other variants (your answer on the plan tab); its own page keeps $131.30 / $154.50. Weight 35 lbs.'),
('A',C,'Prices: the 6 game pages are $0.00','All $0.00 with no compare-at price (your answer on the plan tab).'),
('I',C,'Collection: all 7 are already in','G500006 merged (your answer on the plan tab): its UNO card game and playing cards are already covered by this page, so no variants are added for them.'),
('A',P,'At this point, all of our prices are old','OK. The N500384 page keeps $131.30 / $154.50.'),
('A',Z,'G500006 Assorted has a "Puzzle Book Variety Pack"','Done. Nothing is added here: the G500006 Puzzle Book Variety Pack is this Easy Pack, so this page covers it.'),
]
R=de.plan(SRC,ops)
T={t['id']:t for t in dp.load(SRC)}
# ---- Board Games repair (descending positions)
bp=T[B]['paras']
p76=[p for p in bp if p['t'].startswith('Collection: all 12 are already in')][0]
PRE='Collection: all 12 are already in the Commissary and Recreation Items collection, so the m'
assert p76['t'].startswith(PRE) and 'tion 2 on the plan tab).' in p76['t'] and all(dp.mark(r)=='' for r in p76['runs'])
NEW='G500006 merged (your answer on the plan tab): its Scrabble Dictionary is variant 13 here, and its Scrabble game, checkers, and chess are the same games already on this page. Its page is deleted and redirected here. Its only image is a Giant UNO box, so the Scrabble Dictionary has no photo.'
s=p76['s']+U16(PRE); e=p76['e']-1
txt='erged page stays there.\n'+NEW
R+=[{'deleteContentRange':{'range':{'startIndex':s,'endIndex':e,'tabId':B}}},
    {'insertText':{'text':txt,'location':{'index':s,'tabId':B}}},
    {'updateTextStyle':{'range':{'startIndex':s,'endIndex':s+U16(txt),'tabId':B},'textStyle':{},'fields':CLEAR}}]
p69=[p for p in bp if p['t'].startswith('Prices: all 12 pages are $0.00')][0]
gr=[r for r in p69['runs'] if dp.mark(r)=='G']; hr=p69['runs'][-1]
assert dp.mark(hr)=='H' and hr['t']=='$0\n' and len(gr)==3
ANS=' Answer: All $0.00 with no compare-at price (your answer on the plan tab).'
nl=p69['e']-1
R+=[{'insertText':{'text':ANS,'location':{'index':nl,'tabId':B}}},
    {'updateTextStyle':{'range':{'startIndex':nl,'endIndex':nl+U16(ANS),'tabId':B},'textStyle':{'backgroundColor':GREEN},'fields':CLEAR}},
    {'updateTextStyle':{'range':{'startIndex':nl+1,'endIndex':nl+8,'tabId':B},'textStyle':{'bold':True},'fields':'bold'}},
    {'deleteContentRange':{'range':{'startIndex':gr[0]['s'],'endIndex':gr[-1]['e'],'tabId':B}}}]
# ---- G500006 merge block, inserted before "Keywords:" (Andrew's answers below are kept)
gp=T[G]['paras']; kw=[p for p in gp if p['t'].startswith('Keywords:')][0]
ITEMS=[('h2','Merged (Your Answer on the Plan Tab)'),
('p','Your answer (plan tab, question 2): "Merge. Put the Scrabble Dictionary in the same product as the Scrabble game." So this page is not rewritten. Its 7 items go to the merged pages, and the page is then deleted and redirected to the Board Games page. The draft below was written before your answer and is no longer needed. I kept it because your answers are in its notes.'),
('p','**Where each item goes:**'),
('b1','**Scrabble dictionary (G500006-01):** New variant on the Board Games page, "Scrabble Dictionary", SKU G500061-13, right after the Scrabble game'),
('b1','**Scrabble game (G500006-02):** Already on the Board Games page (G500061-2), not added twice'),
('b1','**Uno card game (G500006-03):** Already on the Card Games page (G500067-4), not added twice'),
('b1','**Checker game (G500006-04):** Already on the Board Games page (G500061-7), not added twice'),
('b1','**Chess game (G500006-05):** Already on the Board Games page (G500061-6), not added twice'),
('b1','**Playing Cards (G500006-06):** The Card Games page already has Bicycle decks and the NWI case of 144 decks, so no variant is added'),
('b1','**Puzzle Book Variety Pack (G500006-07):** The same product as the Puzzle Book Easy Pack (your answer on that tab), so nothing is added'),
('p','**Steps:**'),
('n1','Board Games page: add the "Scrabble Dictionary" variant (your capitalized name), SKU G500061-13, $0.00 with no compare-at price, 1 lb. The Giant UNO image is not used (your answer), so it has no photo.'),
('n1','After the merged pages are live: delete the G500006 page and redirect it to the Board Games page, since 4 of its 7 items are there.'),
('n1','The old G500006 prices are not carried over (your answer: they are not current).')]
for k,m in ITEMS: assert '—' not in m and '  ' not in m
r,btxt=build(G,ITEMS,start=kw['s'])
r[1]['updateTextStyle']['fields']=CLEAR
R+=r
R.append({'updateDocumentTabProperties':{'tabProperties':{'tabId':G,'title':'G500006 - Assorted Games (Merged)'},'fields':'title'}})
json.dump(R,open(os.path.join(H,'req_fix24b.json'),'w'),ensure_ascii=False)
print(len(R),'requests; rev',json.load(open(SRC))['content']['revisionId'])
