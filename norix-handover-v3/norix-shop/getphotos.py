# Download Norix Hondo photos by short name using norix-nov25/norix_photos.json paths, and make a contact sheet.
# Usage (from norix-handover-v3/): python3 -I norix-shop/getphotos.py <page-key> <outdir> <sheet.jpg> <short1> [short2 ...]
#   short = file name without "_web.jpg", e.g. nuevo_leftarm_clay_mlddv
import json,sys,os,subprocess
from PIL import Image
key,out,sheet=sys.argv[1:4]; names=sys.argv[4:]
d=json.load(open('norix-nov25/norix_photos.json'))[key]
os.makedirs(out,exist_ok=True); ims=[]
for n in names:
    p=[x for x in d if x.endswith('/'+n+'_web.jpg')]
    assert len(p)==1,(n,p)
    f=os.path.join(out,n+'.jpg')
    subprocess.run(['curl','-s','-o',f,'https://norix.com/wp-content/uploads/'+p[0]],check=True)
    im=Image.open(f); print(n,im.size); ims.append(im.convert('RGB').resize((300,300)))
W=Image.new('RGB',(300*len(ims),300),'white')
for i,im in enumerate(ims): W.paste(im,(i*300,0))
W.save(sheet)
