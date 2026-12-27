"""Run inside CONTINUATION_01/angles. See README.md for the two arguments.
The adjacent round-one scripts supply the original text selection and marks.
"""
import csv, sys, re
from pathlib import Path
from math import atan2, degrees, cos, sin, radians, dist, tan
from itertools import product
from hashlib import sha256
from PIL import Image, ImageFont, ImageDraw
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'rings'))
from sector import extract,tokens,pages,hits,inner,bearing
from taurus import rows
from strips import band,grid

def read(name):
 with open(name) as f:return list(csv.DictReader(f))
def angle(pos,ctr):
 return degrees(atan2(pos[0]-ctr[0],ctr[1]-pos[1]))%360
def wrap(a):return (a+180)%360-180
def polar(center,a,r):return (center[0]+sin(radians(a))*r,center[1]-cos(radians(a))*r)
def pt(pair,coords):return tuple(float(pair[t]) for t in coords.split())
def photo(num):
 p,=root.glob('*'+str(num)+'.tif')
 return Image.open(p).convert('RGB')
def font(n,b=False):return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
navy='#132f40'; bg='#f6f5ef'; ochre='#a53719'; green='#006963'; gray='#3c5462'
def line(draw,ends,color,w):
 draw.line(ends,fill='white',width=w+2)
 draw.line(ends,fill=color,width=w)
def ring(draw,p,color,r=7):
 x,y=p
 draw.ellipse((x-r,y-r,x+r,y+r),outline='white',width=4)
 draw.ellipse((x-r+1,y-r+1,x+r-1,y+r-1),outline=color,width=2)
def tangent(pic,center,theta,w,h,s):
 # Rotate only. Map output to source samples with no polar stretching.
 u=cos(radians(theta))/s
 v=sin(radians(theta))/s
 return pic.transform((w,h),Image.Transform.AFFINE,
 (u,-v,center[0]-u*w/2+v*h/2,v,u,center[1]-v*w/2-u*h/2),resample=Image.Resampling.BICUBIC)
def parse(pack):
 data=pack.read_bytes()
 assert sha256(data).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
 for j,seg in enumerate(data.decode().split('===== BEGIN SOURCE: ')[1:6]):
    r=extract(seg)
    tt=[tokens(r[k]) for k in ('f71v.1','f72r1.1')]
    print(seg.split()[0],'|',' | '.join(r[k] for k in ('f71v.1','f72r1.1')))
    print('Pisces',re.search(r'^<f70v2\.32,.Cc>\s+(.*)',seg,re.M)[1])
    if j==0:
        assert sorted(set(tt[0])&set(tt[1]))==['aiin','al','cheol','okeodaly','oteey']
        for t in sorted(set(tt[0])&set(tt[1])):
            print(t,[[i+1 for i,x in enumerate(q) if x==t] for q in tt])
        assert [tokens(r[k])[i-1] for k,i,x,y in checks[:4]]==['cheol']*2+['okeodaly']*2
        assert tokens(re.search(r'^<f70v2\.32,.Cc>\s+(.*)',seg,re.M)[1])[17:19]==['oteos','aiin']

# Extra locations picked on the full-resolution images. All other first signs inherit round-one marks.
checks=[('f71v.1',19,2180,1936),('f72r1.1',4,3172,492),
        ('f71v.1',28,929,2187),('f72r1.1',10,3858,749),
        ('f70v2.32',18,1646,2153),inner,hits[0]]
a_points=[r[2:] for r in rows[:2]]
o_points=[(1879,625),(3518,537)]
seq=['Taurus I','Taurus II']
land=read('../frame/landmarks.csv')
grounds=[next(k for k in land if k['diagram']==s and k['feature']=='ground') for s in seq]
sens=read('../frame/sensitivity.csv')
faces=read('../wheel/outer_points.csv')
centers=[pt(next(r for r in read('../frame/ring_fits.csv') if r['diagram']==s and r['contour']=='outer'),'center_x center_y') for s in seq]
g=[float(p['bearing_cw_deg']) for p in grounds]
a=[angle(p,c) for p,c in zip(a_points,centers)]
o=[angle(p,c) for p,c in zip(o_points,centers)]
def numbers():
 def show(label,ls):
    print('%-28s %7.2f %7.2f   %+7.2f   %+7.2f'%(label,*ls,wrap(ls[1]-ls[0]),wrap(a[1]-a[0]-(ls[1]-ls[0]))))
 print('Light | dark | dark minus light | change in first-a position after alignment (fitted centers)')
 show('scan up',[0,0])
 show('first a, original centers',[bearing(r) for r in rows[:2]])
 show('first a, fitted centers',a)
 show('first o, fitted centers',o)
 show('ground',g)
 show('feet',[float(r['bearing_cw_deg']) for r in land if r['diagram'] in seq and r['feature']=='foot'])
 for rule in ['green_columns_all','green_columns_left','green_columns_right','toward_outer_center','other_hindfoot','back_outline']:
    show(rule,[float(r['bearing_cw_deg']) for r in sens if r['diagram'] in seq and r['diagnostic']==rule])
 for j in ('1','2'):
    for label in ['face','star']:
        show(label+' '+j,[float(r[label+'_deg']) for r in faces if r['index_cw']==j])
 print('First a minus ground:',[round(wrap(t-z),3) for t,z in zip(a,g)])
 print('First o minus ground:',[round(wrap(t-z),3) for t,z in zip(o,g)])
 print('Using the other round-one dark a pick (3456,519):',angle((3456,519),centers[1]))
 limits=[]
 for p,c in zip(a_points,centers):
    choices=[angle(p,(c[0]+i,c[1]+j)) for i,j in product((-40,0,40),repeat=2)]
    limits.append(choices)
    print('First a fitted center offsets -40,0,40 per axis:',min(choices),max(choices))
 residual=[wrap(v-u-(g[1]-g[0])) for u,v in product(*limits)]
 print('Range of cross-panel disagreement after ground adjustment on this grid:',min(residual),max(residual))
 for r in checks+rows[2:]:
    print('Check',r,'round-one center',round(bearing(r),2))
 for r in hits:print('Sector',r,round(bearing(r),2))
