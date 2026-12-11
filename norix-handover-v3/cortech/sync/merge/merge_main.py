# Build the 4 final Sync tabs for the MAIN Cortech doc (1T0Hozcn...): final live content from ps.py,
# notes updated to the final copy, Andrew's Dec 11 answers/added text kept in his highlight (#c9daf8).
# usage (from cortech/sync): python3 -I merge/merge_main.py <i> <tabId>  -> merge/req_m<i>.json ; no args = print text
import json,sys
exec(open('ps.py').read().split("if __name__")[0])
HLC={'color':{'rgbColor':{'red':0xc9/255,'green':0xda/255,'blue':0xf8/255}}}
TITLES=['270 - Cortech Sync Heavy Duty Chair','272 - Cortech Sync Slim Chair','274 - Cortech Sync Wedge Modular Angle Chair','276 - Cortech Sync Cube Table and Ottoman']
END='Cortech sometimes refers to it as its Endurance ‘In Sync’ Modular Series.'
def items(i):
    c=content(P[i]); out=[]; hl=[]
    def H(s): return '⟦'+s+'⟧'
    for k,md in c:
        if md.startswith('Cortech Sync is an extension of the Endurance line'):
            md='⟦'+md[:md.index(END)+len(END)]+'⟧'+md[md.index(END)+len(END):]
        if i==1 and '4” narrower than the standard Sync Chair' in md: md=md.replace('the standard Sync','the ⟦standard⟧ Sync')
        if md.startswith('Keywords:'):
            md=md.replace('the "Where to Use This Heavy Duty Chair" heading, ','').replace('the "Where to Use This Cube Table" heading, ','')
            for n,h in (('272','"Where to Use the Sync 272 Slim Chair"'),('274','"Where to Use the Sync 274 Wedge"')):
                md=md.replace(f'an FAQ, the meta title, and the meta description. It is a model name',f'an FAQ, and the meta description. It is a model name')
                md=md.replace(f'but not in the H1 or the heading ({h}), because','but not in the H1, the headings, or the meta title, because')
            if 'Is that okay?' in md: md=md.replace('Is that okay?','Is that okay? '+H('No, Ricky and Angelo want the H1 to match the meta title.'))
        if i==0 and md.startswith('Endurance:'): md+=' '+H('I added to the About Sync')
        if md.startswith('Outdoor:'): md+=' '+H('Add to Outdoor Seating filter')
        if md.startswith('Bolt-down kit:'): md+=' '+H('Let’s leave it. I assume that we could get it from Cortech')
        if md.startswith('Images:'):
            md=md.replace('as on the other Cortech pages?','as on the other Cortech pages? '+H('Yes'),1)
            md=md.replace('e1772659326219.jpg).','e1772659326219.jpg). '+H('Yes'))
            md=md.replace('Would you like it removed?','Would you like it removed? '+H('Yes'))
        out.append((k,md))
    pub={0:'the common area photo, and the 18-color chart',1:'and the 18-color chart',2:'the sample configuration photo without the warranty text, and the 18-color chart',3:'and the 18-color chart'}[i]
    wt='26' if i==3 else '38'
    out.append(('n1',f'Published on Anchortex on Dec 11, 2026, with your changes: the H1 and meta title match, the "Applications" heading, the FAQs after About the Cortech Sync Series, your Endurance sentence in About Sync, the Outdoor filters, and the new Claylight, Seagrass, and Tide photos, {pub}. The weight is {wt} lbs on both variants. The meta description is 160 characters or fewer, because the Anchortex meta description box cuts off longer text.'))
    return out,hl
if __name__=='__main__':
    if len(sys.argv)>2:
        i=int(sys.argv[1]); tid=sys.argv[2]
        it,_=items(i)
        _,marked=build(tid,it)
        R,text=build(tid,[(k,m.replace('⟦','').replace('⟧','')) for k,m in it])
        rng=[];removed=0;st=None
        for idx,ch in enumerate(marked):
            if ch=='⟦': st=idx-removed; removed+=1
            elif ch=='⟧': rng.append((st,idx-removed)); removed+=1
        assert marked.replace('⟦','').replace('⟧','')==text
        for a,b in rng:
            s0=1+U16(text[:a]); R.append({'updateTextStyle':{'range':{'startIndex':s0,'endIndex':s0+U16(text[a:b]),'tabId':tid},'textStyle':{'backgroundColor':HLC},'fields':'backgroundColor'}})
        json.dump(R,open(f'merge/req_m{i}.json','w'),ensure_ascii=False); print(len(R),'requests,',len(rng),'highlights:',[text[a:b][:30] for a,b in rng])
    else:
        for i in range(4):
            it,_=items(i); print('=====',TITLES[i])
            for k,m in it:
                if '⟦' in m or m.startswith(('Keywords:','Published')): print(' -',m)
