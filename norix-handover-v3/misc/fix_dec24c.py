# Dec 24 (3rd pass): Andrew's last 3 answers in the Misc MAIN doc (12 oz Spray yes, Use G500067-3, Bicycle "idk, be vague").
import json,sys; sys.path.insert(0,'scripts'); from docedit import plan
SRC='misc/doc/main_dec24_final.json'; L='t.5lqu3z9ivol6'; C='t.a3kppwr7ud3h'
ops=[
('I',L,'FG10241 – Licefreee Spray: 6 oz','**FG10287 – Licefreee Spray, 12 oz:** 12 oz spray bottle with a nit comb'),
('A',L,'Licefreee also makes a 12 oz Spray (FG10287)','Done. Added as a variant right after the 6 oz: "FG10287 - Spray, 12 oz", SKU L500453-4 (next number after the 3 merge SKUs), $0.00 with no compare-at price, and a line under Available Models. Licefreee gives no weight or case pack, so I use 1 lb (one bottle).'),
('A',C,'N500384 variant: since its page stays','OK. The variant uses G500067-3.'),
('A',C,'Bicycle Standard: our page says "Pack of 2 decks"','Done. With your edit the line gives no deck count ("Pack of standard index decks").'),
]
R=plan(SRC,ops); rev=json.load(open(SRC))['content']['revisionId']
json.dump(R,open('misc/req_fix24c.json','w'),ensure_ascii=False); print(rev); print(json.dumps(R,ensure_ascii=False))
