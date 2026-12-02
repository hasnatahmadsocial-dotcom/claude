# Dump a tab of the evac doc JSON as text with [HL]/[STRIKE]/[COLOR] marks.
# Usage: python3 -I evac/tabdump.py <doc.json> <tabId>
import json,sys
d=json.load(open(sys.argv[1]))['content']
def find(tabs):
    for t in tabs:
        if t['tabProperties']['tabId']==sys.argv[2]: return t
        r=find(t.get('childTabs',[]))
        if r: return r
t=find(d['tabs'])
def para(p):
    s=''
    for e in p.get('elements',[]):
        tr=e.get('textRun')
        if not tr: continue
        c=tr['content']; st=tr.get('textStyle',{})
        bg=st.get('backgroundColor',{}).get('color',{}).get('rgbColor')
        if st.get('strikethrough'): s+=f'[STRIKE {c}]'
        elif bg and bg!={'red':1,'green':1,'blue':1}: s+=f'[HL {c}]'
        else: s+=c
    return s
def body(content,ind=''):
    for el in content:
        if 'paragraph' in el:
            p=el['paragraph']; sty=p.get('paragraphStyle',{}).get('namedStyleType','')
            pre={'HEADING_1':'# ','HEADING_2':'## ','HEADING_3':'### '}.get(sty,'')
            if 'bullet' in p: pre+='- '
            txt=para(p).rstrip('\n')
            if txt.strip(): print(ind+pre+txt)
        elif 'table' in el:
            for r in el['table']['tableRows']:
                print(ind+'| '+' | '.join(' '.join(x for x in [''] ) or '' for _ in [0]),end='')
                cells=[]
                for c in r['tableCells']:
                    import io,contextlib
                    b=io.StringIO()
                    with contextlib.redirect_stdout(b): body(c['content'])
                    cells.append(b.getvalue().strip().replace('\n',' / '))
                print(' | '.join(cells))
body(t['documentTab']['body']['content'])
