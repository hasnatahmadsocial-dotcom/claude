# Dec 2 rework of H1 + meta title per Andrew tab 21 (Brand + Product Name + Description + MPN; MT = H1 + " at Anchortex" when <= 70)
R=[
('REX DCS/CF','Rapid Extraction Multi-Purpose Correctional Stretcher – REX DCS/CF','Rapid Extraction Correctional Stretcher – REX DCS/CF at Anchortex'),
('REX DCS','Rapid Extraction REX DCS Descent Control Rescue Litter',None),
('REX ONE','Rapid Extraction REX ONE Multi-Purpose Rescue Stretcher',None),
('Power 800','Evac+Chair Power 800 Battery-Powered Stair Chair',None),
('Power 900','Evac+Chair Power 900 Electric Stair Climber Chair',None),
('700H','Evac+Chair 700H Tran-Seat Transport Chair for Stairs',None),
('600H','Evac+Chair 600H Dual-Position Wheelchair Evacuation Chair',None),
('300H','Evac+Chair 300H Lightweight Evacuation Stair Chair',None),
('400H','Evac+Chair 400H Emergency Evacuation Chair',None),
('750H','Evac+Chair 750H Emergency Stair Chair with Carry Handles',None),
('ULTI-MAT','Evac+Chair Ulti-Mat Evacuation Sled for Stairs – ULTI-MAT-S / ULTI-MAT-B','Evac+Chair Ulti-Mat Evacuation Sled for Stairs at Anchortex'),
('220-ME','Evac+Chair Evac+Sled Patient Evacuation Sled – 220-ME',None),
('220-SHEET','Evac+Chair Evac+Sheet Rescue Sheet – 220-SHEET',None),
('1-311','Evac+Chair Transporter Patient Transfer Device – 1-311',None),
('1-310','Evac+Chair Comfy Seat Evacuation Chair Cushion – 1-310',None),
('1-313FP','Evac+Chair Evacuation Chair Storage Cabinet – 1-313FP',None),
('1-312','Evac+Chair EVAC+Alarm Anti-Theft Alarm – 1-312',None),
('EBP-900','Evac+Chair iEvac Smoke and Fire Escape Hood – EBP-900',None),
]
if __name__=='__main__':
    for k,h,m in R:
        m=m or h+' at Anchortex'
        print(f'{k:10} H1({len(h)}) {h}\n{"":10} MT({len(m)}) {m}')
