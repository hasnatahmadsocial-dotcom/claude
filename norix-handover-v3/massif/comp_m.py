# Massif competitor research + question list (Dec 23, Andrew: "Please also do competitor research like you did for the past few brands").
# Usage: python3 -I comp_m.py            -> checks
#        python3 -I comp_m.py build <i> <tabId>  -> req_c<i>.json  (0 = Competitor Research, 1 = Questions)
import json, re, sys
sys.path.insert(0, '/home/user/claude/norix-handover-v3/scripts/doc-builder')
from build3 import build

MAS = 'https://www.massif.com'
V2 = MAS + '/product/2-piece-flight-suit-pant-v2-military-fr/'
V3 = MAS + '/product/2-piece-flight-suit-pant-v3-military-fr/'
WF = MAS + '/product/2-piece-flight-suit-pant-v2-military-womens-fit-fr/'
APPR = MAS + '/military-approvals/'
HCC = 'https://hcctac.com/products/2-piece-flight-suit-pant-v2-military-fr'
HCCW = 'https://hcctac.com/products/2-piece-flight-suit-pant-v2-military-womens-fit-fr'
BOT = 'https://botach.com/massif-2-piece-flight-suit-military-ocp-pant-fr/'
SUP = 'https://catalog.supplycore.com/catalog/apparel/fr-apparel/cool-knit-t-shirt-2/'

