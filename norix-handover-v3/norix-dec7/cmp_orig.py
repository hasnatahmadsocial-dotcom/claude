# Compare the 12/7 product sections in the main doc HTML export with the copy doc JSON.
import re, sys, json, html as H
src = open(sys.argv[1], encoding='utf-8').read()
cj = json.load(open(sys.argv[2]))
css = re.search(r'<style[^>]*>(.*?)</style>', src, re.S).group(1)
rules = dict(re.findall(r'\.(c\d+)\{([^}]*)\}', css))
HL = {c for c, b in rules.items() if re.search(r'background-color:#(?!ffffff)[0-9a-f]{6}', b, re.I)}
ST = {c for c, b in rules.items() if 'line-through' in b}
BOLD = {c for c, b in rules.items() if 'font-weight:700' in b}
body = src[src.find('<body'):]
secs = {}; order = []; cur = None
for m in re.finditer(r'<(h1|h2|h3|h4|p|li)\b([^>]*)>(.*?)</\1>', body, re.S):
    tag, attrs, inner = m.groups()
    txt = ''; marks = []; bold = ''
    for s in re.finditer(r'<span class="([^"]*)"[^>]*>(.*?)</span>', inner, re.S):
        cls = set(s.group(1).split()); t = H.unescape(re.sub(r'<[^>]+>', '', s.group(2))).replace('\xa0', ' ')
        if cls & ST: marks.append('STRIKE:' + t)
        elif cls & HL: marks.append('HL:' + t)
        if cls & BOLD: bold += t
        txt += t
    links = re.findall(r'href="([^"]+)"', inner)
    txt = H.unescape(re.sub(r'<[^>]+>', '', inner)).replace('\xa0', ' ')
    if tag == 'h1':
        cur = txt.strip(); order.append(cur); secs[cur] = []
    if cur is None: continue
    secs[cur].append((tag, txt, marks, bold, links))
# copy doc
def tabs(ts):
    for t in ts:
        yield t; yield from tabs(t.get('childTabs', []))
root = cj.get('content', cj)
copy = {}
for t in tabs(root['tabs']):
    title = t['tabProperties']['title']
    paras = []
    for el in t['documentTab']['body']['content']:
        p = el.get('paragraph')
        if not p: continue
        txt = ''.join(e.get('textRun', {}).get('content', '') for e in p['elements']).rstrip('\n')
        st = p['paragraphStyle'].get('namedStyleType')
        bold = ''.join(e['textRun']['content'] for e in p['elements'] if e.get('textRun', {}).get('textStyle', {}).get('bold')).rstrip('\n')
        links = [e['textRun']['textStyle']['link'].get('url') for e in p['elements'] if e.get('textRun', {}).get('textStyle', {}).get('link')]
        paras.append((st, 'bullet' in p, txt, bold, links))
    copy[title] = paras
ids = [l.split(' ', 1) for l in open(sys.argv[3]).read().splitlines()]
tagmap = {'HEADING_1': 'h1', 'HEADING_2': 'h2', 'HEADING_3': 'h3'}
for tid, title in ids:
    cp = [p for p in copy[title] if p[2].strip()]
    mpn = cp[0][2].split(':')[0]
    hits = [h for h in order if h.split(':')[0].strip() == mpn]
    print(f'\n##### {title}: main-doc sections {len(hits)}')
    if not hits: continue
    mp = [p for p in secs[hits[-1]] if p[1].strip()]
    issues = []
    if len(mp) != len(cp): issues.append(f'paragraph count main {len(mp)} vs copy {len(cp)}')
    for i, (a, b) in enumerate(zip(mp, cp)):
        mt, mtxt, marks, mbold, mlinks = a; st, bul, ctxt, cbold, clinks = b
        if marks: issues.append(f'[{i}] ANDREW {marks} :: {mtxt[:90]}')
        want = tagmap.get(st, 'li' if bul else 'p')
        if mtxt.strip() != ctxt.strip():
            issues.append(f'[{i}] TEXT\n     main: {mtxt.strip()[:300]}\n     copy: {ctxt.strip()[:300]}')
        if mt != want: issues.append(f'[{i}] STYLE main {mt} vs copy {want} :: {ctxt[:60]}')
        if mbold.strip() != cbold.strip(): issues.append(f'[{i}] BOLD main "{mbold.strip()[:60]}" vs copy "{cbold.strip()[:60]}"')
        ml = [re.sub(r'^https://www.google.com/url\?q=([^&]+)&.*', r'\1', H.unescape(l)) for l in mlinks]
        from urllib.parse import unquote
        ml = [unquote(l) for l in ml]
        if ml != clinks: issues.append(f'[{i}] LINKS main {ml} vs copy {clinks}')
        if mtxt != mtxt.rstrip() or '  ' in mtxt.strip(): issues.append(f'[{i}] SPACES :: {mtxt[:60]!r}')
    if len(mp) != len(cp):
        # show first divergence region
        pass
    print('  OK' if not issues else '\n'.join('  ' + x for x in issues[:40]))
print('\nAll H1s in main doc:', len(order))
