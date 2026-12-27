"""From this directory run python compare.py PACK TIFF_DIRECTORY"""
import numpy as np, re, csv, sys, hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root=Path(sys.argv[2])
pack=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
src=pack.decode().split('===== BEGIN SOURCE: ')[1:6]
def scan(n):return Image.open(root/f'{n}.tif')
def mask(n):
 im=scan(n)
 im.thumbnail((1250,560))
 p=np.asarray(im).astype('int16');r,g,b=p.transpose(2,0,1)
 keep=(g-r>3)|(b-r>0)|(r-g>57)|(g-b>51)
 return Image.fromarray(np.where(keep[:,:,None],p,[247,244,230]).astype('uint8'))
nums=[1037112]+[1006200+i for i in [33,34,35,46,47,48,49,50,51,52,53]]
ink='#183246';green='#006961';paper='#faf9f5';rust='#a13e1b';gray='#4d6177'
def tx(d,x,y,s,size=21,c=ink,b=False,anchor='la'):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size),fill=c,anchor=anchor)
masks={}
overview=Image.new('RGB',(1530,1420),paper);d=ImageDraw.Draw(overview)
for i,n in enumerate(nums):
 m=mask(n);masks[n]=m
 x=10+i%3*510;y=10+i//3*352
 a=m.copy();a.thumbnail((490,300),Image.Resampling.LANCZOS)
 overview.paste(a,(x+(490-a.width)//2,y+(300-a.height)//2))
 tx(d,x+245,y+311,str(n),18,gray,True,'ma')
overview.save('survey.jpg',quality=90)
def read(b):
 rows=re.findall(r'^<(f(?:100r|100v|101v)\.\d+),.Lf>[ \t]+(.+)',b,re.M)
 return {l:re.sub('<![^>]*>','',s).replace(',','')for l,s in rows}
with open('labels.csv','w') as f,open('outcomes.csv','w') as g:
 w=csv.writer(f);w.writerow('source address raw'.split())
 u=csv.writer(g);u.writerow('source motif origin form destination motif_site motif_form ordinal_site ordinal_form page_hits'.split())
 for b in src:
  v=b.split()[0];r=read(b)
  for l,s in re.findall(r'^<(f(?:100r|100v|101v)\.\d+),.Lf>[ \t]+(.+)',b,re.M):w.writerow([v,l,s])
  for m,a,c,h in [('A','f100r.7','f100v.4','f100v.2'),('H','f100r.10','f100v.3',''),('A alternate','f100r.7','f100v.1','f100v.2'),('H secondary','f100r.10','f101v.2','f101v.5'),('A secondary','f100r.7','f101v.3','f101v.2')]:
   page=c.split('.')[0]
   hits=' '.join(l for l,z in r.items()if l.startswith(page+'.') and z==r[a])
   u.writerow([v,m,a,r[a],page,c,r[c],h,r.get(h,''),hits])
im=Image.new('RGB',(1510,1544),paper);d=ImageDraw.Draw(im)
tx(d,38,24,'A reversal in the drawings?',40,ink,True)
tx(d,38,89,'A   Arch of narrow leaves',24,green,True)
tx(d,515,89,'H   Hooked leaves',24,rust,True)
tx(d,910,89,'Two motifs selected with text hidden',23,gray)
def point(x,y,m):
 c=green if m=='A' else rust
 d.ellipse((x-18,y-18,x+18,y+18),fill=c);tx(d,x,y,m,21,'white',True,'mm')
for j,(n,box,stage,locs,caption) in enumerate([
 (1006248,(68,82,397,197),'f100r     •     second row',[(100,136,'A'),(262,127,'H')],'A before H'),
 (1006249,(142,10,448,124),'f100v     •     top row',[(297,65,'H'),(395,64,'A')],'H before A')]):
 x=38+731*j
 tx(d,x,148,stage,23,ink,True)
 tx(d,x+687,150,caption,21,gray,False,'ra')
 im.paste(masks[n].crop(box).resize((690,238)),(x,196))
 for k,l,m in locs:
  X=x+int((k-box[0])*690/(box[2]-box[0]));point(X,463,m)
tx(d,38,513,'What the underlying photographs show',29,ink,True)
tx(d,38,564,'The left-to-right ranks are conditional. The rows contain six and four labelled specimens respectively.',21,gray)
for i,(n,box,y,h,points) in enumerate([
 (1006248,(110,545,2490,1290),620,420,[(2,660,'A','chalsain'),(5,1785,'H','dakocth')]),
 (1006249,(937,143,2925,891),1114,333,[(3,1960,'H','opchor'),(4,2630,'A','solsy')])]):
 pic=scan(n).crop(box);pic.thumbnail((1415,h),Image.Resampling.LANCZOS)
 x=(1510-pic.width)//2;im.paste(pic,(x,y))
 for num,k,m,s in points:
  X=x+round((k-box[0])*pic.width/(box[2]-box[0]));point(X-77,y+h+28,m)
  tx(d,X-46,y+h+12,f'{num}    {s}',22,ink,True)
tx(d,38,1500,'Beinecke MS 408    •    Yale 1006248 and 1006249    •    ZL readings. The arch at lower right is more open and the cluster denser.',19,gray)
im.save('reveal.jpg',quality=94,subsampling=0)
from itertools import combinations
with open('page_control.csv','w')as f:
 w=csv.writer(f);w.writerow('file left left_records right right_records common_complete_readings'.split())
 for b in src:
  r=read(b)
  for a,c in combinations(['f100r','f100v','f101v'],2):
   X,Y=([z for l,z in r.items() if l.startswith(k+'.')]for k in (a,c))
   w.writerow([b.split()[0],a,len(X),c,len(Y),len(set(X)&set(Y))])
