# MailScreen Suspicious Mail Isolation System (Dec 3, 2026): ANC + ADS tabs for Andrew's doc 1p9DavLalChhpGWTJdWkZtnb9OmhN_O8GuYypEH-4fJQ.
# Sources: our live pages (research/anc.json, ads.json: same body on both), Square One page (research/sq.txt, wc.json: use text only, no specs),
# Whitaker Brothers dealer page (research/whitaker.txt: spec list = our page; gloves "non-allergenic" vs "natural latex").
# Run `python3 -I pm.py` for checks; `python3 -I pm.py <ancTabId> <adsTabId>` writes req_anc.json / req_ads.json.
import json,re,sys
exec(open('../scripts/doc-builder/build3.py').read())
H='mailscreen-suspicious-mail-isolation-system'
ANC_URL='https://www.anchortex.com/products/'+H
ADS_URL='https://www.americandetentionsupplies.com/products/'+H
SRC='https://www.squareonebiz.com/product/mailscreen-contaminated-mail-isolation-system/'
WB='https://www.whitakerbrothers.com/products/squareone-mailscreen-suspicious-mail-isolation-system'
AC='https://www.anchortex.com/collections/'
TRACE=f"[Explosives and Narcotics Trace Detection Equipment]({AC}security-explosives-detection-and-narcotics-detection-equipment)"
XRAY=f"[X-Ray Security Scanners]({AC}security-x-ray-scanners-and-package-screening-systems)"
ADS_COLL="[Contraband Security Equipment for Prisons and Detention Centers](https://www.americandetentionsupplies.com/collections/security-equipment)"
H1='MailScreen Suspicious Mail Isolation System'
CUR_H1='MAILSCREEN Suspicious Mail Isolation System'
CUR_SUB='Mailscreen Mail Safety Device - Contaminated Mail Containment System'
CUR_MD='Government and GSA pricing on MAILSCREEN Suspicious Mail Isolation System and other top brands of security screening equipment.'
KW=('**Keywords:** there is no keyword sheet for this product. I used the terms that dealers and mail-safety guides use: suspicious mail, '
    'mail isolation, contaminated mail containment, glove box, mailroom, and X-ray.')
MODELS=['**MailScreen Suspicious Mail Isolation System:** Delivery within the continental United States (CONUS) included']

