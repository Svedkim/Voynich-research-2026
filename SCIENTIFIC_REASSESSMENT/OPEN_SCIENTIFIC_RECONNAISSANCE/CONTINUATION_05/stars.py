from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import map_coordinates
panels=[('Light Aries',2,1280,1760,1180,301.84),('Gemini',3,5158,1400,890,298.9),('Leo',4,2280,1770,1220,305.7),('Virgo',4,4620,1780,1120,301.6),('Libra',5,1645,1695,1170,290.9),('Scorpio',6,1264,1716,970,291.6),('Other Libra',5,1645,1695,1170,27.7)]
def arc(p):
 name,n,cx,cy,r,a=p
 y,x=np.indices((390,1200)); t=np.deg2rad(a+(x-600)/20)
 X=cx+(r+95-y)*np.sin(t);Y=cy-(r+95-y)*np.cos(t)
 x0,y0=int(X.min())-3,int(Y.min())-3
 with Image.open(Path(sys.argv[1])/f"100620{n}.tif") as im:
  pixels=np.asarray(im.crop((x0,y0,int(X.max())+4,int(Y.max())+4)))
  return Image.fromarray(np.stack([map_coordinates(ch,[Y-y0,X-x0],order=1) for ch in pixels.transpose(2,0,1)],axis=-1))
from PIL import ImageFont
import sys,csv
from pathlib import Path
# Hand-picked star centres in the unfolded strips, 20 px per degree.
picks=[[(563,205)],[(868,153)],[(453,198)],[(738,202)],[(643,184)],[(560,156)],[(440,178),(777,190)]]
im=Image.new('RGB',(1280,1800),'#faf9f5');d=ImageDraw.Draw(im)
def text(x,y,s,z=20,c='#183246',b=False):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',z),fill=c)
green='#006a65';rust='#a13812'
text(32,21,'Does the opening follow a star?',36,b=True)
text(32,79,'Green marks the initial loop. Orange marks a nearby star centre. All strips run clockwise from left to right.',21)
text(32,114,'Positive offsets put the opening after the star. The second Libra copy lies between two roughly equidistant stars.',20)
for j in range(-20,21,5):
 x=784+20*j;text(x-12,162,f'{j}°',17)
with open('stars.csv','w') as out:
 w=csv.writer(out);w.writerow('panel Yale cx cy radius initial_deg star_x_strip star_y_strip star_deg initial_minus_star_deg'.split())
 for i,p in enumerate(panels):
  name,n,cx,cy,r,a=p
  top=202+218*i;lo=147 if i==0 else 27
  im.paste(arc(p).crop((140,lo,1060,lo+197)),(324,top))
  text(30,top+20,name,25,b=True)
  text(30,top+65,('Label' if not i else 'Ring')+f'   {a:.1f}°',20,green)
  for x in range(384,1185,100):d.line((x,top,x,top+8),'#233648',2)
  d.polygon([(774,top),(794,top),(784,top+21)],green)
  offsets=[]
  for x,y in picks[i]:
   off=(600-x)/20
   w.writerow([name,1006200+n,cx,cy,r,a,x,y,round(a-off,2),off])
   offsets.append(f'{off:+.1f}°')
   X=x+184;Y=y+top-lo
   if i==0:d.line((X,top+2,X,Y-18),rust,3);d.polygon([(X-7,Y-20),(X+7,Y-20),(X,Y-7)],rust)
   else:d.line((X,top+196,X,Y+18),rust,3);d.polygon([(X-7,Y+20),(X+7,Y+20),(X,Y+7)],rust)
  text(30,top+110,'  /  '.join(offsets),22,rust,True)
text(30,1740,'Yale MS 408    •    Angular strips, 20 pixels per degree. On Light Aries the star is outside the label. For rings look inward.',19)
im.save('stars.jpg',quality=92,subsampling=0)
