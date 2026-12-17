# Dec 17 fixes from Andrew's message + Schaefer marks (patches ps.py..ps4.py in place; run once).
# 1 H2 = "Applications"; 2 alt text on new photos; 3 one SKU base per merged product; CFO 36CFO-Y; inch symbol in batch-1 H1/metas;
# Questions tab updated (VK42 discontinued, no black VKWO36, 36CFO-Y added). Checkers no longer require the keyword in a heading.
import re,os
HERE=os.path.dirname(os.path.abspath(__file__))
def patch(fn,pairs,regex=()):
    p=os.path.join(HERE,fn); s=open(p).read()
    for old,new,n in pairs:
        c=s.count(old)
        if n is None: n=c
        assert c==n and c>0, (fn,old[:60],c,n)
        s=s.replace(old,new)
    for pat,new,n in regex:
        s,c=re.subn(pat,new,s)
        assert c==n,(fn,pat,c,n)
    open(p,'w').write(s); print('patched',fn)
H2=(r"\('h3','\[H2\] (?!Frequently|About)[^']*'\)","('h3','[H2] Applications')")
KW=[(', an H2 heading, ',', ',None),('in an H2 heading, ','in ',None),(', the H2 heading, ',', ',None)]
def cnt(fn,pairs):
    s=open(os.path.join(HERE,fn)).read(); return [(o,n,s.count(o) if c is None else c) for o,n,c in pairs if s.count(o)]
