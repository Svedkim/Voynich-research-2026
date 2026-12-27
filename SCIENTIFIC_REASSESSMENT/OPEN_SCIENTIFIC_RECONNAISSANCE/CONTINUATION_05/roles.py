"""Run in this directory with PACK TIFF_DIRECTORY. All hand picks are initial loops."""
from read import *
from PIL import Image,ImageDraw,ImageFont
from math import *
from functools import lru_cache
import numpy as np
from scipy.ndimage import map_coordinates
pages="f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v".split()
def panel(l):return l.split('.')[0]
def tok(s):
 return re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',re.sub('<![^>]*>','',s)).replace(',','').replace('{','').replace('}','').strip().split('.')
def loci(src,kind):
 return {l:tok(t) for l,t in get(src,kind).items() if panel(l) in pages}
L,C=loci(sources[0],'Lz'),loci(sources[0],'Cc')
with open('label_ring.csv','w') as f:
 w=csv.writer(f);w.writerow(['label','label_index','common_ZL','ring','ring_index'])
 for l,g in L.items():
  for j,v in enumerate(g,1):
   for r,h in C.items():
    if panel(l)==panel(r) and v.isalpha():
     for k,u in enumerate(h,1):
      if v==u:w.writerow([l,j,v,r,k])
with open('labels.csv','w') as f:
 w=csv.writer(f);w.writerow(['whole_label_ZL','loci'])
 for g in dict.fromkeys(map(tuple,L.values())):
  hits=[l for l,h in L.items() if tuple(h)==g]
  if len(hits)>1 and all(v.isalpha() for v in g):w.writerow(['.'.join(g),' '.join(hits)])
with open('variants.csv','w') as f:
 w=csv.writer(f);w.writerow(['source','locus','kind','raw'])
 for src in sources:
  for kind in ['Cc','Lz']:
   for l,s in get(src,kind).items():
    if panel(l) in pages and (l in 'f71r.2 f71r.12 f71r.15 f71r.18 f71v.7 f71v.18 f72r1.9 f72r1.12 f72r1.18 f72v3.1 f72v3.20'.split() or ('okcos' if src==sources[3] else 'oteos') in tok(s)):w.writerow([src.split()[0],l,kind,s])
print('Lz Cc',len(L),len(C))
centres={'f71r':(1006202,1280,1760),'f71v':(1006203,1425,1420),'f72r1':(1006203,3230,1380),'f72v3':(1006204,2280,1770)}
# sequence on each panel, in the same order as the plates
pts=[('f71r.2',1,454,1247),('f71r.12',2,714,1250),('f71r.15',1,1760,2048),('f71r.18',1,1051,1552),
 ('f71v.7',1,2164,1669),('f71v.18',3,1644,1279),('f72r1.9',1,3406,2124),('f72r1.12',7,3148,809),('f72r1.12',9,3498,868),('f72r1.18',11,2999,1510),
 ('f72v3.1',5,1284,1054),('f72v3.20',9,2211,877)]
def deg(i,dx=0,dy=0):
 l,j,x,y=pts[i];n,cx,cy=centres[panel(l)]
 return degrees(atan2(x-cx-dx,cy+dy-y))%360
def gap(i,j,dx=0,dy=0):
 return abs((deg(j,dx,dy)-deg(i,dx,dy)+180)%360-180)
with open('angles.csv','w') as f:
 w=csv.writer(f);w.writerow('locus index ZL role Yale cx cy x y deg'.split())
 for i,(l,j,x,y) in enumerate(pts):
  w.writerow([l,j,(L|C)[l][j-1],'label' if l in L else 'ring',*centres[panel(l)],x,y,round(deg(i),2)])
with open('separation.csv','w') as f:
 w=csv.writer(f);w.writerow('first index second index distance min_grid max_grid'.split())
 for i,j in [(0,1),(2,3),(4,5),(6,7),(6,8),(6,9),(10,11)]:
  shifts=[gap(i,j,x,y) for x,y in itertools.product(range(-40,41,5),repeat=2)]
  w.writerow([*pts[i][:2],*pts[j][:2],*[round(v,2)for v in (gap(i,j),min(shifts),max(shifts))]])
ink='#152d40';navy='#183246';teal='#006e68';rust='#9b3c19';paper='#faf9f5';gray='#4a6572'
def label(d,x,y,t,size=20,c=ink,b=False,anchor='la'):
 d.text((x,y),t,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size),fill=c,anchor=anchor)
