"""Run here with python compare.py TIFF_DIR PACK."""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys, csv, hashlib, re
p=Path(sys.argv[1])/'1006203.tif'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='c52444f1f8eead5b08080ec442979259542500cbb2ace7e2d75204111a7c360c'
img=Image.open(p)
raw=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources=raw.decode().split('===== BEGIN SOURCE: ')[1:6]
R=[dict(re.findall(r'^<(f72r[12]\.\d+),.Lz>[ \t]*(?:<![^>]+>)?(.+)$',s,re.M)) for s in sources]
G=(5158,1400);T=(3230,1380)
ink='#193343'; green='#00695f'; rust='#a44420';paper='#faf9f4';muted='#455969'
def label(d,x,y,s,n=20,c=ink,bold=False):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',n),fill=c,anchor='lt')
def plate(w,h,title,subtitle):
 im=Image.new('RGB',(w,h),paper);d=ImageDraw.Draw(im)
 label(d,35,25,title,36,ink,True); label(d,35,83,subtitle,22,muted)
 return im,d
def matrix(c,ang,r,w,h):
 a=np.radians(ang);co=np.cos(a);si=np.sin(a)
 return np.array([[co,-si,c[0]+(r+h/2)*si-w/2*co],[si,co,c[1]-(r+h/2)*co-w/2*si]])
def view(M):
 return img.transform(size,Image.Transform.AFFINE,tuple(M.flat),Image.Resampling.BICUBIC)
def put(M,pts):
 return np.array([M@np.array([x+.5,y+.5,1]) for x,y in pts])
def bear(c,P):
 x,y=(P-c).T
 return np.degrees(np.arctan2(x,-y))%360
# Each set gives hand picks on a native-scale rotated detail: mid-face, star centre, o, extreme end of label.
picks=[
 ('f72r1.8',T,122,760,[(246,163),(376,148),(363,235),(528,251)]),
 ('f72r2.7',G,312,750,[(217,176),(374,156),(296,259),(461,256)]),
 ('f72r1.16',T,157,439,[(197,221),(322,198),(392,234),(568,263)]),
 ('f72r2.12',G,66,744,[(278,206),(405,215),(331,299),(505,309)])]
