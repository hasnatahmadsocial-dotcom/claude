# Final ADS Cortech update (Andrew Dec 7): BH bullet + summary-tab answers.
# usage (from norix-handover-v3): python3 -I ads/cortech/final/make_final.py [--write]
# Reads ads/html/pre-final/CT-*.html (copied once from ads/html), writes ads/html/CT-*.html with --write.
import json, os, shutil, sys, re

BH = '<li>Behavioral healthcare facilities, including psychiatric hospitals and residential treatment centers</li>'
MH = '<li>Mental health and suicide watch areas</li>'

# Pages that get the BH bullet: Cortech lists them for behavioral health (BH catalog 2025 + cortechusa.com/behavioral-health-catalog/).
BH_YES = ['CT-86484', 'CT-96484', 'CT-106484', 'CT-116484', 'CT-146484', 'CT-6484', 'CT-7484', 'CT-136484',
          'CT-StructuredSeating', 'CT-270', 'CT-272', 'CT-274',
          'CT-66749', 'CT-66750', 'CT-XSERIES-XBASE', 'CT-STEEL-LEG', 'CT-668', 'CT-670S', 'CT-484', 'CT-126484', 'CT-276',
          'CT-100', 'CT-101', 'CT-7602', 'CT-7201', 'CT-7111', 'CT-7614', 'CT-7600', 'CT-7300', 'CT-7603', 'CT-7607',
          'CT-7610', 'CT-7901',
          'CT-COBRA', 'CT-710', 'CT-KANGAROO', 'CT-KANGAROO-LID',
          'CT-HM', 'CT-VM', 'CT-TP', 'CT-CG']
REPLACE_MH = ['CT-HM', 'CT-VM', 'CT-TP', 'CT-CG']   # Zeemal: replace "Mental health and suicide watch areas" with the BH line
# Andrew excluded: Master/Barracuda boxes + lids, EZ Bunk. Strategy doc: not manufacturer-supported -> Anchor x4, 7701, food service x13.

# Old claims ANC does not have (Andrew "Yes" to removing them). Each old string must occur exactly once.
EDITS = {
    'CT-100': [('<li>Noise Generation Test RAL-AN23-010 conclude half as many decibels produced in comparison to steel<br>\n</li>\n', ''),
               ('<li>Lifetime warranty against manufacturing defects<br>\n</li>\n<li>Patent Pending</li>', '<li>Lifetime warranty against manufacturing defects<br>\n</li>')],
    'CT-101': [('<li>Noise Generation Test RAL-AN23-010 conclude half as many decibels produced in comparison to steel<br>\n</li>\n', '')],
    'CT-3000': [('<li>X-TRAY is the LIGHTEST insulated food tray in the industry at just 1.75 lbs.</li>\n', ''),
                ('Tongue and groove patent pending design seals', 'Tongue and groove design seals'),
                (' for superior temperature control (process patented), and', ' for superior temperature control, and'),
                ('X-TRAYs patented one piece design features', 'X-TRAYs one piece design features')],
    'CT-3000L': [('Tongue and groove patent pending design seals', 'Tongue and groove design seals')],
    'CT-BMX5': [(' The one piece base design, provides an almost indestructible container.', ''),
                ('<li>Virtually indestructible.</li>\n', '')],
    'CT-C1716': [(' for maximum strength and impact resistance and is also chemically resistant to hazardous fluids and stains.', ' for maximum strength and impact resistance.')],
    'CT-C1717': [(' for maximum strength and impact resistance and is also chemically resistant to hazardous fluids and stains.', ' for maximum strength and impact resistance.')],
    'CT-DRYING-RACK': [('<li>6″ x 2″ platform-type swivel casters</li>', '<li>Platform-type swivel casters</li>')],
    'CT-BARRACUDA': [('<li>Each Barracuda Box is individually numbered for effective inmate ID and property control</li>\n', '')],
    'CT-BARRACUDA-LID': [('<li>Each Barracuda Box Lid is individually numbered for effective inmate ID and property control</li>\n', '')],
    'CT-VM': [('<li>236 nominal thickness</li>\n', '')],
}

src = 'ads/html/pre-final'
if not os.path.isdir(src):
    os.makedirs(src)
    for f in os.listdir('ads/html'):
        if f.startswith('CT-') and f.endswith('.html'):
            shutil.copy(f'ads/html/{f}', f'{src}/{f}')

out = {}; log = []
for code in sorted(set(BH_YES) | set(EDITS)):
    t = open(f'{src}/{code}.html').read(); new = t
    for old, rep in EDITS.get(code, []):
        c = new.count(old)
        assert c == 1, (code, 'count', c, old[:60])
        new = new.replace(old, rep); log.append(f'{code}: removed/changed "{old.strip()[:70]}"')
    if code in BH_YES:
        i = new.find('<h2>Applications</h2>'); assert i >= 0 and new.count('<h2>Applications</h2>') == 1, code
        j = new.find('</ul>', i); assert j > 0, code
        seg = new[i:j]
        assert 'Behavioral healthcare' not in seg, code
        if code in REPLACE_MH:
            assert seg.count(MH) == 1, (code, 'MH')
            seg = seg.replace(MH, BH); log.append(f'{code}: "Mental health and suicide watch areas" -> BH line')
        else:
            seg = seg.rstrip('\n') + '\n' + BH + '\n'; log.append(f'{code}: BH line added last')
        new = new[:i] + seg + new[j:]
        assert new[i:].find(BH) < new[i:].find('</ul>'), code
    assert '—' not in new, code
    out[code] = new

print('\n'.join(log))
print('pages changed:', len(out), '| BH:', len(BH_YES), '| text edits:', len(EDITS))
if '--write' in sys.argv:
    for code, t in out.items():
        open(f'ads/html/{code}.html', 'w').write(t)
    print('written')
