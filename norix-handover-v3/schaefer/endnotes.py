# Dec 24: End Notes tab, Schaefer main doc (text approved by Zeemal, word for word).
import json,sys
exec(open('scripts/doc-builder/build3.py').read())
ITEMS=[('h1','End Notes'),
('p','Everything was published on ANC on Dec 21. I made a few more updates on Dec 22 after Pinnacle answered.'),
('p',"I didn't touch the Americ products since they were marked Skip. VAF-3000B (Row # 68) wasn't marked either way, so I left it as it was."),
('p','Still open: the redirects for the 18 old URLs (the file is ready, it just needs to be imported), prices for VKM36 / VKM36-B and PVM18, the PVM18C CFM (2,200 or 2,600?), and the TW mounts. More details are on the Questions tab.'),
('p','One suggestion: "confined space fan" could be added to the Confined Space Rescue collection page.')]
R,t=build(sys.argv[1],ITEMS); json.dump(R,open('schaefer/req_endnotes.json','w'),ensure_ascii=False); print(json.dumps(R,ensure_ascii=False))