ANC=dict(site='ANC', tab='MailScreen P800290 - Anchortex (ANC)', url=ANC_URL,
 sub='Airtight Clear Acrylic Glove Box for Containing Suspicious Letters and Packages in the Mailroom',
 intro=['The **MailScreen Suspicious Mail Isolation System** is an airtight, clear acrylic glove box for isolating suspicious letters and packages. Staff place the item inside, seal the lid, and handle it through built-in gloves, so it can be examined and moved to a testing facility without exposing the people and the air around it.',
  'Each box is hand built from ½” cast acrylic with airtight, solvent-bonded joints, and the ¾” lid seals on an O-ring under eight clamps. MailScreen was developed in cooperation with law enforcement as the updated replacement for the Powdersafe contaminated mail containment boxes.'],
 bullets=['**Material:** Custom fabricated from ½” cast acrylic, which keeps the walls rigid so they do not bow or flex',
  '**Construction:** Hand built, with joints bonded and sealed with plastic solvent for an airtight box and no molded corners that can crack',
  '**Lid:** ¾” thick, with an O-ring seal held tight by 8 evenly placed clamps; a frame inside the box supports the O-ring',
  '**Gloves:** Built-in pair of thick handling gloves, so the item can be handled without opening the box',
  '**Visibility:** Clear on all four sides, the top, and the bottom, so the contents can be seen from every angle',
  '**Interior Dimensions:** 24”L×18”W×13½”H',
  '**Weight:** 52 lbs',
  '**Transport:** Stays sealed while it is carried to a secure location or testing facility',
  '**X-Ray Screening:** Sized to pass through X-ray inspection machines, so the item can be screened without opening the box',
  '**Evidence:** Keeps the item and any residue contained, so evidence can be preserved for investigators',
  '**Replaces:** Powdersafe PS 400-2AR Contaminated Mail Containment System with Transport Case and Powdersafe PS Lite Contaminated Mail Containment System'],
 apps=[('h3','[H2] Applications'),
  ('p','The MailScreen suits any organization that receives incoming mail and wants a planned, safe way to deal with a suspicious letter or package.'),
  ('p','Typical applications include:'),
  ('b1','Mailrooms in government and law enforcement facilities'),
  ('b1','Corporate offices, banks, and other financial institutions'),
  ('b1','Hospitals and healthcare organizations'),
  ('b1','Campuses and utilities'),
  ('b1','First responders moving suspicious mail to a testing facility'),
  ('p',f"Explore Anchortex's {TRACE} and {XRAY} collections for more mail and package screening equipment.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**How is a suspicious mail isolation system used?**'),
  ('p','Place the suspicious letter or package in the box, close the lid, and fasten the clamps. Trained staff can then turn and inspect the item through the built-in gloves, and the sealed box can be moved to a secure location for first responders. Follow your mail-security plan and contact the authorities.'),
  ('p','**Can the MailScreen go through an X-ray scanner?**'),
  ('p','Yes. The box is sized to pass through X-ray inspection machines, so the item can be screened without opening the box. Check that the scanner opening is larger than the box.'),
  ('p','**Does the MailScreen test for powders, drugs, or explosives?**'),
  ('p','No. The MailScreen isolates and contains the item. Testing is done separately, with trace detection equipment or at a testing facility.')],
 about=[('h3','[H2] About MailScreen'),
  ('p','MailScreen is the updated replacement for the Powdersafe Contaminated Mail Containment System. Law enforcement, government facilities, and first responders use it to isolate suspicious mail and move it safely for testing.')],
 mt='MailScreen Suspicious Mail Isolation Glove Box at Anchortex',
 md='MailScreen Suspicious Mail Isolation System is an airtight, clear acrylic glove box for containing suspicious letters and packages in the mailroom. Shop Anchortex.')

ADS=dict(site='ADS', tab='MailScreen P800290 - American Detention (ADS)', url=ADS_URL,
 sub='Sealed Clear Acrylic Containment Box with Built-In Gloves for Suspicious Mail in Jail and Prison Mailrooms',
 intro=['The **MailScreen Suspicious Mail Isolation System** gives mailroom staff in correctional facilities a sealed place to put a suspicious letter or package. Once the lid is clamped shut, the item can be looked at, handled through built-in gloves, and carried to a secure area without opening the box.',
  'The box is made by hand from ½” clear cast acrylic, with airtight, solvent-bonded joints and a ¾” lid that seals on an O-ring under eight clamps. It was developed in cooperation with law enforcement and replaces the earlier Powdersafe containment boxes.'],
 bullets=['**Acrylic Walls:** ½” cast acrylic, rigid enough that the walls do not bow or flex',
  '**Airtight Box:** Hand built, with sealed, solvent-bonded joints instead of molded corners',
  '**Sealed Lid:** ¾” lid with an O-ring seal, 8 evenly placed clamps, and a frame inside the box that supports the O-ring',
  '**Handling Gloves:** A built-in pair of thick gloves for turning and inspecting the item inside the box',
  '**Clear View:** The contents can be seen through all four sides, the top, and the bottom',
  '**Inside Size:** 24”L×18”W×13½”H',
  '**Weight:** 52 lbs',
  '**Moving the Box:** Stays sealed when it is carried out of the mailroom to a secure area or testing facility',
  '**X-Ray:** Can go through X-ray inspection machines with the item still sealed inside',
  '**Evidence:** Helps preserve the item for investigators',
  '**Replaces:** Powdersafe PS 400-2AR and Powdersafe PS Lite contaminated mail containment boxes'],
 apps=[('h3','[H2] Applications'),
  ('p','The MailScreen is made for facilities that screen incoming mail and need a safe, planned response when a letter or package looks suspicious.'),
  ('p','Typical applications include:'),
  ('b1','Mailrooms in jails, prisons, and detention centers'),
  ('b1','Law enforcement agencies and other government facilities'),
  ('b1','Emergency teams that take a sealed item to a secure area or lab'),
  ('p',f"Explore our {ADS_COLL} collection at American Detention Supplies.")],
 faq=[('h3','[H2] Frequently Asked Questions'),
  ('p','**What should mailroom staff do with a suspicious letter?**'),
  ('p','Put it in the MailScreen, close the lid, and fasten all of the clamps. Staff can look at it and turn it through the gloves with the lid still shut, then carry the closed box to a secure area while your facility follows its mail-security procedures.'),
  ('p','**Can the item be X-rayed without opening the box?**'),
  ('p','Yes. The box goes through X-ray inspection machines with the item still sealed inside. Make sure your scanner opening is bigger than the box first.'),
  ('p','**Does the MailScreen detect drugs or powders?**'),
  ('p','No. It only keeps the item sealed off from staff. To find out what a substance is, use a trace detector or send the sealed box to a lab.')],
 about=[('h3','[H2] About MailScreen'),
  ('p','MailScreen is the current version of the earlier Powdersafe mail containment boxes. It is used by police, government agencies, and emergency teams that need to keep suspicious mail sealed until it can be tested.')],
 mt='MailScreen Suspicious Mail Isolation System for Mailrooms',
 md='MailScreen Suspicious Mail Isolation System is a sealed, clear acrylic glove box for isolating suspicious letters and packages in jail and prison mailrooms. Shop American Detention Supplies.')

COMMON_NOTES=[
 'SKU: your note says P800260, but both live pages use P800290 (ADS-P800290 on ADS). Which is right? I did not change anything.',
 'Duplicate content: the current ANC and ADS descriptions are word for word the same, and the Whitaker Brothers dealer page has the same text. The new ANC and ADS copies are written separately, so each page is unique.',
 f'Sources: the Square One page ({SRC}) has no specs, only general text about use and who buys it. The specs come from our current page and match the Whitaker Brothers listing for the same product ({WB}): ½” cast acrylic, 24”×18”×13½”, 52 lbs, ¾” lid, O-ring, 8 clamps.',
 'Gloves: our page and the Whitaker text say "natural latex, extra-thick", but the Whitaker spec list says "non-allergenic gloves." Latex can cause allergies, so these disagree. I left the glove material out. Which is right?',
 'Size: our page gives 24”×18”×13½” as the interior size; Whitaker lists the same numbers as "Dimensions." The outside size is not published, and buyers need it to check the box fits their X-ray scanner. Do you know it?',
 'Weight: the variant is set to 255 lbs (placeholder). The box weighs 52 lbs. Should the shipping weight be 52 lbs, or more with packing?',
 'Price: $5,180 (compare-at $6,475) on both sites. Whitaker Brothers lists it at $4,200 (compare-at $5,999). No change made.',
 'Current meta description says "Government and GSA pricing." Is that still true? If so, should it go in the description?',
 'Vendor: the Shopify vendor is "Powdersafe" and the tags say Powdersafe, but the product is now sold as MailScreen through Square One. Should the vendor change?',
 'Images: the 2 current images are small (about 378×283 and 261×185) and show the older Powdersafe box with side handles. Square One has a 1448×1086 photo of the current MailScreen (8 clamps, round glove ports). Add it as image 1?',
 'Left out: Square One offers training, installation, and ongoing support (their service, not ours), and the old claims "Letter mail threats are on the rise" and the anthrax example. Kept: "developed in cooperation with law enforcement."',
 'H1: there is no manufacturer model number, so the H1 has no model at the end. "MAILSCREEN" is written "MailScreen", as Square One writes it.',
 'The variant name "Delivery within CONUS included" is kept; I added it under Available Models and Options.']

def content(d):
    other = ADS_URL if d['site']=='ANC' else ANC_URL
    p=[('h1',f"{H1} ({'Anchortex' if d['site']=='ANC' else 'American Detention Supplies'})"),
       ('p',f"**Product URL:** [{d['url']}]({d['url']})"),
       ('p',f"**Same product on {'ADS' if d['site']=='ANC' else 'ANC'}:** [{other}]({other})"),
       ('p',f"**Source (Square One):** [{SRC}]({SRC})"),
       ('p',f"**Dealer listing used to confirm specs:** [{WB}]({WB})"),
       ('p',KW),
       ('h2','Recommended H1 and Subtitle'),('p',f"**H1:** {H1}"),('p',f"**Current H1:** {CUR_H1}"),
       ('p',f"**Subtitle:** {d['sub']}"),('p',f"**Current subtitle:** {CUR_SUB}"),
       ('h2','Revised Product Description'),('p','Headings marked [H2] should be set as H2 on the page.')]
    p+=[('p',x) for x in d['intro']]+[('b1',x) for x in d['bullets']]
    p.append(('p','**Available Models and Options**')); p+=[('b1',x) for x in MODELS]
    p+=d['apps']+d['faq']+d['about']
    p+=[('h2','Meta Title and Description'),('p',f"**Meta title ({len(d['mt'])} characters):** {d['mt']}"),('p',f"**Current meta title:** {CUR_H1}"),
        ('p',f"**Meta description ({len(d['md'])} characters):** {d['md']}"),('p',f"**Current meta description ({len(CUR_MD)} characters):** {CUR_MD}")]
    notes=list(COMMON_NOTES)
    if d['site']=='ADS':
        notes.insert(2,'ADS copy: written for jail, prison, and detention center mailrooms, with the ADS collection link. The meta title has no site name, because the ADS theme adds "American Detention Supplies" to page titles.')
    p.append(('h2','Notes and Questions')); p+=[('n1',x) for x in notes]
    return p

if __name__=='__main__':
    ids=sys.argv[1:]
    for d,tid,name in ((ANC,ids[0] if ids else 't',"anc"),(ADS,ids[1] if ids else 't',"ads")):
        c=content(d); s=json.dumps(c,ensure_ascii=False); e=[]
        if '—' in s: e.append('EMDASH')
        if '–' in s: e.append('ENDASH')
        if not(50<=len(d['mt'])<=65): e.append('MT %d'%len(d['mt']))
        if not(140<=len(d['md'])<=195): e.append('MD %d'%len(d['md']))
        if len(d['tab'])>50: e.append('TAB %d'%len(d['tab']))
        for k,t in c:
            if '  ' in t: e.append('DBLSPACE:'+t[:40])
            if re.search(r'\d"',t) and not t.startswith('**Current'): e.append('STRAIGHTQ:'+t[:50])
        print(d['tab'],'| mt',len(d['mt']),'md',len(d['md']),'| paras',len(c),e or 'ok')
        if ids:
            R,txt=build(tid,c); json.dump(R,open(f'req_{name}.json','w'),ensure_ascii=False); print('  req',name,tid,len(R))
    # uniqueness: shared 8-word runs between ANC and ADS copy
    def w(d): return re.sub(r'\*\*|\[|\]\([^)]*\)','',' '.join(d['intro']+d['bullets']+[t for k,t in d['apps']+d['faq']+d['about']])).lower().split()
    a,b=w(ANC),w(ADS); A={' '.join(a[i:i+8]) for i in range(len(a)-7)}; B={' '.join(b[i:i+8]) for i in range(len(b)-7)}
    print('shared 8-word runs ANC/ADS:',len(A&B)); [print('  ',x) for x in sorted(A&B)]