size=(740,470)
im,d=plate(1580,1410,'Two inscriptions shared by Dark Taurus and Gemini','Each crop is rotated to bring the outside of its circle to the top. All four preserve the same pixel scale.')
with open('geometry.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['locus','cx','cy','rotation_cw_image_axes_deg','radius_px','point','scan_x','scan_y','deg_cw_from_top','radius_from_centre','bearing_in_40px_centre_disk_plus_minus'])
 for i,(loc,c,a,r,pts) in enumerate(picks):
  M=matrix(c,a,r,*size)
  pp=put(M,pts); ang=bear(c,pp)
  for k,q,t in zip(['face','star','o','end'],pp,ang):
   rho=np.linalg.norm(q-c)
   w.writerow([loc,*c,a,r,k,*np.round(q,1),round(t,2),round(rho,1),round(np.degrees(np.arcsin(40/rho)),2)])
  x=35+770*(i%2);y=186+600*(i//2)
  label(d,x,y-45,('Dark Taurus' if c==T else 'Gemini')+'   /   '+loc+'   /   '+R[0][loc],24,ink,True)
  im.paste(view(M),(x,y))
  u=x+pts[2][0];v=x+pts[3][0];h=y+max(b for _,b in pts[2:])+42
  d.line([(u,h-9),(u,h),(v,h),(v,h-9)],fill=green,width=4)
  label(d,x,y+486,'Face %.1f°      Star %.1f°      First loop %.1f°      End %.1f°'%tuple(ang),21,green,True)
  print(loc,ang.round(1))
label(d,35,1340,'Yale MS 408   /   1006203    •    Angles run clockwise from scan top. Brackets locate the two inscriptions. Bearings use manual picks.',20,muted)
im.save('labels.jpg',quality=93,subsampling=0)
with open('readings.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['site']+[s.split()[0] for s in sources])
 for l in R[0]:w.writerow([l]+[x.get(l,'') for x in R])
# Start at first complete Gemini label in ZL and follow all sixteen drawn figures.
# Crop rotation, face and local-left hand positions in the 450x430 rotated crops.
figs=[
(301,(230,129),(95,215)),(326,(235,149),(194,264)),(352,(242,158),(165,288)),
(10,(234,166),(207,252)),(32,(230,171),(216,344)),(58,(243,178),(117,247)),
(89,(234,193),(174,342)),(124,(226,141),(195,275)),(154,(232,112),(199,265)),
(184,(235,96),(210,213)),(203,(238,94),(155,231)),(222,(235,108),(181,228)),
(238,(218,113),(191,242)),(253,(224,138),(167,247)),(268,(220,165),(156,263)),(282,(220,127),(182,279))]
def extent(c,p):
 a=np.radians(bear(c,p)[0])
 return np.dot(p[0]-p[1],[np.cos(a),np.sin(a)])
size=(450,430)
im,d=plate(1588,1850,'Gemini    /    Sixteen figures, fifteen label records','Clockwise from f72r2.7. Each value gives the sideways distance from face to hand on the left in this local view, in scan pixels.')
with open('figures.csv','w') as f:
 w=csv.writer(f);w.writerow(['number','ZL_locus','ZL_text','rotation','face_x','face_y','hand_x','hand_y','face_deg','sideways_px','min_grid','max_grid'])
 for i,(a,face,hand) in enumerate(figs):
  loc='f72r2.'+str(7+i-int(i>13)) if i!=13 else ''
  M=matrix(G,a,735,*size);p=put(M,[face,hand]);b=bear(G,p)[0]
  spread=extent(G,p); grid=[extent((G[0]+x,G[1]+y),p) for x in [-40,0,40] for y in [-40,0,40]]
  w.writerow([i+1,loc,R[0].get(loc,''),a,*np.round(p.flatten(),1),round(b,1),round(spread,1),round(min(grid),1),round(max(grid),1)])
  u=34+(i%4)*385;v=164+(i//4)*401
  crop=view(M);dr=ImageDraw.Draw(crop);col=green if i in [0,5] else muted
  for x,y in [face,hand]:dr.ellipse((x-11,y-11,x+11,y+11),outline=col,width=3)
  im.paste(crop.resize((360,344),Image.Resampling.LANCZOS),(u,v))
  label(d,u,v-33,(loc+'   '+R[0][loc] if loc else 'No ZL label')+'   /   '+str(round(spread))+' px',19,col,True)
label(d,34,1771,'Teal marks the two labels also found on Dark Taurus. Circle marks are approximate. No label-to-figure connector is assumed.',20,muted)
label(d,34,1809,'Yale MS 408   /   1006203    •    Projected offsets are measured on the tangent to the circle at the centre of each face.',18,muted)
im.save('figures.jpg',quality=91,subsampling=0)
from scipy.ndimage import map_coordinates
im,d=plate(1610,1840,'Gemini    /    Where does the sequence skip a figure?','Each tick follows a face. Read clockwise from the upper left. The ends of successive strips overlap by 20°.')
for i,s in enumerate([290,380,470,560]):
 y=168+408*i;t=np.radians(s+np.arange(1540)/14);r=np.arange(915,570,-1)[:,None]
 xx=G[0]+r*np.sin(t);yy=G[1]-r*np.cos(t)
 x0=int(xx.min())-2;y0=int(yy.min())-2
 a=np.asarray(img.crop((x0,y0,int(xx.max())+3,int(yy.max())+3)).convert('RGB'))
 im.paste(Image.fromarray(np.stack([map_coordinates(b,[yy-y0,xx-x0],order=1) for b in a.transpose(2,0,1)],axis=-1)),(35,y))
 for j,(u,fc,ha) in enumerate(figs):
  val=bear(G,put(matrix(G,u,735,450,430),[fc]))[0]
  off=(val-s)%360
  if off<4 or off>106:continue
  x=35+round(off*14)
  loc='f72r2.'+str(7+j-int(j>13)) if j!=13 else ''
  name='.'+loc.split('.')[-1]+'   '+R[0][loc] if loc else 'No record'
  col=rust if j in [7,13] else green if j in [0,5] else ink
  d.text((x,y-32),name,font=ImageFont.truetype('DejaVuSans-Bold.ttf',18),fill=col,anchor='mt')
  d.line((x,y-10,x,y+9),fill=col,width=3)
label(d,35,1771,'Yale 1006203   /   Each caption follows the ZL label order with the gap after .19. The photograph shows no clear raised star at .14.',20,muted)
im.save('order.jpg',quality=90,subsampling=0)
