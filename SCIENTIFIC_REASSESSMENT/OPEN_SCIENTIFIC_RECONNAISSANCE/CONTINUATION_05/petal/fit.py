"""From this directory run python fit.py TIFF_DIRECTORY. Uses Yale image 1006119."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import label,distance_transform_edt
import sys,hashlib,csv
src=Path(sys.argv[1])/'1006119.tif'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='f216499ad645d90497fd77f9b4d270cc3020fe359a94376e82f4623f25223495'
I=Image.open(src).convert('RGB')
G=np.asarray(I.convert('L'))
# x0,y0,x1,y1 (upper ends excluded), and x cutoff for the first d.
donors={'.3 L':(1422,634,1569,686,1457),'.3 R':(1890,623,2063,685,1939),'.6 L':(1456,873,1626,928,1494),'.7 L':(1516,945,1658,1003,1553),'.7 R':(2106,921,2263,979,2145)}
def mask(spec,cut):
 x,y,u,v,a=spec
 clear=G[y:v,x:u]<cut
 if x==1456:clear[:17,40:115]=False  # stroke descending from .5 above the a
 m,n=label(clear,np.ones((3,3)))
 k=np.bincount(m.ravel())>=7;k[0]=False
 yy,xx=np.where(k[m]);xx+=x;yy+=y
 return xx,yy,int(xx.min()),int(yy[xx<a].max())
# hand-traced in full TIFF pixels; upper petal outline, disputed lower stroke, and faint oblique mark farther right.
blue=[(1660,989),(1662,1003),(1659,1016),(1663,1023),(1667,1034),(1672,1032),(1675,1036),(1683,1035),(1680,1029),(1704,1016),(1715,989)]
desc=[(1673,1030),(1673,1044),(1678,1059),(1677,1068),(1666,1085),(1669,1086),(1682,1070),(1684,1056),(1680,1030)]
right=[(1732,989),(1737,1024),(1748,1043),(1766,1086),(1800,1086),(1800,989)]
def make(mode):
 m=Image.new('L',(300,180))
 d=ImageDraw.Draw(m)
 for p in [blue,right]+([desc] if mode=='extended' else []):
  d.polygon([(x-1520,y-950) for x,y in p],fill=1)
 return np.array(m)
def delta(x,y,pts):
 a,b,c,e=pts
 return a+x-c,b+y-e
def nearest(dist,xx,yy):
 return dist[yy-950,xx-1520].min()
def run():
 out=[]
 for mode in ['petal','extended']:
  b=make(mode);dist=distance_transform_edt(1-b)
  for cut in [115,125,135]:
   anchor=mask((1560,1019,1600,1070,1600),cut)[2:]
   for key,spec in donors.items():
    pts=mask(spec,cut)
    xx,yy=delta(*anchor,pts)
    overlap=int(b[yy-950,xx-1520].sum())
    clearance=nearest(dist,xx,yy)
    shifts={(x,y):nearest(dist,xx+x,yy+y) for x in range(-5,6) for y in range(-5,21)}
    def drop(z):return next((y for y in range(21) if shifts[0,y]>z),None)
    small=[r for (x,y),r in shifts.items() if abs(y)<=5]
    out.append([mode,cut,key,*pts[2:],*anchor,int(np.ptp(xx)+1),int(xx.max()),overlap,round(clearance,2),drop(0),drop(4),sum(r>0 for r in small),sum(r>4 for r in small)])
 with open('fit.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow('obstacle gray donor donor_d_left donor_d_bottom target_x target_y width x_last overlap_pixels min_px first_drop_clear first_drop_over4 clear_of_121 over4_of_121'.split());w.writerows(out)
run()
# Photographs plus separate, modelled masks. No resizing in the measurements.
paper='#faf9f6';navy='#162f3b';gray='#46616a';teal='#006454';rust='#b43c1d'
sheet=Image.new('RGB',(1480,1670),paper)
d=ImageDraw.Draw(sheet)
def txt(x,y,t,n=23,c=navy,bold=False):
 d.text((x,y),t,fill=c,font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',n),anchor='lt')
def show(box,x,y,scale=1):
 im=I.crop(box)
 sheet.paste(im.resize((im.width*scale,im.height*scale)),(x,y))
txt(36,30,'Could a longer form pass beneath the petal?',40,navy,True)
txt(36,95,'f23v  /  Yale 1006119     •     Rows 6–8 at one scale. Both ticks mark the first sign of a group read dam on row 8.',22,gray)
show((1100,834,2500,1090),40,141)
for x in (1569,2321):
 a=x-1060
 d.polygon([(a-9,410),(a+9,410),(a,398)],fill=teal)
txt(40,443,'Beneath the flower',23,navy,True)
txt(550,443,'Beyond the flower',23,navy,True)
show((1540,973,1780,1100),40,486,2)
show((2250,949,2490,1076),550,486,2)
for y,t in enumerate(['The stroke descending from','the blue tip could be part of','the ending. On the right the','loop above the descent is','easier to see. The test below','keeps the petal and removes','the disputed descent.']):
 txt(1060,498+33*y,t,21,gray)
txt(40,785,'Five same-page daiin examples translated to the left-hand dam position',29,navy,True)
txt(40,845,'Source',20,gray,True)
txt(220,845,'Photograph',20,gray,True)
txt(640,845,'Ink against modelled boundaries',20,gray,True)
txt(1142,845,'At the observed start',20,gray,True)
B=make('petal')
for j,(key,spec) in enumerate(donors.items()):
 x,y,u,v,_=spec;t=886+136*j
 d.line((40,t-9,1438,t-9),fill='#c2cfce')
 pts=mask(spec,125);xx,yy=delta(1569,1063,pts)
 txt(40,t+22,'f23v'+key,22,navy,True)
 txt(40,t+62,str(int(np.ptp(xx))+1)+' px',21,gray)
 show(spec[:4],220,t+(122-2*(v-y))//2,2)
 M=np.zeros((180,300,3),dtype=np.uint8)
 M[:]=[241,239,234];M[B>0]=[152,193,208]
 M[yy-950,xx-1520]=[22,47,59];M[(B>0)&(M[:,:,0]==22)]=[226,60,10]
 sheet.paste(Image.fromarray(M[55:116,30:266]).resize((472,122),Image.Resampling.NEAREST),(640,t))
 n=int(B[yy-950,xx-1520].sum())
 txt(1142,t+22,'Overlaps' if n else 'Clears',23,rust if n else teal,True)
 txt(1142,t+63,(f'{n} dark pixels inside' if n else ('%.1f px nearest distance'%nearest(distance_transform_edt(1-B),xx,yy))),20,gray)
txt(40,1581,'Blue marks excluded space. Orange marks overlap. All five placements align the left and bottom of the first d.',21,gray)
txt(40,1620,'L and R indicate the side of the drawing. Lower images are enlarged 2×. Numerical distances use original pixels at gray 125.',21,gray)
sheet.save('fit.jpg',quality=95,subsampling=0)
# Check blue pigment and alternate alignment. The colour rule ignores brown outlines and other marks.
m=np.asarray(I.crop((1520,950,1820,1130))).astype(int)
with open('sensitivity.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow('donor BminusR_gt5_px BminusR_gt10_px median_dx median_dy median_clearance_px'.split())
 def middle(spec):
  x,y,_,_=mask(spec,125)
  return np.median(np.column_stack((x,y))[x<spec[-1]],axis=0)
 target=(1560,1019,1600,1070,1600)
 for k,s in donors.items():
  pts=mask(s,125)
  xx,yy=delta(1569,1063,pts)
  dr=[]
  for t in (5,10):
   b,_=label(m[:,:,2]-m[:,:,0]>t,np.ones((3,3)))
   assert b[30,170]
   dr.append(round(nearest(distance_transform_edt(b!=b[30,170]),xx,yy),2))
  dx,dy=np.rint(middle(target)-middle(s)).astype(int)-([1569,1063]-np.array(pts[2:]))
  w.writerow([k,*dr,dx,dy,round(nearest(distance_transform_edt(1-B),xx+dx,yy+dy),2)])
