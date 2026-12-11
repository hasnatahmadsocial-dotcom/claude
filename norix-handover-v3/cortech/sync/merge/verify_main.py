# Verify the Sync tabs in a main-doc HTML export against merge_main.items(): text, styles, bullets, highlights.
# usage (from cortech/sync): python3 -I merge/verify_main.py <export.html> [i ...]
import sys,re,html as H
exec(open("merge/merge_main.py").read().split("if __name__==")[0])
src=open(sys.argv[1],encoding='utf-8').read()
css=re.search(r'<style[^>]*>(.*?)</style>',src,re.S).group(1)
rules=re.findall(r'\.(c\d+)\{([^}]*)\}',css)
HLc={c for c,b in rules if re.search(r'background-color:#c9daf8',b,re.I)}
body=src[src.find('<body'):]
paras=[]
for m in re.finditer(r'<(h1|h2|h3|p|li)\b([^>]*)>(.*?)</\1>',body,re.S):
    tag,attrs,inner=m.groups(); out=''
    for s in re.finditer(r'<span(?: class="([^"]*)")?[^>]*>(.*?)</span>',inner,re.S):
        cls=set((s.group(1) or '').split()); t=H.unescape(re.sub(r'<[^>]+>','',s.group(2))).replace('\xa0',' ')
        out+=('⟦'+t+'⟧') if cls&HLc and t.strip() else t
    out=out.replace('⟧⟦','')
    kind={'h1':'h1','h2':'h2','h3':'h3','p':'p'}.get(tag,'li')
    paras.append((kind,out))
which=[int(a) for a in sys.argv[2:]] or range(4)
for i in which:
    it,_=items(i)
    want=[(k,re.sub(r'\*\*|\[([^\]]+)\]\([^)]+\)',lambda m:m.group(1) or '',md)) for k,md in it]
    st=[j for j,(k,t) in enumerate(paras) if k=='h1' and t.strip()==want[0][1]]
    if not st: print(i,'TAB NOT FOUND'); continue
    if len(st)>1: print(i,'⚠️ H1 found',len(st),'times')
    got=paras[st[-1]:st[-1]+len(want)+3]
    errs=[]
    for n,((wk,wt),(gk,gt)) in enumerate(zip(want,got)):
        ek={'b1':'li','n1':'li'}.get(wk,wk)
        if ek!=gk: errs.append(f'STYLE {n} {wk}/{gk} {wt[:40]}')
        if wt.strip()!=gt.strip(): errs.append(f'TEXT {n}: want {wt[:70]!r} got {gt[:70]!r}')
    extra=[t for k,t in got[len(want):] if k!='h1' and t.strip()]
    nxt=got[len(want)][0] if len(got)>len(want) else 'END'
    print(TITLES[i],'|',len(want),'paras | HL',sum(t.count('⟦') for k,t in want),'| next:',nxt,'|','OK' if not errs else errs[:6])