COMP = [
 ('h1', 'Massif Competitor Research'),
 ('p', 'You asked for competitor research and asked several questions on the flight pant tab. I checked Massif’s own site, the retailers that sell Massif online, and the brands that show up for the general search terms. Sections 3 to 5 answer your questions about approvals and V2 vs V3.'),
 ('h2', '1. Who Sells Massif Online'),
 ('b1', f'[Massif]({MAS}) sells direct at MSRP: flight pant $422.54, Cool Knit T-Shirt $95.83. It has separate pages for the V2 pant (OCP), the V3 pant (Sage Green, NAVAIR Tan), and the women’s fit, plus older versions on clearance.'),
 ('b1', f'[HCC Tactical]({HCC}) has more than 70 Massif products, at MSRP (flight pant $422.54, Cool Knit T-Shirt $95.83). One men’s flight pant page with all 3 colors (63 variants), and separate women’s fit pages for the pant and the Cool Knit T-Shirt.'),
 ('b1', f'[Botach]({BOT}) has one page per color for the men’s flight pant (OCP, Sage Green, NAVAIR Tan). Sage Green and NAVAIR Tan are $402.41; OCP is “price on request”. I found no women’s fit pages. It has a line for agency, GSA, and bulk quotes.'),
 ('b1', f'[SupplyCore]({SUP}) is a government supply catalog with no prices (you send an inquiry). Its Cool Knit T-Shirt page covers men’s and women’s fit on one page (“Men’s: MSRT00009 / Women’s: MSRT00055”).'),
 ('b1', 'Offbase has only clearance stock (an older pant in commercial MultiCam for $29.95). Tactical Gear has Massif Cool Knit and combat shirt pages, but its site blocks automated reading, so I could not check its prices or text.'),
 ('p', 'Our prices are the lowest I found: flight pant $388.70 (Massif and HCC Tactical $422.54, Botach $402.41) and Cool Knit T-Shirt $88.20 (Massif and HCC Tactical $95.83).'),
 ('h2', '2. What Competitor Pages Do'),
 ('b1', 'Every retailer uses Massif’s text word for word: Botach uses Massif’s current text, and HCC Tactical uses Massif’s older text. Our current pages do the same. A new opening and Applications section will make our pages different from all of them.'),
 ('b1', 'No retailer page has an FAQ or an Applications section. Our samples have both.'),
 ('b1', 'OCP: HCC Tactical adds a long note that the pattern is controlled by the U.S. Army and that OCP items ship only to verified active duty U.S. military personnel with a military email address. Massif says “OCP is restricted to Military customers” and asks military customers to log in with a military email address.'),
 ('b1', 'Women’s fit: Massif and HCC Tactical sell it on separate pages, Botach does not sell it, and SupplyCore lists both fits on one page. Our plan (one page with a Fit option) gives one stronger page instead of two pages with the same text.'),
 ('b1', 'Variant setup: HCC Tactical uses Color, Size, and Length for the pant (63 variants). Massif uses Color, Length, and Size.'),
 ('h2', '3. How Massif and Competitors List Approvals'),
 ('b1', f'Massif product pages: a separate “Specs + Approvals” tab with one approval per line (ASTM, AFSOC, NAVAIR SOASI, U.S. Coast Guard, CBP AMO).'),
 ('b1', f'Massif [approvals page]({APPR}): grouped by branch (Army, Air Force, Navy and Marine Corps, Coast Guard, Federal Agencies), with the approved products listed under each.'),
 ('b1', 'Botach: copies Massif’s “Specs + Approvals” list, one approval per line.'),
 ('b1', 'HCC Tactical: short approval bullets mixed into the feature list (“Approved by NAVAIR”, “Authorized by the United States Coast Guard”, “USAF Authorized Safe-To-Fly”).'),
 ('b1', 'My suggestion: one approval per bullet, the way Massif does it, instead of one long “Approvals:” line. It is easier to read and keeps Massif’s wording.'),
 ('b1', 'Women’s fit: Massif’s approvals page lists NAVAIR SOASI and U.S. Coast Guard approval for the 2-Piece Flight Suit Jacket and Pant, NAVAIR version, “men’s and women’s”, so those 2 cover the women’s fit. For the Air Force, the women’s 2-piece flight suit has interim Safe-to-Fly. AFSOC and CBP AMO do not say which fit, so they are on the question list (next tab).'),
 ('h2', '4. Flight Pant V2 vs V3'),
 ('b1', 'You are right. Your price list gives both the same garment name (“2-Piece Flight Suit Pant - Military”) and the same MSRP ($443.67). M304760 = MPNT00069O, V2, OCP. M304759 = MPNT00069, V3, Sage Green and NAVAIR Tan.'),
 ('b1', f'Massif’s [V2]({V2}) and [V3]({V3}) pages have the same description, price ($422.54), size chart, and approvals. The only difference: the V3 features list leaves out 2 bullets, “Bias-cut gusset for maximum range of motion” and “Articulated knees”. Massif’s tech sheet does not mention versions, so I can’t tell if V3 dropped these features or if the page just leaves them out. It is on the question list.'),
 ('b1', 'Massif is clearing out V2 pants in NAVAIR Tan and Sage Green ($200, was $422.54), so V3 looks like the newer version of the Sage Green and NAVAIR Tan pant.'),
 ('b1', f'Competitors: Botach does not mention versions (one page per color, all with the V2 features list). HCC Tactical sells one men’s page named V3 with OCP, Sage Green, and NAVAIR Tan together; its OCP SKUs end in “OCPV3”, while your price list has “OCPV2”. Its [women’s page]({HCCW}) is also named V3, but its SKUs end in V2.'),
 ('b1', f'Women’s fit: all 3 colors are V2 on your price list (MPNT00084), and Massif has one [women’s fit page]({WF}) for all 3.'),
 ('h2', '5. Can We Merge V2 and V3?'),
 ('b1', 'Yes, I think it is simple. It is the same pant at the same price, and HCC Tactical already sells it as one page.'),
 ('b1', 'One page with options Fit (Men’s, Women’s), Color (OCP, Sage Green, NAVAIR Tan), and Size (XS-3XL in Short, Regular, Long): 126 variants (6 fit and color pairs × 21 sizes). Shopify allows up to 2,048 variants and 3 options per product.'),
 ('b1', 'Page and URL: keep one page and redirect the other. Both handles include the version (v2, v3). I suggest keeping the V2 page (M304760, where the women’s variants go) with a new handle without the version, for example massif-2-piece-flight-suit-pant-military-fr, and redirecting both old URLs to it. Keeping the V2 URL as it is also works.'),
 ('b1', 'Description: no V2 or V3 in the H1. The part numbers go in the sizes and colors bullets by fit, with the version, for example “Men’s fit colors: OCP (MPNT00069O, V2); Sage Green and NAVAIR Tan (MPNT00069, V3)”. I would leave out the bias-cut gusset and articulated knees bullets until Massif confirms they are on V3 too.'),
 ('h2', '6. Search Results for General Terms'),
 ('b1', 'Flight pants (“FR flight pants military”): Massif’s own pages, Propper A2CU OCP flight suit trousers (Galls and Tactical Gear, about $310), and the DRIFIRE Fortrex NAVAIR flight suit pant (OpticsPlanet).'),
 ('b1', 'Base layers (“FR base layer t-shirt”): Massif, DRIFIRE, Ariat, Bulwark, and National Safety Apparel. Ariat and Bulwark are industrial workwear (arc flash, NFPA 70E), not military.'),
 ('b1', 'We sell Propper and DRIFIRE too (they are in the same 3 type collections as Massif), so the collection links in the Applications sections keep buyers on our site whichever brand they choose.'),
 ('b1', 'Because buyers see a mix of brands for the general terms, the H1s and metas lead with the brand and product name plus the plain term (FR flight suit pant, FR T-shirt base layer), as in the samples.'),
 ('h2', '7. What I Suggest'),
 ('n1', 'Merge the V2 and V3 flight pants into one page with men’s and women’s fit (section 5).'),
 ('n1', 'Group sizes and colors by fit, as you showed (Men’s fit: sizes, colors; Women’s fit: sizes, colors), so it is clear that sizing is not unisex.'),
 ('n1', 'One approval per bullet. Approvals cover the whole product for now (your note), with the open points on the Massif question list.'),
 ('n1', 'Keep the new opening, Applications, and FAQ: no competitor has them, and all competitor text is Massif’s.'),
 ('n1', 'Variants first, as you asked, so you can export and update your price file. Your price list notes cover 12 products: flight pant M304760 (women’s OCP, Sage Green, NAVAIR Tan), NAVAIR flight suit jacket M304756 (women’s Sage Green, NAVAIR Tan), Military flight suit jacket M304755 (women’s OCP), Elements Jacket CWAS M304713 and Elements Pant CWAS M304714 (men’s Tan, women’s Sage Green and OCP), Advanced Quarter Zip Combat Shirt M304742 (women’s Sage Green, OCP), and women’s fit for Cool Knit T-Shirt, Cool Knit Crew, Cool Knit Bottom, HotJohns Crew, Flamestretch Pullover, and Flamestretch Pant. The flight pant waits for your merge decision.'),
]

