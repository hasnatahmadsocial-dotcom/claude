# Dec 24: G500006 tab in the MAIN Misc doc rewritten as its merge plan (Andrew: "Merge. Put the Scrabble Dictionary in the same product as the Scrabble game").
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(H,'../scripts/doc-builder/build3.py')).read())
A='https://www.anchortex.com/products/'; U=A+'anc-games-assorted-games-and-recreation-g500006'
BG=A+'classic-board-games'
ITEMS=[('h1','G500006: Assorted Games and Recreation (Merged into the Game Pages)'),
('p',f'**Product URL:** [{U}]({U})'),
('p','**Your answer (plan tab, question 2):** "Merge. Put the Scrabble Dictionary in the same product as the Scrabble game."'),
('p','So this page is not rewritten. Its 7 items go to the merged game pages, and the page is then deleted and redirected. The page copy I drafted here before is no longer needed, so I removed it.'),
('h2','Where Each Item Goes'),
('b1','**Scrabble dictionary (G500006-01):** new variant on the Board Games page, "Scrabble Dictionary", SKU G500061-13, listed right after the Scrabble game'),
('b1','**Scrabble game (G500006-02):** already on the Board Games page (Classic Scrabble Game Set, G500061-2), not added twice'),
('b1','**Uno card game (G500006-03):** already on the Card Games page (UNO Card Game, G500067-4), not added twice'),
('b1','**Checker game (G500006-04):** already on the Board Games page (Classic Checkers Set, G500061-7), not added twice'),
('b1','**Chess game (G500006-05):** already on the Board Games page (Classic Chess Set, G500061-6), not added twice'),
('b1','**Playing Cards (G500006-06):** the Card Games page already has Bicycle decks and the NWI case of 144 decks; our page gives no brand or contents for this one, so no variant is added. Tell me if it is a different deck.'),
('b1','**Puzzle Book Variety Pack (G500006-07):** goes to the Puzzle Book page (G500125). If it is the same product as the Easy Pack (question on that tab), nothing is added; if not, it becomes a 2nd variant there.'),
('h2','Steps'),
('n1','Board Games page: add the "Scrabble Dictionary" variant (option "Game", SKU G500061-13, $0.00 with no compare-at price, 1 lb as now). Its only photo on our page is a Giant UNO box, so it gets no photo.'),
('n1',f'After the merged pages are live: delete the G500006 page and redirect {U} to the Board Games page (proposed URL {BG}), since 4 of its 7 items are there.'),
('n1','Prices: $0.00 everywhere, as you said. The old G500006 prices ($10.80 to $67.50) are not carried over.'),
('n1','Variant names: the merged pages use their own names (for example "UNO Card Game"), so the lowercase G500006 names go away with the page.'),
('n1','Collection: the merged pages are already in the Commissary and Recreation Items collection.')]
if __name__=='__main__':
    tab='t.pzdhidhf2fv2'; de=4815
    R=[{'deleteParagraphBullets':{'range':{'startIndex':1,'endIndex':de,'tabId':tab}}},
       {'deleteContentRange':{'range':{'startIndex':1,'endIndex':de,'tabId':tab}}},
       {'updateParagraphStyle':{'range':{'startIndex':1,'endIndex':2,'tabId':tab},'paragraphStyle':{'namedStyleType':'NORMAL_TEXT'},'fields':'namedStyleType'}}]
    r,txt=build(tab,ITEMS)
    r[1]['updateTextStyle']['fields']='bold,italic,underline,strikethrough,link,foregroundColor,backgroundColor'
    R+=r; R.append({'updateDocumentTabProperties':{'tabProperties':{'tabId':tab,'title':'G500006 - Assorted Games (Merged)'},'fields':'title'}})
    json.dump(R,open(os.path.join(H,'req_g6_24.json'),'w'),ensure_ascii=False); print(len(R)); 
    for k,t in ITEMS:
        assert '—' not in t and '  ' not in t
