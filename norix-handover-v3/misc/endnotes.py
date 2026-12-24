# Dec 24: End Notes tab, Misc main doc (text approved by Zeemal + G500006 line she asked for).
import json,sys
exec(open('scripts/doc-builder/build3.py').read())
ITEMS=[('h1','End Notes'),
('p','Everything was published on ANC and on ADS on Dec 24.'),
('p','The G500006 Assorted page was merged as you said: the Scrabble Dictionary is now on the Board Games page, and its other items were already on the Card Games, Board Games, or Puzzle Book pages.'),
('p',"On ADS I made the same changes (merges, variants, $0 prices, photos), but the text is written separately, since you didn't want the ANC copy repeated there."),
('p',"ADS didn't have pages for the 3-in-1 set, Cribbage, or the Scrabble Dictionary, so the ADS Board Games page has 10 games. Let me know if you want them added there too."),
('p','Still open: the redirects for the old URLs, 20 on ANC and 17 on ADS. Both files are ready, they just need to be imported. Also, the Pinochle and NWI photos came from the old pages and are under 500 px, so they could be replaced if better ones turn up.'),
('p','Suggestions: the Board Games page could be split later if it looks too long, like you mentioned. Prices can go back on once there\'s a current price list.')]
R,t=build(sys.argv[1],ITEMS); json.dump(R,open('misc/req_endnotes.json','w'),ensure_ascii=False); print(json.dumps(R,ensure_ascii=False))
