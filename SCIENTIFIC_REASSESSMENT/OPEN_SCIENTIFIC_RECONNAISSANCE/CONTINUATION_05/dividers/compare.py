"""Run from this directory with the TIFF directory as argument."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,csv,math
from hashlib import sha256
import numpy as np
from scipy.ndimage import map_coordinates

def polar(im,centre,ang0,ang1,r0,r1,k):
    x0,y0=centre
    a=np.deg2rad(ang0+np.arange(round((ang1-ang0)*k))/k)
    r=np.arange(r1,r0,-1)[:,None]
    x=x0+r*np.sin(a)
    y=y0-r*np.cos(a)
    left=int(x.min())-2; top=int(y.min())-2
    photo=np.asarray(im.crop((left,top,int(x.max())+4,int(y.max())+4)).convert('RGB'))
    out=np.stack([map_coordinates(z,[y-top,x-left],order=1) for z in photo.transpose(2,0,1)],axis=-1)
    return Image.fromarray(out)

imgs={}
centres={1006202:(1280,1760),1006205:(1645,1695)}
for n in centres:
    path=Path(sys.argv[1])/f'{n}.tif'
    print(n,sha256(path.read_bytes()).hexdigest())
    imgs[n]=Image.open(path)
places=['outer box preceding edge','outer box clockwise edge','olkeeody','raised star','face','label oteos','middle box preceding edge','middle box clockwise edge','oteody','middle oteos','oteeol','transverse stripe','otar,ar']
rows=['f71r.1']*3+['f71r.2']*3+['f71r.12']*4+['f71r.18']+['f72v1.22']*2
points=[(219,1292),(284,1152),(325,1106),(353,1227),(311,1405),(454,1247),(541,1553),(578,1440),(608,1413),(714,1250),(1051,1552),(1016,1910),(1025,1865)]
def img(i): return 1006202 if i<11 else 1006205
def angle(i,dx=0,dy=0):
    cx,cy=centres[img(i)]
    x,y=points[i]
    return math.degrees(math.atan2(x-cx-dx,cy+dy-y))%360
with open('picks.csv','w')as f:
    w=csv.writer(f)
    w.writerow('id tiff row point x y cx cy deg'.split())
    for i,p in enumerate(points):
        w.writerow([i,img(i),rows[i],places[i],*p,*centres[img(i)],round(angle(i),2)])
with open('changes.csv','w')as f:
    w=csv.writer(f)
    w.writerow('source destination delta_deg min_deg max_deg'.split())
    for a,b in [(1,2),(7,8),(11,12),(1,7),(2,8),(5,9),(1,5),(9,10),(3,5),(4,5),(4,3)]:
        ds=[angle(b,x,y)-angle(a,x,y)for x in range(-40,41)for y in range(-40,41)]
        w.writerow([a,b,round(angle(b)-angle(a),2),round(min(ds),2),round(max(ds),2)])

ink='#112f42';teal='#00695c';brown='#9c3f18';muted='#475e6a'
sheet=Image.new('RGB',(1560,1460),'#faf9f5')
d=ImageDraw.Draw(sheet)
def label(x,y,s,n=21,c=ink,b=False,anchor='la'):
    d.text((x,y),s,fill=c,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n),anchor=anchor)
label(36,24,'Light Aries    /    Two boxes beside one figure',39,ink,True)
label(36,90,'Angle increases clockwise from scan top. The upper box borders a star, the lower one abuts the blue-striped tub.',23,muted)
x0=330; k=18; start=267; stop=333
def at(i):return round(x0+k*(angle(i)-start))
for t in range(270,333,5):
    x=x0+(t-start)*k
    label(x,154,str(t)+'°',19,muted,False,'mm')
    d.line((x,167,x,178),fill=muted,width=2)
y=186
for lo,hi,scale,a,b in [(685,1240,1,0,1),(185,438,0.79,6,7)]:
    strip=polar(imgs[1006202],centres[1006202],start,stop,lo,hi,k)
    sheet.paste(strip.resize((strip.width,round(strip.height*scale))), (x0,y))
    y+=round(strip.height*scale)+19
for i,j,y in [(0,1,183),(6,7,743)]:
    d.line([(at(i),y),(at(j),y)],fill=brown,width=5)
for i,y in [(2,183),(5,470),(8,739),(9,739),(10,958)]:
    x=at(i)
    sign=1 if i==2 else -1
    if i==5:y=505
    d.polygon([(x-8,y),(x+8,y),(x,y+sign*15)],fill=teal)
for cy,a,b in [(232,'Outer • f71r.1','olkeeody   304.4°'),(441,'Label • f71r.2','oteos   301.8°'),(631,'Middle • f71r.12','oteody   297.3°'),(822,'Inner • f71r.18','oteeol   312.2°')]:
    label(35,cy,a,24,ink,True)
    label(35,cy+39,b,23,teal)
label(35,709,'oteos   312.0°',23,teal)
label(35,962,'Rust bars mark the patterned boxes. Teal pointers give bearings of initial loops. The inner strip is stretched horizontally.',21,muted)
d.line((35,1010,1518,1010),fill='#bfd0cb',width=2)
label(35,1030,'Align each clockwise edge and inspect the next group',29,ink,True)
for j,(edge,loop,title,r) in enumerate([(1,2,'Aries • outer',1160),(7,8,'Aries • middle',770),(11,12,'Libra • middle',650)]):
    x=36+500*j; y=1140; k=16
    label(x,1092,title,24,ink,True)
    a=angle(edge)
    shot=polar(imgs[img(edge)],centres[img(edge)],a-12,a+17,r-85,r+85,k)
    sheet.paste(shot,(x,y))
    t=x+12*k
    d.line((t,y-13,t,y+6),fill=brown,width=5)
    m=round(t+(angle(loop)-a)*k)
    d.polygon([(m-8,y+177),(m+8,y+177),(m,y+162)],fill=teal)
    label(x,1330,places[loop]+'    +%.1f°'%(angle(loop)-a),23,teal,True)
label(35,1400,'Beinecke MS 408    /    Yale 1006202 and 1006205. Libra has a single transverse line. These offsets use the edge and loop centres.',20,muted)
sheet.save('boxes.jpg',quality=94,subsampling=0)

# Local x positions in the three 120-degree strips, in 12 columns per degree.
# The last value of each tuple uses the centre of the initial o, except .9 (ch).
marks=[(4,85,136),(5,460,499),(6,896,881),(7,1241,1289),
       (8,316,342),(9,753,782),(10,1235,1266),(11,316,336),(2,720,742),(3,1171,1194)]
texts=['oteos.arar','okldam','oteoaldy','oteolar','okeoaly','otaleky','otalsar','cheary','oteotey.rary','otalaly']
sheet=Image.new('RGB',(1584,1410),'#faf9f5')
d=ImageDraw.Draw(sheet)
label(40,22,'Where do the other nine labels begin?',38,ink,True)
label(40,82,'Light Aries    /    All ten outer stars and the adjacent labels, clockwise from scan top. Each strip covers 120°.',23,muted)
with open('stars.csv','w')as f:
    w=csv.writer(f)
    w.writerow('row ZL origin_deg star_col label_col star_deg label_deg offset_deg'.split())
    for j in range(3):
        x0=72; y=171+j*400; ax=120*j
        strip=polar(imgs[1006202],centres[1006202],ax,ax+120,840,1200,12)
        sheet.paste(strip,(x0,y))
        for a in range(0,121,10):
            x=x0+12*a
            label(x,y-18,str(ax+a)+'°',18,muted,False,'mm')
            d.line((x,y-5,x,y+3),fill=muted,width=2)
        for index,(n,st,lo) in enumerate(marks):
            if (0 if index<4 else 1 if index<7 else 2)!=j: continue
            for col,colr,yy,direction in [(st,brown,y,1),(lo,teal,y+360,-1)]:
                x=col+x0
                d.polygon([(x-9,yy),(x+9,yy),(x,yy+direction*16)],fill=colr)
            a,b=ax+st/12,ax+lo/12
            w.writerow(['f71r.'+str(n),texts[n-2],ax,st,lo,round(a,2),round(b,2),round(b-a,2)])
            x=x0+lo
            title=f'.{n}    {b-a:+.1f}°'
            d.rounded_rectangle((x-78,y+302,x+78,y+338),radius=7,fill=teal if n==2 else '#faf9f5')
            label(x,y+319,title,19,'white' if n==2 else ink,True,'mm')
label(40,1360,'Rust marks the star. Teal marks the opening sign. Offsets compare their bearings. Figure-label assignments follow the ZL order.',20,muted)
sheet.save('stars.jpg',quality=92,subsampling=0)