def plate():
 im=photo(1006203)
 z=Image.new('RGB',(1560,1530),bg);d=ImageDraw.Draw(z)
 d.text((32,20),'Taurus   /   Where does al.oteey fall?',font=font(40,True),fill=navy)
 d.text((34,84),'Both views keep the page upright. Arrows use the medallion centers. The close views preserve the ink.',font=font(24),fill=gray)
 for i,c in enumerate(centers):
    x=32+760*i; y=193
    d.text((x,140),['f71v    Light Taurus','f72r1    Dark Taurus'][i],font=font(28,True),fill=navy)
    x0=round(c[0])-474;y0=round(c[1])-1055
    panel=im.crop((x0,y0,x0+1210,y0+1400)).resize((726,840),Image.Resampling.LANCZOS)
    z.paste(panel,(x,y))
    def mapped(p):return (x+0.60*(p[0]-x0),y+0.60*(p[1]-y0))
    def guide(theta,tone,distance):
        head=polar(c,theta,distance)
        line(d,[mapped(c),mapped(head)],tone,3)
        d.polygon([mapped(head),mapped(polar(c,theta-0.65,distance-28)),mapped(polar(c,theta+0.65,distance-28))],fill=tone)
    for b in ['ax ay','bx by']:ring(d,mapped(pt(grounds[i],b)),green)
    line(d,[mapped(pt(grounds[i],s)) for s in ['ax ay','bx by']],green,3)
    guide(g[i],green,dist(c,o_points[i])-39)
    guide(a[i],ochre,dist(c,a_points[i])-35)
    ring(d,mapped(c),navy)
    for j in ['1','2']:
        r=next(b for b in faces if b['index_cw']==j and b['panel']=='LR'[i])
        for key in ['face','star']:
            u,v=mapped(pt(r,key+'_x '+key+'_y'))
            ring(d,(u,v),navy,11)
    d.text((x,1053),'First a    %.1f°'%a[i],font=font(26,True),fill=ochre)
    d.text((x+274,1053),'Ground normal    %.1f°'%g[i],font=font(26,True),fill=green)
    d.text((x,1102),'Difference    %+.1f°           First o    %.1f°'%(wrap(a[i]-g[i]),o[i]),font=font(23),fill=navy)
    # A rotated tangent view centered on the measured a-to-first-o interval plus the remaining letters
    mid=polar(c,a[i]+6.5,dist(c,o_points[i]))
    crop=tangent(im,mid,a[i]+6.5,726,235,2.45)
    z.paste(crop,(x,1154))
    for theta,tone in [(a[i],ochre),(g[i],green)]:
        at=x+363+round(dist(mid,c)*2.45*tan(radians(theta-a[i]-6.5)))
        d.polygon([(at-10,1160),(at+10,1160),(at,1184)],fill=tone,outline='white')
 d.text((32,1418),'Blue circles locate the first two faces and their stars, another plausible reference for the writing.',font=font(24),fill=navy)
 d.text((32,1462),'Lower pointers show the two directions at the text radius. Yale, Beinecke MS 408, image 1006203.',font=font(22),fill=gray)
 z.save('bulls.jpg',quality=94,subsampling=0)
def contrary():
 z=Image.new('RGB',(1550,1320),bg);d=ImageDraw.Draw(z)
 d.text((30,18),'What does not travel together?',font=font(38,True),fill=navy)
 d.text((30,80),'Each pointer locates the first sign. Bearings use the first report’s centers. Views are rotated for reading.',font=font(24),fill=gray)
 for i,r in enumerate(checks):
    k,j,b,h=r; oid,cx,cy,_,_=pages[k.split('.')[0]]
    if i<4:x=30+750*(i%2);y=191+(i//2)*262
    elif i<6:x=30+750*(i%2);y=834
    else:x=30;y=1093
    if i==4:d.text((30,686),'The same two groups on three different circles',font=font(30,True),fill=navy)
    theta=bearing(r)
    tag=['cheol','cheol','okeodaly','okeodaly','oteos.aiin','oteos.aiin','oteos.aiin'][i]
    text=('%s    ·    %s    ·    %.1f°'%(k,tag,theta))
    d.text((x,y-43),text,font=font(24,True),fill=navy)
    # Approximate tangent rotation. Inner rings curve appreciably across the crop.
    t=theta+(22 if i==5 else 10 if i==4 else 0)
    p=(b+96*cos(radians(t)),h+96*sin(radians(t)))
    v=tangent(photo(oid),p,t,734,199,1.83)
    z.paste(v,(x,y))
    u=x+191
    d.polygon([(u-10,y+21),(u+10,y+21),(u,y+46)],fill=green,outline='white')
 d.text((803,1128),'Pisces and dark Taurus use inner inscriptions.\nGemini uses the outer one. The small radii\nmake the two inner lines curve strongly.',fill=gray,font=font(24),spacing=11)
 z.save('contrasts.jpg',quality=94,subsampling=0)
if __name__=='__main__':
 root=Path(sys.argv[2])
 parse(Path(sys.argv[1]));numbers();plate();contrary()
 for p,off,l in [('f72r1',217,'U'),('f71v',69,'V')]:
    grid(band(root,p,off,890),l).save(l+'.jpg',quality=90)