@lru_cache(3)
def scan(n):return Image.open(Path(sys.argv[2])/f'{n}.tif')
def crop(i,w=400,h=122):
 l,_,x,y=pts[i];a=radians(deg(i));n=centres[panel(l)][0]
 yy,xx=np.indices((h,w));xx=xx-90;yy=yy-62
 p=np.asarray(scan(n).crop((x-350,y-350,x+350,y+350)))
 return Image.fromarray(np.stack([map_coordinates(ch,[350+xx*sin(a)+yy*cos(a),350+xx*cos(a)-yy*sin(a)],order=1) for ch in p.transpose(2,0,1)],axis=-1))
def detail(d,im,i,x,y,info):
 l,j,u,v=pts[i];col=teal if l in L else rust
 label(d,x,y,info,20,col,True)
 label(d,x,y+32,f'{l}    •    {deg(i):.1f}°',20,gray)
 im.paste(crop(i),(x,y+70))
 d.polygon([(x+82,y+61),(x+98,y+61),(x+90,y+71)],fill=col)
 d.polygon([(x+82,y+201),(x+98,y+201),(x+90,y+191)],fill=col)
def aries():
 im=Image.new('RGB',(1420,1100),paper);d=ImageDraw.Draw(im)
 label(d,36,25,'Light Aries    /    Two ways a label recurs on a ring',37,ink,True)
 label(d,36,87,'Initial loops in the original scan. The second pair agrees in four renderings. GC distinguishes its two forms.',23,gray)
 im.paste(scan(1006202).crop((0,480,2560,3040)).resize((896,896)),(34,145))
 for i in [0,1,2,3]:
  l,j,u,v=pts[i];x=34+round(.35*u);y=145+round(.35*(v-480));col=teal if l in L else rust
  d.ellipse((x-11,y-11,x+11,y+11),outline=col,width=4)
  a,b=[(-27,-27),(30,-31),(34,25),(-29,-28)][i]
  d.ellipse((x+a-15,y+b-15,x+a+15,y+b+15),fill=col)
  label(d,x+a,y+b,str(i+1),18,'white',True,'mm')
  detail(d,im,i,967,148+i*225,['1   Label   /   oteos','2   Ring   /   oteos','3   Label   /   oteeol','4   Ring   /   oteeol'][i])
 label(d,34,1054,'Yale 1006202   •   Right details rotated locally at native scale. Triangles point to the opening o.',21,gray)
 im.save('light_aries.jpg',quality=93,subsampling=0)
def taurus():
 im=Image.new('RGB',(1430,1190),paper);d=ImageDraw.Draw(im)
 label(d,32,25,'Taurus    /    Where does otaiin go?',37,ink,True)
 label(d,32,85,'All label and ring occurrences on both panels. Green indicates a label. Rust indicates running text.',23,gray)
 for j,p in enumerate(['f71v','f72r1']):
  n,cx,cy=centres[p];x=37+702*j
  label(d,x,148,['Light Taurus   /   f71v','Dark Taurus   /   f72r1'][j],24,ink,True)
  im.paste(scan(n).crop((cx-1000,cy-1000,cx+1000,cy+1000)).resize((650,650)),(x,193))
  for i in ([4,5] if j==0 else [6,7,8,9]):
   l,k,u,v=pts[i];X=x+325+round(.325*(u-cx));Y=518+round(.325*(v-cy));col=teal if l in L else rust
   d.ellipse((X-10,Y-10,X+10,Y+10),outline=col,width=4)
   a=32 if u>=cx else -32;b=21 if v>=cy else -21
   d.ellipse((X+a-14,Y+b-14,X+a+14,Y+b+14),fill=col);label(d,X+a,Y+b,str(i-3),17,'white',True,'mm')
 for j in range(6):
  x=32+465*(j%3);y=877+137*(j//3);i=j+4
  label(d,x,y,f'{j+1}   {pts[i][0]}    /    {deg(i):.1f}°',21,teal if j in (0,2) else rust,True)
  im.paste(crop(i,410,94),(x,y+31))
  d.polygon([(x+82,y+24),(x+98,y+24),(x+90,y+34)],fill=teal if j in (0,2) else rust)
 label(d,32,1150,'Yale 1006203   •   All six details are rotated at native scale. Angles run clockwise from the top of the scan.',20,gray)
 im.save('taurus.jpg',quality=94,subsampling=0)
aries();taurus()
im=Image.new('RGB',(962,365),paper);d=ImageDraw.Draw(im)
label(d,32,25,'Leo    /    A second reading changes the inventory',30,ink,True)
for i in (10,11):detail(d,im,i,32+468*(i-10),92,['Outer   /   oteos','Inner   /   oteor or oteos'][i-10])
label(d,32,319,'Yale 1006204    •    The inner final sign is disputed. The next group reads aiin.',20,gray)
im.save('leo.jpg',quality=95)
