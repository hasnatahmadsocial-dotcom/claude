# Massif main doc, Andrew Dec 24 marks, batch 1: H1 "or" on 3 tabs + 2 green answers.
import sys,json; sys.path.insert(0,'scripts'); import docedit as de
PP='t.pzbfhp85pv86'; PF='t.gtdnltgi0o2s'; CKP='t.a1tebycg4559'; COMP='t.lyoo12yanhpq'
FAQ_Q='How do I verify that I am active duty U.S. military?'
FAQ_A='Use your military email address when you check out, or send us an email from your military email address. You can also email us a copy of your current military ID card.'
ops=[('R',PP,'H1: Massif Military FR Flight Suit Pant','Men’s and Women’s Fit','Men’s or Women’s Fit'),
     ('R',PF,'H1: Massif Military FR Flight Suit Pant','Men’s and Women’s Fit','Men’s or Women’s Fit'),
     ('R',CKP,'H1: Massif Cool Knit FR T-Shirt','Men’s and Women’s Fit','Men’s or Women’s Fit'),
     ('A',PP,'Major differences between V3 and V2','I checked Massif’s site. “Bias-cut gusset for maximum range of motion” and “Articulated knees” are listed on the V2 pages (men’s and women’s), not on the V3 page. Everything else is the same on both. So I used your first option and added the V2 difference the right way round, in the two new bullets below your options.'),
     ('A',COMP,'How do I verify that I am an active duty','Done. Added as an FAQ to the Flight Pant, Combat Shirt, CWAS Jacket, and Gloves tabs: “'+FAQ_Q+' '+FAQ_A+'”')]
R=de.plan(sys.argv[1],ops); json.dump(R,open('massif/req_fix24a.json','w'),ensure_ascii=False); print(len(R))