QUEST = [
 ('h1', 'Questions and Missing Information'),
 ('p', 'Questions to verify with Massif, and open points for you. I will move items to “Answered” as answers come in.'),
 ('h2', 'Questions for Massif'),
 ('n1', 'Flight pant V3 (MPNT00069, Sage Green and NAVAIR Tan): does it still have the bias-cut gusset and articulated knees? The V2 page lists them; the V3 page does not.'),
 ('n1', 'Flight pant OCP: is the current OCP pant V2 or V3? The 2027 price list has MPNT00069O-OCPV2; HCC Tactical sells OCP with SKUs ending in OCPV3.'),
 ('n1', 'Women’s flight pant (MPNT00084): do the AFSOC and CBP AMO approvals cover the women’s fit? Massif’s approvals page says NAVAIR SOASI and U.S. Coast Guard cover men’s and women’s, and gives the women’s 2-piece flight suit interim Safe-to-Fly.'),
 ('n1', 'Women’s Cool Knit T-Shirt (MSRT00055): which approvals apply? The women’s page shows only Safe-to-Fly, and the approvals page names the women’s Cool Knit only for the DEA.'),
 ('n1', 'Women’s Advanced Quarter Zip Combat Shirt (MCMS00038): which approvals apply? The women’s page lists none and says “NAVAIR TAN is approved by NAVAIR”, but the women’s fit comes only in OCP and Sage Green.'),
 ('n1', 'Women’s Elements Jacket CWAS (MJKT00094): is it NAVAIR approved like the men’s? Is the fabric Kevlar and Nomex (women’s web page) or Nomex only (women’s tech sheet)?'),
 ('n1', 'Women’s Flamestretch Pullover (MSRT00058): do the USAF letter, NAVAIR, and U.S. Coast Guard approvals cover it? The women’s page lists only Army, Safe-to-Fly, and AMD.'),
 ('h2', 'Open Points for You'),
 ('n1', 'Merge: the re-done flight pant tabs merge V2 and V3, as you prefer. Keep the V2 page with a new handle (massif-2-piece-flight-suit-pant-military-fr), or keep the V2 URL as it is?'),
 ('n1', 'SKUs on the merged page: M304760 on every variant, or keep M304759 on the men’s Sage Green and NAVAIR Tan variants?'),
 ('n1', 'Partial or full rewrite (you said you will decide later). The 4 new samples are partial rewrites, my recommendation.'),
 ('n1', 'Approvals: the re-done and new tabs use the original one-per-line bullets (you liked them but were holding off). OK?'),
 ('n1', 'Variant color names: plain names (OCP, Sage Green, NAVAIR Tan) instead of “OCP (MPNT00069O-OCPV2)” or “OCP [restricted to US military]”, with the part numbers in the description?'),
 ('n1', 'Sizes: XS, S, M… without “Regular” on one-length products (Cool Knit, combat shirt, Flamestretch)?'),
 ('n1', 'Collections: flight pants to Shirts and Pants; combat shirt Shirts and Pants only (it is also in Base Layer); Elements jackets Outerwear only; gloves added to Outerwear?'),
 ('n1', 'Photos: add Massif’s women’s fit and new color photos (500×500 or larger, short alt text) when the variants are added?'),
 ('h2', 'Answered'),
 ('b1', 'Approvals: assume they cover men’s and women’s for now (you, Dec 23).'),
 ('b1', 'Keywords: no keyword research from Ricky for Massif (you, Dec 23).'),
 ('b1', 'Prices: you will import the new prices after the new variants are added (you, Dec 23).'),
 ('b1', 'V2 vs V3: the same pant; merge preferred if not too complicated (you, Dec 23). It is simple (Competitor Research tab, sections 4 and 5).'),
 ('b1', 'OCP wording: “The U.S. Military restricts the OCP pattern to active duty U.S. military personnel.” (you, Dec 23), used on every OCP product.'),
]

