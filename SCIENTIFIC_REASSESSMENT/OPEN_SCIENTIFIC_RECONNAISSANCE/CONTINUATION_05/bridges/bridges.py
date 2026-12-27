from PIL import Image
import numpy as np
from scipy import ndimage as ndi
boxes={
126:[(1433,718,1541,797),(1626,718,1818,789),(1826,725,1967,779)],
137:[(1033,563,1151,629),(1178,550,1346,616),(1359,562,1510,627)],
208:[(767,1061,982,1104),(1434,1080,1620,1119),(1626,1081,1815,1121),(1820,1086,2009,1126)],
217:[(1490,1491,1682,1531),(1683,1488,1865,1528),(1877,1468,2069,1506)]}
def pts(I,b,t=140):
 x,y,w,h=b
 a=np.array(I.crop(b).convert('L'))
 l,n=ndi.label(a<t,np.ones((3,3)))
 k=np.bincount(l.ravel());k[0]=0
 r,c=np.nonzero(k[l]>=12);return np.stack([c+x,r+y],axis=-1)
from PIL import ImageDraw,ImageFont
from pathlib import Path
from hashlib import sha256
import sys,csv
root=Path(sys.argv[1])
keys={126:"f27r.3",137:"f32v.2",208:"f75r.13",217:"f79v.19"}
extra={126:[(1547,732,1575,775),(1583,732,1613,775),(1626,640,1818,705),(1694,809,1866,854)],
       208:[(1437,1020,1580,1063),(1426,1134,1620,1172)]}
scans={}; marks={}
with open('measurements.csv','w') as f,open('sources.txt','w') as g:
 w=csv.writer(f)
 w.writerow(['row','cutoff','group_or_reference','window_exclusive_right_bottom','first_x','last_x','median_y','columns_from_previous_group','y_minus_first'])
 for n,row in keys.items():
  path=root/f'{1006000+n}.tif'
  print(sha256(path.read_bytes()).hexdigest(),path.name,file=g)
  scans[n]=im=Image.open(path)
  for t in (145,150,155,160,165):
   qq=[pts(im,b,t) for b in boxes[n]+extra.get(n,[])]
   if t==155:marks[n]=[]
   for j,q in enumerate(qq):
    a,b=q[:,0].min(),q[:,0].max()
    k=j-len(boxes[n])
    tag=('chy','daiin','chey')[j] if n<200 and k<0 else 'qokedy'+str(j+1) if k<0 else ['stem left','stem right','upper right','lower right'][k if n==126 else k+2]
    y=np.median(q[:,1])
    w.writerow([row,t,tag,(boxes[n]+extra.get(n,[]))[j],a,b,y,a-qq[j-1][:,0].max()-1 if j and k<0 else '',y-np.median(qq[0][:,1])])
    if t==155:marks[n].append((int(a),int(b)))
ink='#152f3f';green='#006757';rust='#a34323';muted='#495f66';paper='#faf9f6'
def text(x,y,s,size=21,fill=ink,bold=False,anchor='la'):
 font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
 d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def panel(n,crop,x,y,scale,notes=False):
 a,b,c,e=crop
 w=round((c-a)*scale); h=round((e-b)*scale)
 out.paste(scans[n].crop(crop).resize((w,h),Image.Resampling.LANCZOS),(x,y))
 for j,(u,v) in enumerate(marks[n][:len(boxes[n])]):
  l=x+round((u-a)*scale);r=x+round((v-a)*scale)
  if notes:
   yy=y+h+5
   d.line([(l,yy),(l,yy+7),(r,yy+7),(r,yy)],fill=green,width=3)
   s=['chy','daiin','chey'][j] if n<200 else 'qokedy'
   text((l+r)//2,yy+25,s,19,green,True,'mm')
  elif j==0:
   for side in [x-14,x+w+14]:
    yy=y+round((np.median(pts(scans[n],boxes[n][0 if side<x else 1],155)[:,1])-b)*scale)
    d.line((side-10,yy,side+10,yy),fill=rust,width=5)
out=Image.new('RGB',(1510,1790),paper);d=ImageDraw.Draw(out)
text(40,23,'One stem inside the sequence, one flower beyond it',36,ink,True)
text(40,83,'Rust marks the row. Brackets follow ink spans in the details. Both details are enlarged equally from the original pixels.',21,muted)
for n,top,box,detail,title,tail in [
(126,143,(350,430,2250,1090),(1350,713,2030,803),'f27r.3     •     chy   |   daiin   ·   chey','The stem falls after chy. A further dam ends the row.'),
(137,948,(600,326,2500,986),(976,542,1656,632),'f32v.2     •     chy   ·   daiin   ·   chey','The flower occurs later, after two more dot-delimited stretches.')]:
 text(40,top,title,25,ink,True);text(640,top+4,tail,20,muted)
 panel(n,box,52,top+43,.74)
 panel(n,detail,75,top+541,2,True)
text(40,1738,'Beinecke MS 408    /    Yale images 1006126 and 1006137    /    ZL readings    /    A vertical bar denotes an illustration break.',20,muted)
out.save('stem.jpg',quality=93,subsampling=0)
out=Image.new('RGB',(1510,1120),paper);d=ImageDraw.Draw(out)
text(40,21,'A repeated group on both sides of a drawing',35,ink,True)
text(40,84,'f75r.13    •    One copy at left, three at right in ZL. The neighbouring rows offer alternative continuations.',21)
panel(208,(350,817,2420,1437),52,142,.68)
panel(208,(693,1024,2103,1159),50,580,1,True)
text(40,798,'f79v.19   •   Three consecutive copies in open writing',23,ink,True)
panel(217,(1040,1395,2450,1585),50,846,1,True)
text(40,1090,'Yale 1006208 and 1006217   /   Brackets use the horizontal extent of the short bodies. Both lower strips retain native scale.',18,muted)
out.save('repetition.jpg',quality=93,subsampling=0)
