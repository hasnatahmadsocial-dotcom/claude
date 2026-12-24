# usage: python3 -I scripts/docdiff_marks.py old.json new.json  -> per tab: changed paragraphs (with [S:]/[H:]/[G:] marks)
import sys,difflib
exec(open('scripts/docparas.py').read())
def ann(p):
    o='';cur=None
    for r in p['runs']:
        m=mark(r); t=r['t'].replace('\n','')
        if not t: continue
        o+=(f'[{m}:{t}]' if m else t)
    return o
A={t['title']:t for t in load(sys.argv[1])}; B={t['title']:t for t in load(sys.argv[2])}
for k in B:
    if k not in A: print('NEW TAB',k); continue
    a=[ann(p) for p in A[k]['paras']]; b=[ann(p) for p in B[k]['paras']]
    if a==b: continue
    print('==',k)
    for l in difflib.unified_diff(a,b,lineterm='',n=0):
        if l.startswith(('---','+++','@@')): continue
        print('  ',l[:600])
for k in A:
    if k not in B: print('TAB GONE',k)
