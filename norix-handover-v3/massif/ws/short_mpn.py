# Fill "Short MPN" (col L) on Massif_Worksheet tab "Products" (export 12/30/2026) from the Massif 2027 price list short column.
# python3 -I ws/short_mpn.py  -> ws/short_mpn_out.json (full L4:L929) + report
import json,collections
v=json.load(open('ws/products_dec30.json'))['values']
PL=json.load(open('pricelist/rows.json'))
PLS=collections.defaultdict(set)   # short -> sizes
PLG={}
for y in PL:
    if y['short'] and y['short']!='#N/A': PLS[y['short']].add(y['size']); PLG[y['short']]=(y['garment'],y['color'])
def opt(r,name):
    for k in (3,5,7):
        if r[k]==name: return r[k+1]
    return ''
W="Women's"
# (title contains, color startswith, fit) -> short
RULES=[
 ('CWAS with Battleshield X, Men',[('Sage Green',"Men's",'MJKT00059S-BSXSG'),('Sage Green',W,'MJKT00094S-SAGRN'),('OCP',"Men's",'MJKT00059O-BSXOC'),('OCP',W,'MJKT00094O-OCP'),('Tan',"Men's",'MJKT00059TN-BSXTN')]),
 ('MPNT00078 Elements Pants - CWAS',[('Sage Green',"Men's",'MPNT00078S-BSXSG'),('Sage Green',W,'MPNT10357S-SAGRN'),('OCP',"Men's",'MPNT00078O-BSXOC'),('OCP',W,'MPNT10357O-OCP'),('Tan',"Men's",'MPNT00078TN-BSXTN')]),
 ('MSRT00010 Cool Knit Crew',[('Black',"Men's",'MSRT00010B-BLACK'),('Black',W,'MSRT00056B-BLACK'),('Tan 499',"Men's",'MSRT00010T-TN499')]),
 ('Cool Knit FR T-Shirt',[('Black',"Men's",'MSRT00009B-BLACK'),('Black',W,'MSRT00055B-BLACK'),('Tan 499',"Men's",'MSRT00009T-TN499')]),
 ('MPNT00009 Cool Knit Baselayer Bottom',[('Black',"Men's",'MPNT00009B-BLACK'),('Black',W,'MPNT00072B-BLACK'),('Tan 499',"Men's",'MPNT00009T-TN499')]),
 ('MSRT00003 Flame Resistant HotJohns',[('Black',"Men's",'MSRT00003B-BLACK'),('Black',W,'MSRT00057B-BLACK'),('Tan 499',"Men's",'MSRT00003T-TN499')]),
 ('MPNT00005 Flame Resistant HotJohns',[('Black',"Men's",'MPNT00005B-BLACK'),('Black',W,'MPNT00073B-BLACK'),('Tan 499',"Men's",'MPNT00005T-TN499')]),
 ('Flamestretch FR Pullover',[('Black',"Men's",'MSRT00005B-BLACK'),('Black',W,'MSRT00058B-BLACK'),('Tan 499',"Men's",'MSRT00005T-TN499'),('Tan 499',W,'MSRT00058T-TN499')]),
 ('MPNT00004 Flamestretch Baselayer Pants',[('Black',"Men's",'MPNT00004B-BLACK'),('Black',W,'MPNT00074B-BLACK'),('Tan 499',"Men's",'MPNT00004T-TN499'),('Tan 499',W,'MPNT00074T-TN499')]),
 ('Advanced Quarter Zip FR Combat Shirt',[('Sage Green',"Men's",'MCMS00032S-SAGRN'),('Sage Green',W,'MCMS00038S-SAGRN'),('Black',"Men's",'MCMS00032B-BLACK'),('NAVAIR Tan',"Men's",'MCMS00032N-NVTAN'),('OCP',"Men's",'MCMS00032O-OCP'),('OCP',W,'MCMS00038O-OCP')]),
 ('MJKT00005 Elements Jacket - NAVAIR with Battleshield',[('Sage Green','','MJKT00005S-BSXSGNAVAIR'),('Coyote Tan','','MJKT00005A-ABAFBNAVAIR')]),
 ('MJKT00076 2-Piece Flight Suit Jacket (V3)',[('OCP',"Men's",'MJKT00076O-OCPV3'),('OCP',W,'MJKT00074O-OCPV3')]),
 ('MJKT00062 2-Piece Flight Suit Jacket (V2)',[('Sage Green',"Men's",'MJKT00062S-SAGRNV2'),('Sage Green',W,'MJKT00064S-SAGRNV2'),('NAVAIR Tan',"Men's",'MJKT00062N-NVTANV2'),('NAVAIR Tan',W,'MJKT00064N-NVTANV2')]),
 ('Military FR Flight Suit Pant, Men',[('OCP',"Men's",'MPNT00069O-OCPV2'),('OCP',W,'MPNT00084O-OCPV2'),('Sage Green',"Men's",'MPNT00069S-SAGRNV3'),('Sage Green',W,'MPNT00084S-SAGRNV2'),('NAVAIR Tan',"Men's",'MPNT00069N-NVTANV3'),('NAVAIR Tan',W,'MPNT00084N-NVTANV2')]),
]
out=[];changes=[];unruled=collections.Counter();bad=[]
for i,r in enumerate(v[3:],start=4):
    r=r+['']*14; cur=r[11]; t=r[0]; c=opt(r,'Color'); f=opt(r,'Fit')
    new=None
    for key,L in RULES:
        if key in t:
            for cs,fit,s in L:
                if c.startswith(cs) and (fit=='' or f==fit) and not (cs=='Tan' and c.startswith('Tan 499')): new=s;break
            if new is None: bad.append((i,t,c,f))
            break
    if new is None:
        new=cur; unruled[(t[:50],cur)]+=1
    if new not in PLS: bad.append((i,'NOT IN PL',new))
    out.append([new])
    if new!=cur: changes.append((i,t[:45],c,f,cur,new))
json.dump(out,open('ws/short_mpn_out.json','w'))
print('rows',len(out),'changes',len(changes),'problems',len(bad))
for b in bad[:20]: print('  BAD',b)
cc=collections.Counter((x[1],x[2][:12],x[3],x[4] or 'BLANK',x[5]) for x in changes)
for k,n in cc.items(): print(f'{n:3}',' | '.join(k))
