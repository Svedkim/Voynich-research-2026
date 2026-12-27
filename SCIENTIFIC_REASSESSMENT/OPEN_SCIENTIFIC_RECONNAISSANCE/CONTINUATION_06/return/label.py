"""Check the return motif outside running prose. PACK TIFF_DIRECTORY"""
import re,sys,csv,hashlib
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import label
import numpy as np
p=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(p).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
with open('roles.csv','w')as f:
 w=csv.writer(f);w.writerow('file locus kind reading bounded'.split())
 for src in p.decode().split('===== BEGIN SOURCE: ')[1:6]:
  v=src.split()[0]
  pat=r'oe[.,]?hoy' if v.startswith('GC') else r'ol[.,]?kor'
  for l,t,s in re.findall(r'^<(f[^,\n]+),.(..)>[ \t]+(.+)',src,re.M):
   a=re.sub(r'<![^>]*>|<%>|<\$>','',s)
   found=bool(re.search(r'(?:^|[.,]|<->)'+pat+r'(?:$|[.,]|<->)',a))
   if found or l=='f85r2.5':w.writerow([v,l,t,s,int(found)])
root=Path(sys.argv[2])
im=Image.open(root/'1006251.tif')
box=(1338,1320,1487,1408);split=1395
A=np.asarray(im.crop(box).convert("L"))
with open('label_gap.csv','w') as f:
 w=csv.writer(f);w.writerow('site x0 y0 x1 y1 split cutoff left_end right_start gap'.split())
 for t in [125,135,145,155,165]:
  a,k=label(A<t,np.ones((3,3)));hits=np.bincount(a.ravel());hits[0]=0
  j=np.where((hits[a]>=7).any(0))[0]+box[0]
  l,r=int(j[j<split][-1]),int(j[j>=split][0])
  w.writerow(['f101v.15',*box,split,t,l,r,r-l-1])
plate=Image.new('RGB',(1440,1110),'#faf9f5')
d=ImageDraw.Draw(plate);ink='#183246';gray='#475f70';teal='#006961';rust='#a13e1b'
def text(x,y,s,z=22,c=ink,b=False):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',z),fill=c)
text(36,22,'One sequence across two kinds of writing',37,ink,True)
text(36,91,'f101v.15    •    A compact label between the scalloped cluster and the paired leaves. Its referent is uncertain.',22,gray)
plate.paste(im.crop((620,912,1988,1502)),(36,146))
x=36+split-620
d.line((x-68,655,x-68,667,x+80,667,x+80,655),teal,5)
text(37,765,'The ol / kor interval at the same enlargement',26,ink,True)
for i,(row,n,u,v,gap) in enumerate([('f33r.5',138,1018,659,19),('f39v.5',151,2116,679,17),('f95r1.8',241,3372,1004,4),('f95r2.6',241,5777,922,0),('f101v.15',251,1395,1362,0)]):
 col=teal if i>=2 else rust
 x=37+i*276
 text(x,818,row,21,col,True)
 p=Image.open(root/f'1006{n}.tif').crop((u-56,v-38,u+72,v+37)).resize((256,150))
 plate.paste(p,(x,860))
 d.polygon([(x+104,851),(x+120,851),(x+112,863)],col)
 text(x,1018,f'{gap} clear columns',19,col)
text(36,1066,'Yale MS 408   •   Detail strips at 2×. Triangles mark the estimated split. Zero clear columns need not mean touching strokes.',19,gray)
plate.save('label.jpg',quality=93,subsampling=0)