NS=' SKUs and prices unchanged.'
# ---- ps.py (batch 1: VK36, VKM36, Master 12) ----
patch('ps.py',cnt('ps.py',KW)+[
 ('Schaefer Versa-Kool 36-Inch Industrial Fan with Ceiling Mount –','Schaefer Versa-Kool 36” Industrial Fan with Ceiling Mount –',1),
 ("mt='Schaefer 36-Inch Industrial Fan - VK36 / VK36-3 at Anchortex'","mt='Schaefer 36” Industrial Fan - VK36 / VK36-3 at Anchortex'",1),
 ("is a Versa-Kool 36-inch industrial fan with a 1/2 HP motor","is a Versa-Kool 36” industrial fan with a 1/2 HP motor",1),
 ('Schaefer Versa-Kool 36-Inch Mobile Drum Fan with OSHA Guards –','Schaefer Versa-Kool 36” Mobile Drum Fan with OSHA Guards –',1),
 ("mt='Schaefer Versa-Kool 36-Inch Drum Fan - VKM36-O at Anchortex'","mt='Schaefer Versa-Kool 36” Drum Fan - VKM36-O at Anchortex'",1),
 ("is a Versa-Kool 36-inch mobile drum fan with OSHA guards","is a Versa-Kool 36” mobile drum fan with OSHA guards",1),
 ('"36 inch drum fan" is in the H2 heading and the meta title (the H1 and the first sentence say "36-inch mobile drum fan")','"36 inch drum fan" is in the meta title, and as "36” mobile drum fan" in the H1 and the meta description (the first sentence says "36-inch mobile drum fan")',1),
 ('(S601552, $609.10, 60 lb) and "VK36-3 - Three Phase, 230/460V" (S601553, $646.40, 59 lb).'+NS,
  '(S601552, $609.10, 60 lb) and "VK36-3 - Three Phase, 230/460V" (S601553, $646.40, 59 lb). Prices unchanged. New SKUs (one SKU for the merged product, as you asked): VK36 S601552-1, VK36-3 S601552-2.',1),
],[H2+(3,)])
# ---- ps2.py (batch 2 + Questions v1 + photo_note) ----
patch('ps2.py',cnt('ps2.py',KW)+[
 ('with no alt text','with short alt text',None),
 ('"36” fan" is also in an H2 heading ("20” to 36” Fan Applications"), the meta title','"36” fan" is also in the meta title',1),
 ('"VK20-3 / White" S601549-1, $593.10.'+NS,'"VK20-3 / White" S601549-1, $593.10. Prices unchanged. New SKUs (one SKU for the merged product, as you asked): VK20 White S601548-1, VK20 Black S601548-2, VK20-3 White S601548-3.',1),
 ('VK24-3 White S601551-1 and Black S601551-2 at $653.90.'+NS,'VK24-3 White S601551-1 and Black S601551-2 at $653.90. Prices unchanged. New SKUs (one SKU for the merged product, as you asked): VK24 White S601550-1, VK24 Black S601550-2, VK24-3 White S601550-3, VK24-3 Black S601550-4.',1),
 ('(S601555-1, $709.30).'+NS,'(S601555-1, $709.30). Prices unchanged. New SKUs (one SKU for the merged product, as you asked): VKC36 S601554-1, VKC36-3 S601554-2.',1),
 ('(S601557, $773.30).'+NS,'(S601557, $773.30). Prices unchanged. New SKUs (one SKU for the merged product, as you asked): VK42 S601556-1, VK42-3 S601556-2.',1),
 ('add the other 6 models as variants, and redirect the 20CFO, 24CFO, and 30CFO URLs. Options: "Size" (20”, 24”, 30”, 36”) and "Color" (White, Black). SKUs and prices unchanged: 20CFO S601570-1 / -B S601570-2 $347.70; 24CFO S601571-1 / -B S601571-2 $408.50; 30CFO S601572-1 / -B S601572-2 $472.50; 36CFO S601573-1 / -B S601573-2 $596.30.',
  'add the other 6 models and the yellow 36CFO-Y (your "Add 36CFO-Y, same price") as variants, and redirect the 20CFO, 24CFO, and 30CFO URLs. Options: "Size" (20”, 24”, 30”, 36”) and "Color" (White, Black, Yellow). Prices unchanged: 20” $347.70, 24” $408.50, 30” $472.50, 36” $596.30 (36CFO-Y the same). New SKUs (one SKU for the merged product, as you asked; old SKU in brackets): 36CFO S601573-1 and 36CFO-B S601573-2 (unchanged), 20CFO S601573-3 (S601570-1), 20CFO-B S601573-4 (S601570-2), 24CFO S601573-5 (S601571-1), 24CFO-B S601573-6 (S601571-2), 30CFO S601573-7 (S601572-1), 30CFO-B S601573-8 (S601572-2), 36CFO-Y S601573-9 (new).',1),
 ("'**36CFO / 36CFO-B – 36”:** White or black, ½ HP, 12,120 CFM'","'**36CFO / 36CFO-B / 36CFO-Y – 36”:** White, black, or yellow, ½ HP, 12,120 CFM'",1),
 ('and a 36 inch fan (36CFO), each in white or black (-B).','and a 36 inch fan (36CFO), each in white or black (-B), and the 36” also in yellow (36CFO-Y).',1),
 ("'Fixes: the 24CFO page links the 24CFO-SWDS-3-Q spec sheet; the 36CFO page has no weight (255 lb) and shows a yellow 36CFO-Y that we do not sell (on the Questions tab).'",
  "'Fixes: the 24CFO page links the 24CFO-SWDS-3-Q spec sheet; the 36CFO page has no weight (255 lb) and shows a yellow 36CFO-Y that we do not sell (on the Questions tab).'",1),
 ("if not((pl['H1'] or pl['first']) and all(pl[x] for x in ['MT','MD','FAQ','heading'])): e.append('KW-PLACEMENT')",
  "if not((pl['H1'] or pl['first']) and all(pl[x] for x in ['MT','MD','FAQ'])): e.append('KW-PLACEMENT')\n        if [t for kk,t in c if kk=='h3' and not re.search('Frequently|About',t)]!=['[H2] Applications']: e.append('H2-NOT-APPLICATIONS')",1),
],[H2+(10,)])
# ---- ps3.py (batch 3 + Questions v2) ----
patch('ps3.py',cnt('ps3.py',KW)+[
 ('with no alt text','with short alt text',None),
 ('SKUs and prices unchanged: TW20W S601574-1 / TW20B S601574-2 $502.40; TW24W S601575-1 / TW24B S601575-2 $547.20; TW30W S601577-1 / TW30B S601577-2 $656.00.',
  'Prices unchanged: 20” $502.40, 24” $547.20, 30” $656.00. New SKUs (one SKU for the merged product, as you asked; old SKU in brackets): TW20W S601574-1 and TW20B S601574-2 (unchanged), TW24W S601574-3 (S601575-1), TW24B S601574-4 (S601575-2), TW30W S601574-5 (S601577-1), TW30B S601574-6 (S601577-2).',1),
 ('(S601581, $947.20).'+NS,'(S601581, $947.20). Prices unchanged. New SKUs (one SKU for the merged product, as you asked): 363P12DD S601580-1, 363P12DD-3 S601580-2.',1),
 ('(S700196, $2,141.30).'+NS,'(S700196, $2,141.30). Prices unchanged. New SKUs (one SKU for the merged product, as you asked): 24CFO-SWDS S700195-1, 24CFO-SWDS-3-Q S700195-2.',1),
 ('(S700198, $2,456.50).'+NS,'(S700198, $2,456.50). Prices unchanged. New SKUs (one SKU for the merged product, as you asked): 30CFO-SWDS-Q S700197-1, 30CFO-SWDS-3-Q S700197-2.',1),
 ('(S700201-01, $818.70).'+NS,'(S700201-01, $818.70). Prices unchanged. New SKUs (one SKU for the merged product, as you asked; the 12” page already uses -01): MB-P1210-DC25 S700201-01 (unchanged), MB-P0813-DC25 S700201-02.',1),
 # Questions tab
 ("I keep it here and update it with each batch (last update: batch 3, Dec 17).","I keep it here and update it with each batch (last update: Dec 17, after your Schaefer comments).",1),
 ("not in Pinnacle\\'s current product list (the Excel file with weights and photos): VK42-3, 36DF, 36DF-3,","not in Pinnacle\\'s current product list (the Excel file with weights and photos): 36DF, 36DF-3,",1),
 ("We have a live page for each except the VKM36 / VKM36-B.'","We have a live page for each except the VKM36 / VKM36-B. The 36DF and Twister pedestal tabs are written and ready in case they are still sold.'",1),
 (" ('n1','VK42 / VK42-3: there is no current Schaefer spec sheet or web page for these two models, so the VK42 tab uses the 2022 catalog and Pinnacle\\'s product list.'),\n","",1),
 (" ('n1','36CFO-Y (yellow): the 36CFO page shows a yellow fan in its photos and subtitle, but there is no yellow variant.'),\n","",1),
 (" ('n1','VKWO36-B (black): the VKWO36 subtitle names a black model, but the page sells only the white VKWO36.'),\n","",1),
 (" ('b1','Master 12” photo: found in Pinnacle\\'s photo library (1000×1000)'),\n",
  " ('b1','VK42 / VK42-3: discontinued (you redirected both pages to the collection)'),\n ('b1','VKWO36-B (black): there is no black model (you)'),\n ('b1','36CFO-Y (yellow): added to the CFO page at the same price (you)'),\n ('b1','Master 12” photo: found in Pinnacle\\'s photo library (1000×1000)'),\n",1),
 ("if not((pl['H1'] or pl['first']) and all(pl[x] for x in ['MT','MD','FAQ','heading'])): e.append('KW-PLACEMENT')",
  "if not((pl['H1'] or pl['first']) and all(pl[x] for x in ['MT','MD','FAQ'])): e.append('KW-PLACEMENT')\n        if [t for kk,t in c if kk=='h3' and not re.search('Frequently|About',t)]!=['[H2] Applications']: e.append('H2-NOT-APPLICATIONS')",1),
],[H2+(11,)])
# ---- ps4.py (batch 4) ----
patch('ps4.py',cnt('ps4.py',KW)+[
 ('with no alt text','with short alt text',None),
 ('(S601561, $622.90).'+NS,'(S601561, $622.90). Prices unchanged. New SKUs (one SKU for the merged product, as you asked): 36DF S601560-1, 36DF-3 S601560-2.',1),
 ('SKUs and prices unchanged: TW20W-PRB S700206 / TW20B-PRB S700207 $706.50; TW24W-PRB S700208-1 / TW24B-PRB S700208-2 $728.50; TW30W-PRB S700209-2 / TW30B-PRB S700209-1 $855.50.',
  'Prices unchanged: 20” $706.50, 24” $728.50, 30” $855.50. New SKUs (one SKU for the merged product, as you asked; old SKU in brackets): TW20W-PRB S700206-1 (S700206), TW20B-PRB S700206-2 (S700207), TW24W-PRB S700206-3 (S700208-1), TW24B-PRB S700206-4 (S700208-2), TW30W-PRB S700206-5 (S700209-2), TW30B-PRB S700206-6 (S700209-1).',1),
],[H2+(2,)])
