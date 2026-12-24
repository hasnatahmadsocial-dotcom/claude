# Parse a read_doc JSON into tabs -> paragraphs with runs and indices.
import json
def load(path):
    D=json.load(open(path)); D=D.get('content',D)
    out=[]
    def walk(tabs):
        for t in tabs:
            tp=t['tabProperties']; paras=[]
            for el in t['documentTab']['body']['content']:
                p=el.get('paragraph')
                if not p: continue
                runs=[]
                for e in p['elements']:
                    tr=e.get('textRun')
                    if not tr: continue
                    st=tr.get('textStyle',{})
                    bg=st.get('backgroundColor',{}).get('color',{}).get('rgbColor')
                    runs.append(dict(s=e['startIndex'],e=e['endIndex'],t=tr['content'],bold=st.get('bold',False),
                        strike=st.get('strikethrough',False),bg=bg,link=st.get('link',{}).get('url')))
                txt=''.join(r['t'] for r in runs)
                paras.append(dict(s=el['startIndex'],e=el['endIndex'],t=txt.rstrip('\n'),runs=runs,
                    style=p['paragraphStyle'].get('namedStyleType'),bullet=p.get('bullet')))
            out.append(dict(id=tp['tabId'],title=tp['title'],paras=paras))
            walk(t.get('childTabs',[]))
    walk(D['tabs']); return out
def mark(r):
    if r['strike']: return 'S'
    if r['bg']:
        c=r['bg']; 
        if abs(c.get('red',0)-0.851)<0.02 and abs(c.get('green',0)-0.918)<0.02: return 'G'
        return 'H'
    return ''
