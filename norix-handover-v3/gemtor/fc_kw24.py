# Dec 24: Andrew "ok to use keywords that were used as primaries for French Creek, even in H1 and metas"; Zeemal "Update 3 titles".
import json,sys
sys.path.insert(0,'scripts'); from docedit import plan
T7='t.guzxexwuamss'; T9='t.3hzv4hml78pl'; MW='t.77pmzipt0aru'; CS='t.cyzn5qph2zwz'; RS3='t.whk57fisiesk'; MRW='t.r1010nxe39o'; T1='t.0'
MD7='Gemtor TP-7 7-foot confined space tripod for fall arrest, adjustable from 4 ft to 7 ft, with auto-locking legs, a 5,000 lb static test load, and a 310 lb working load. Shop Anchortex.'
MD9='Gemtor TP-9 9-foot confined space rescue tripod for confined space fall protection, adjustable from 57½” to 9 ft, with auto-locking legs and a 310 lb working load. Shop Anchortex.'
MDW='Gemtor MW winch, a confined space winch for raising and lowering materials, with a cable guide and 50 or 100 ft of galvanized or stainless steel cable. Not for personnel. Shop Anchortex.'
MT7='Gemtor TP-7 7-Foot Confined Space Tripod at Anchortex'; MT9='Gemtor TP-9 Confined Space Rescue Tripod at Anchortex'; MTW='Gemtor MW Confined Space Winch for Materials at Anchortex'
ops=[
# TP-7
('R',T7,'H1: Gemtor 7-Foot','Gemtor 7-Foot Aluminum Confined Space Fall Arrest Tripod – TP-7','Gemtor 7-Foot Aluminum Confined Space Tripod for Fall Arrest – TP-7'),
('R',T7,'is a 7-foot aluminum confined space fall arrest tripod','confined space fall arrest tripod that','confined space tripod that'),
('R',T7,'Meta title (58','(58 characters):',f'**({len(MT7)} characters):**'),
('R',T7,'Meta title (58',' Gemtor TP-7 Confined Space Fall Arrest Tripod at Anchortex',' '+MT7),
('R',T7,'Meta description (169','(169 characters):',f'**({len(MD7)} characters):**'),
('R',T7,'Meta description (169',' Gemtor TP-7 confined space fall arrest tripod, a 4 ft to 7 ft aluminum tripod with auto-locking legs, 5,000 lb static test load, and 310 lb working load. Shop Anchortex.',' '+MD7),
('R',T7,'Keywords: Ricky\'s primary "confined space fall arrest tripod"','Ricky\'s primary "confined space fall arrest tripod" is in the H1, the first sentence, an FAQ, the meta title, and the meta description.','"Confined space tripod" (500/mo, the French Creek TP7 primary) is now in the H1, the first sentence, the meta title, and the meta description, as you allowed on Dec 24. Ricky\'s primary "confined space fall arrest tripod" (0/mo, not indexed) stays in an FAQ, and the H1 and meta description say "for fall arrest".'),
('R',T7,'Words avoided on purpose: "confined space tripod" and "7 foot tripod"','"confined space tripod" and "7 foot tripod" (French Creek TP7 and R50-TP7 primaries), "confined space fall protection"','"confined space fall protection"'),
('R',T7,'Words avoided on purpose: "confined space tripod" and "7 foot tripod"','"confined space winch" (French Creek MW primary). "7-foot" is used before "aluminum", never 7\' (your rule).','"confined space winch" (MW tab). "7-foot" always has the hyphen, never 7\' (your rule).'),
# TP-9
('R',T9,'H1: Gemtor 9-Foot','Gemtor 9-Foot Aluminum Tripod for Confined Space Fall Protection – TP-9','Gemtor 9-Foot Confined Space Rescue Tripod for Fall Protection – TP-9'),
('R',T9,'The Gemtor TP-9 is a 9-foot','is a 9-foot aluminum tripod for confined space fall protection, retrieval, and lowering. It gives','is a 9-foot aluminum confined space rescue tripod for confined space fall protection, retrieval, and lowering. It gives'),
('R',T9,'Meta title (62','(62 characters):',f'**({len(MT9)} characters):**'),
('R',T9,'Meta title (62',' Gemtor TP-9 Confined Space Fall Protection Tripod at Anchortex',' '+MT9),
('R',T9,'Meta description (159','(159 characters):',f'**({len(MD9)} characters):**'),
('R',T9,'Meta description (159',' Gemtor TP-9 aluminum tripod for confined space fall protection, adjustable from 57½” to 9 ft, with auto-locking legs and a 310 lb working load. Shop Anchortex.',' '+MD9),
('R',T9,'Keywords: Ricky\'s primary "confined space fall protection"','Ricky\'s primary "confined space fall protection" is in the H1, the first sentence, an FAQ, the meta title, and the meta description.','"Confined space rescue tripod" (the French Creek TP9 primary) is now in the H1, the first sentence, the meta title, and the meta description, as you allowed on Dec 24. Ricky\'s primary "confined space fall protection" stays in the first sentence, an FAQ, and the meta description, and the H1 says "for Fall Protection".'),
('R',T9,'Words avoided on purpose: "confined space rescue tripod"','"confined space rescue tripod" (French Creek TP9 primary), "confined space tripod" (French Creek TP7 primary), and','"confined space tripod" (now on the TP-7 tab, so the two Gemtor tripods do not compete) and'),
# MW
('R',MW,'H1: Gemtor MW Work Winch for','Gemtor MW Work Winch for Raising and Lowering Materials – MW','Gemtor MW Confined Space Winch for Raising and Lowering Materials – MW'),
('R',MW,'The Gemtor MW winch is a work winch','is a work winch for raising and lowering tools, equipment, and other materials into and out of confined spaces.','is a confined space winch for materials. It raises and lowers tools, equipment, and parts into and out of manholes, tanks, and vaults.'),
('R',MW,'Meta title (55','(55 characters):',f'**({len(MTW)} characters):**'),
('R',MW,'Meta title (55',' Gemtor MW Winch - Work Winch for Materials at Anchortex',' '+MTW),
('R',MW,'Meta description (181','(181 characters):',f'**({len(MDW)} characters):**'),
('R',MW,'Meta description (181',' Gemtor MW winch for raising and lowering materials in confined spaces, with a cable guide and 50 or 100 ft of galvanized or stainless steel cable. Not for personnel. Shop Anchortex.',' '+MDW),
('R',MW,'Keywords: Ricky\'s primary "gemtor mw winch"','is in the first sentence, an FAQ, the meta title, and the meta description; the H1 says "Gemtor MW Work Winch".','is in the first sentence, an FAQ, and the meta description. "Confined space winch" (the French Creek MW primary) is now in the H1, the first sentence, the meta title, and the meta description, as you allowed on Dec 24.'),
('R',MW,'Words avoided on purpose: "confined space winch"','"confined space winch" (French Creek MW primary) and "man rated winch" (MRW primary).','"man rated winch" (MRW primary).'),
# other tabs: reasons updated
('R',CS,'Words avoided on purpose: "confined space tripod"','"confined space tripod" (French Creek TP7 primary)','"confined space tripod" (now on the TP-7 tab)'),
('R',RS3,'Words avoided on purpose: "confined space winch"','"confined space winch" (French Creek MW primary)','"confined space winch" (now on the MW tab)'),
('R',MRW,'Words avoided on purpose: "confined space winch"','"confined space winch" (French Creek MW primary)','"confined space winch" (now on the MW tab)'),
('U',CS,'Ask Claude if we can use words on Gemtor','You said yes on Tab 1 (Dec 24), even in H1s and metas. Done on the TP-7, TP-9, and MW tabs; details on Tab 1.'),
('A',T1,'It is ok to use keywords that were used as primaries','Done. Each French Creek primary now goes on one Gemtor page, so the Gemtor pages do not compete with each other: "confined space tripod" on the TP-7, "confined space rescue tripod" on the TP-9, and "confined space winch" on the MW (H1, first sentence, meta title, and meta description). Ricky\'s Gemtor primaries stay on the same pages, in the body and FAQs.'),
]
if __name__=='__main__':
    upd={o[3] for o in ops if o[0]=='U'}
    R=plan(sys.argv[1],[('A',)+o[1:] if o[0]=='U' else o for o in ops])
    for r in R:
        it=r.get('insertText')
        if it and it['text'].startswith(' Answer: ') and it['text'][9:] in upd: it['text']=' Update: '+it['text'][9:]
    for r in R: assert '—' not in json.dumps(r,ensure_ascii=False)
    json.dump(R,open('gemtor/req_fckw24.json','w'),ensure_ascii=False); print(len(R),'requests')
