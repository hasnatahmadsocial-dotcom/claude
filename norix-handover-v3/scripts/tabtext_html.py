# Print one tab of a Google Doc HTML export as text with [HL]/[STRIKE] marks, headings and list markers.
import re, sys, html as H
src = open(sys.argv[1], encoding='utf-8').read(); want = sys.argv[2]
css = re.search(r'<style[^>]*>(.*?)</style>', src, re.S).group(1)
rules = re.findall(r'\.(c\d+)\{([^}]*)\}', css)
HL = {c for c, b in rules if re.search(r'background-color:#(?!ffffff)[0-9a-f]{6}', b, re.I)}
ST = {c for c, b in rules if 'line-through' in b}
BO = {c for c, b in rules if 'font-weight:700' in b}
body = src[src.find('<body'):]
on = False
for m in re.finditer(r'<(h1|h2|h3|p|li)\b([^>]*)>(.*?)</\1>', body, re.S):
    tag, attrs, inner = m.groups()
    out = ''
    for s in re.finditer(r'<span(?: class="([^"]*)")?[^>]*>(.*?)</span>', inner, re.S):
        cls = set((s.group(1) or "").split()); t = H.unescape(re.sub(r'<[^>]+>', '', s.group(2))).replace('\xa0', ' ')
        if not t: continue
        if cls & ST: out += f'[STRIKE {t}]'
        elif cls & HL: out += f'[HL {t}]'
        elif cls & BO: out += f'**{t}**'
        else: out += t
    if tag == 'h1':
        on = out.replace('**','').strip().startswith(want)
    if on:
        pre = {'h1':'# ','h2':'## ','h3':'### ','li':'  - ','p':''}[tag]
        if tag=='li' and 'lst-kix' in attrs and re.search(r'decimal', attrs): pre='  1. '
        print(pre + out)
