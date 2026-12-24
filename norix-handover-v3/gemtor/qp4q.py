# Add the missed QP-4 specs question to the Questions tab + green answer on the QP-4 tab note (Dec 24).
import sys,json; sys.path.insert(0,'scripts'); import docedit as de
Q='t.67phdtqjr6yt'; QP4='t.8s14cdbraztj'
ops=[('I',Q,'QP-1 mounting bolts:','**QP-4 specs:** The Gemtor website and catalog say height 90”, base 102 lbs, boom 57 lbs (our live weight 159 lbs = 102 + 57). The Gemtor QP-4 owner\'s manual (Rev. 4-21) says overall height 94” (head room 91”), base 75 lbs, boom 41 lbs. Which is right? The QP-4 page uses the website numbers until we know.'),
     ('A',QP4,'SPECS CONFLICT: the Gemtor website','Added to the Questions tab. The page uses the website numbers until we know.')]
R=de.plan(sys.argv[1],ops); json.dump(R,open('gemtor/req_qp4q.json','w'),ensure_ascii=False); print(len(R)); print(json.dumps(R,ensure_ascii=False))
