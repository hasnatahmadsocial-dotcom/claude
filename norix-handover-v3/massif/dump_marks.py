# Dump every paragraph of a doc HTML export with [HL]/[STRIKE] markers (full context).
import re, sys, html as H
src=open(sys.argv[1],encoding='utf-8').read()
css=re.search(r'<style[^>]*>(.*?)</style>',src,re.S).group(1)
rules=re.findall(r'\.(c\d+)\{([^}]*)\}',css)
HL={c for c,b in rules if re.search(r'background-color:#(?!ffffff)[0-9a-f]{6}',b,re.I)}
ST={c for c,b in rules if 'line-through' in b}
body=src[src.find('<body'):]
for m in re.finditer(r'<(h1|h2|h3|p|li)\b[^>]*>(.*?)</\1>',body,re.S):
    tag,inner=m.group(1),m.group(2); out=''
    for s in re.finditer(r'<span(?: class="([^"]*)")?[^>]*>(.*?)</span>',inner,re.S):
        cls=set((s.group(1) or '').split()); t=H.unescape(re.sub(r'<[^>]+>','',s.group(2))).replace('\xa0',' ')
        out+= f'[STRIKE {t}]' if cls&ST else f'[HL {t}]' if cls&HL else t
    if out.strip(): print(f'{tag:3} {out.strip()}')
