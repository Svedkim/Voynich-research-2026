"""Replay with python measure.py path/to/tiffs. Requires Pillow and NumPy."""
from pathlib import Path
import sys,csv,hashlib
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
root=Path(sys.argv[1])
pages={'18r':108,'18v':109,'20r':112,'20v':113,'21r':114,'21v':115,'23r':118,'23v':119}
images={}
with open('sources.sha256','w') as f:
 for k,n in pages.items():
    p=next(root.glob('*1006%d.tif'%n))
    print(hashlib.sha256(p.read_bytes()).hexdigest(),'  1006%d.tif'%n,sep='',file=f)
    images[k]=Image.open(p)
# Suffixes a and b are the two flower crossings in one row.
# Row number, estimated centre of facing sign bodies, left run end, right run start.
groups={
'18r':(1360,1950,[(1,503,1398,1950),(2,575,1390,1974),(3,637,1391,1965)]),
'20v':(1900,2170,[(7,1170,1887,2160)]),
'21v':(2200,2280,[(4,815,2203,2280)]),
'23ra':(820,1060,[(9,1009,878,996),(10,1075,815,1064)]),
'23rb':(1570,1820,[(8,946,1593,1790),(9,1019,1585,1820),(10,1086,1560,1810)]),
'23v':(1510,2090,[(2,587,1790,1910),(3,661,1800,1898),(4,740,1566,2080),(6,895,1620,1978),(7,966,1653,1985),(8,1040,1680,1993)])}
with open('edges.csv','w') as f:
 w=csv.writer(f)
 w.writerow('group row y left_end right_start text_gap half_height blue_minus_red blue_left blue_right blue_width left_clearance right_clearance'.split())
 for k,(lo,hi,rows) in groups.items():
    for r,y,l,u in rows:
     for h in [15,25,35]:
      zone=images[k[:3]].crop((lo,y-h,hi,y+h+1)).filter(ImageFilter.MedianFilter(3))
      a=np.asarray(zone,dtype=int)
      for t in (5,12,20):
       xs=np.flatnonzero(((a[:,:,2]-a[:,:,0]>=t)&(a[:,:,2]>a[:,:,1])).sum(axis=0)>=4)+lo
       data=[xs.min(),xs.max(),np.ptp(xs),xs.min()-l,u-xs.max()] if len(xs) else ['']*5
       w.writerow([k,r,y,l,u,u-l,h,t]+data)
font=lambda h:ImageFont.truetype('DejaVuSans.ttf',h)
canvas=Image.new('RGB',(1640,1250),'#faf8f1')
d=ImageDraw.Draw(canvas)
def panel(k,box,x,y,label):
 im=images[k[:3]].crop(box)
 canvas.paste(im,(x,y))
 d.text((x,y-39),label,font=font(24),fill='#13394b')
 for key in ([k] if k!='23r' else ['23ra','23rb']):
  for r,v,l,u in groups[key][2]:
   for e in (l,u):
    xx=x+e-box[0]
    yy=y+v-box[1]
    d.line((xx,yy-17,xx,yy+17),fill='white',width=6)
    d.line((xx,yy-17,xx,yy+17),fill='#b03136',width=3)
panel('23v',(1420,505,2260,1115),24,65,'f23v   Rows 2–4, 6–8   •   upper spike, side petals and lower tips')
panel('18r',(1280,393,2010,717),884,65,'f18r   Rows 1–3   •   broad flower head')
panel('20v',(1790,1065,2240,1285),884,455,'f20v   Row 7')
panel('21v',(2120,716,2340,936),1355,455,'f21v   Row 4')
panel('23r',(691,861,1951,1251),24,763,'f23r   Rows 8–10   •   the two flowers interrupt the writing at different heights')
d.multiline_text((1305,830),'Red ticks mark\nestimated edges\nof facing signs.\n\nThe same scale\nis used on each\npage.',font=font(23),fill='#13394b',spacing=7)
d.text((24,1184),'Yale University Library   •   Beinecke MS 408   •   native pixel crops   •   row numbers after ZL',font=font(23),fill='#13394b')
canvas.save('flowers.jpg',quality=94)
images['23v'].crop((1450,913,2470,1143)).save('dam.png')
canvas=Image.new('RGB',(1740,585),'#faf8f1')
d=ImageDraw.Draw(canvas)
for k,box,y,lab,a,b in [('18v',(1000,780,2640,995),50,'f18v.6   •   One uninterrupted row to the right of a flower',1959,2155),('23r',(680,915,2320,1130),342,'f23r.9   •   Middle of three runs, between two flowers',1255,1442)]:
 canvas.paste(images[k].crop(box),(50,y))
 d.text((50,y-39),lab,font=font(24),fill='#13394b')
 d.line((50+a-box[0],y+157,50+b-box[0],y+157),fill='white',width=8)
 d.line((50+a-box[0],y+157,50+b-box[0],y+157),fill='#a91932',width=4)
canvas.save('qokeees.jpg',quality=94)