PAGES = [('Competitor Research', COMP), ('Questions and Missing Information', QUEST)]

def plain(s): return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s).replace('**', '')
def checks():
    iss = []
    for name, items in PAGES:
        if len(name) > 50: iss.append(f'tab name long {name}')
        for k, md in items:
            t = plain(md)
            if '\u2014' in t: iss.append(f'em dash: {t[:50]}')
            if '\u2013' in t: iss.append(f'en dash: {t[:50]}')
            if '  ' in t: iss.append(f'double space: {t[:50]}')
            if "'" in t: iss.append(f'straight apostrophe: {t[:50]}')
            if re.search(r'\d\'', t): iss.append('feet mark')
            for u in re.findall(r'\]\(([^)]+)\)', md):
                if 'anchortex.com' in u and not re.search(r'/collections/|/pages/gsa-contract', u): iss.append(f'anchortex link {u}')
    words = sum(len(plain(md).split()) for _, md in COMP)
    print('Competitor words', words, '| Questions words', sum(len(plain(md).split()) for _, md in QUEST))
    print('ISSUES', len(iss)); [print(' ', x) for x in iss]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'build':
        i = int(sys.argv[2]); tab = sys.argv[3]
        R, text = build(tab, PAGES[i][1])
        json.dump(R, open(f'req_c{i}.json', 'w'))
        print(len(R), 'requests', len(text), 'chars')
    else:
        checks()
