"""Run in this folder with python wheels.py PACK TIFF_DIRECTORY > measurements.txt.
No image registration. Point choices are inputs, including the two independent CSVs.
"""
import csv, hashlib, math, re, sys
from pathlib import Path
from itertools import product
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import map_coordinates

pack=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
hashes={
 201:'c0d46903f75956ce8b7c169c7e94bac19707f45ca6cb2cdee2a90545d505bfac',
 202:'b1a84a9f0341a7c654efa5aba999a6535a051f9302fd0d927a8bb8ae54f5d937',
 204:'f813f489b230cfc90517c718925a9f58cefd8043900f3603c6d31f28fa440d3e',
 206:'46a4e357618044b88b715658ac3cb8572f50f455256f4141394b04e7ac0f1f70'}
def scan(n):
    f=Path(sys.argv[2])/f'1006{n}.tif'
    assert hashlib.sha256(f.read_bytes()).hexdigest()==hashes[n]
    return Image.open(f).convert('RGB')
for s in pack.decode().split('===== BEGIN SOURCE: ')[1:6]:
    name=s.split()[0]
    rings=[]
    print(name)
    for lid in ['f70v1.1','f71r.1','f72v2.1','f73r.5']:
        raw=re.search(r'(?m)^<'+re.escape(lid)+r',.Cc>\s+(.*)',s)[1]
        clean=re.sub(r'<![^>]*>','',raw)
        clean=re.sub(r'\[([^:\]]+):[^\]]*\]',r'\1',clean)
        a=clean.replace(',','').replace('{','').replace('}','').strip().split('.')
        rings.append(a)
        q=('okco79' if name.startswith('GC') else 'oteo@152;y' if name=='RF1b-e.txt' else 'oteody') if len(rings)<=2 else ('okcos' if name.startswith('GC') else 'oteos')
        print(lid, q, [(j+1,'.'.join(a[max(0,j-1):j+2])) for j,t in enumerate(a) if t==q])
    if name.startswith('ZL'):
        print('All exact ZL Aries outer overlaps',sorted(set(rings[0])&set(rings[1])))
        print('Aries outer rings',*['.'.join(v) for v in rings[:2]],sep='\n')

def bearing(c,p):
    return math.degrees(math.atan2(p[0]-c[0], c[1]-p[1]))%360
def delta(a,b): return (b-a+180)%360-180
def cols(*values): print(' '.join(f'{z:7.2f}' for z in values))
# Center and central star from C01 frame/landmarks.csv, initial o from original rings/sector.py.
# Subsequent: clockwise extremity of final s, first loop of following group,
# face and star, then next face and star. Visual positions on full scans.
V=(204,'Virgo   f72v2.1',(4603.38,1787.94),(4436,1609),(3661,1189),(3717,1083),(3751,1060),
    (3622,1521),(3618,1424),(3732,1234),(3824,1152))
S=(206,'Scorpio   f73r.5',(1257.33,1741.27),(1262,1605),(362,1358),(410,1222),(439,1217),
    (395,1521),(404,1408),(514,1241),(573,1145))
def angles(row,dx=0,dy=0):
    _,_,(x,y),*pts=row
    c=(x+dx,y+dy)
    a=[bearing(c,p) for p in pts]
    return a+[(a[1]+a[2])/2,100*(a[1]-a[5])/(a[7]-a[5])]
v,s=angles(V),angles(S)
for k,x,y in zip(('central star','first o','end s','next group','face A','star A','face B','star B','midpoint','percent A-B'),v,s):
    print(k,end=' ');cols(x,y,delta(x,y))
print('Center stress check, Scorpio minus Virgo, initial o relative to feature')
for j in (5,6,7):
    def offsets(row):
        for dx,dy in product((-40,0,40),repeat=2):
            a=angles(row,dx,dy)
            yield a[1]-a[j]
    z=[b-a for a,b in product(offsets(V),offsets(S))]
    print(('star A','face B','star B')[j-5],min(z),max(z))
# Aries, visual centers of medallions. D/L in scan order.
D=(201,'f70v1.1',(1670,1672),[(2285,2619)])
L=(202,'f71r.1',(1280,1760),[(1516,611),(843,2861)])
ars={}
for n,lid,c,os in D,L:
    stars=[(int(r['x']),int(r['y'])) for r in csv.DictReader(open('independent_stars.csv')) if int(r['scan'])==1006000+n and r['tier']=='outer']
    print(lid,'outer stars')
    a=[bearing(c,p) for p in stars]
    cols(*a)
    print('o, angle, closest star number, offset from it')
    for p in os:
        b=bearing(c,p)
        i=min(range(10),key=lambda k:abs(delta(a[k],b)))
        print(p,b,i+1,delta(a[i],b))
    ars[n]=a,stars
d=bearing(D[2],D[3][0])
fifth=delta(ars[201][0][4],ars[202][0][4])
print('Fifth star shift',fifth,'predicts',d+fifth)
for ref in ('ground','planted_hooves','back'):
    u,v=[math.degrees(math.atan2(int(r['y_right'])-int(r['y_left']),int(r['x_right'])-int(r['x_left']))) for r in csv.DictReader(open('independent_landmarks.csv')) if r['axis']==ref]
    print(ref,'D, L, shift, prediction',end=' ');cols(u,v,v-u,d+v-u)
print('Aries o changes');cols(*(delta(d,bearing(L[2],p)) for p in L[3]))

# Angular crops. Every column steps 0.05 degree clockwise, every row one scan pixel inward.
ink='#1c3443';teal='#00746b';rust='#9f3621'
def text(x,y,t,size=18,color=ink,anchor='lt'):
    draw.text((x,y),t,font=ImageFont.truetype('DejaVuSans.ttf',size),fill=color,anchor=anchor)
def strip(im,c,o,start,w,h):
    a=np.deg2rad(start+np.arange(w)/20)[None,:]
    r=(round(math.dist(c,o))+100-np.arange(h))[:,None]
    src=np.asarray(im)
    yy=c[1]-r*np.cos(a); xx=c[0]+r*np.sin(a)
    return Image.fromarray(np.stack([map_coordinates(src[:,:,i],[yy,xx],order=1) for i in range(3)],axis=2))
def mark(x,y,color):
    draw.polygon([(x-6,y),(x+6,y),(x,y+11)],fill=color)
def axis(y,start,end):
    for angle in range(start,end,5):
        x=24+(angle-start)*20
        draw.line((x,y-8,x,y),fill=ink,width=2)
        text(x,y-26,f'{angle}°',14,anchor='mt')
plate=Image.new('RGB',(1220,836),'white')
draw=ImageDraw.Draw(plate)
text(24,14,'Virgo and Scorpio   /   Two neighboring stars and the writing above them',25)
text(24,52,'Clockwise from scan top. The bracket runs from the first o to the far edge of s in oteos.',18,teal)
for j,row in enumerate((V,S)):
    n,name,c,central,o,end,after,fa,sa,fb,sb=row
    y=142+j*368
    im=scan(n)
    text(24,y-56,name,20)
    text(953,y-56,'Central star',19)
    axis(y,280,325)
    plate.paste(strip(im,c,o,280,900,288),(24,y))
    def x(p):return 24+round((bearing(c,p)-280)*20)
    draw.line((x(o),y+26,x(end),y+26),fill=teal,width=3)
    for p in (o,end):mark(x(p),y+26,teal)
    for label,p in [('A',sa),('B',sb)]:
        u=x(p);v=y+round(math.dist(c,o))+100-round(math.dist(c,p))
        draw.ellipse((u-9,v-9,u+9,v+9),outline=rust,width=2)
        draw.text((u+14,v+8),label,font=ImageFont.truetype('DejaVuSans-Bold.ttf',17),fill=rust,stroke_width=2,stroke_fill='white')
    X,Y=map(round,c)
    side=330 if j==0 else 260
    plate.paste(im.crop((X-side,Y-side,X+side,Y+side)).resize((256,256)),(944,y))
    cx,cy=1072,y+128
    xx=cx+round((central[0]-X)*128/side);yy=cy+round((central[1]-Y)*128/side)
    draw.line((cx,cy,xx,yy),fill=rust,width=2)
    draw.ellipse((xx-7,yy-7,xx+7,yy+7),outline=rust,width=2)
    text(1072,y+266,f'{bearing(c,central):.1f}°',17,rust,'mt')
plate.save('sector.jpg',quality=94,subsampling=0)
plate=Image.new('RGB',(1170,1178),'white'); draw=ImageDraw.Draw(plate)
text(24,16,'Aries   /   All three outer occurrences of oteody',25)
text(24,53,'Pointer at the first o. Each crop turns clockwise. The numbers index outer stars from scan top.',18,teal)
for j,(row,k,star_index) in enumerate(((D,0,5),(L,0,1),(L,1,6))):
    n,name,c,os=row; im=scan(n);o=os[k];aa=bearing(c,o)
    start=(130,0,175)[j]
    y=146+288*j
    text(24,y-56,f'{name}    {aa:.1f}°',20)
    axis(y,start,start+40)
    plate.paste(strip(im,c,o,start,800,210),(24,y))
    mark(24+round((aa-start)*20),y+27,teal)
    a,stars=ars[n]
    for i,t in enumerate(a):
        if start<t<start+40:
            xx=24+round((t-start)*20)
            draw.line((xx,y+196,xx,y+210),fill=rust,width=2)
            text(xx,y+213,str(i+1),14,rust,'mt')
    if j<2:
        x0,y0=map(round,c)
        plate.paste(im.crop((x0-330,y0-330,x0+330,y0+330)).resize((278,278)),(862,y-42))
        r=next(r for r in csv.DictReader(open('independent_landmarks.csv')) if int(r['scan'])==1006000+n and r['axis']=='ground')
        def pos(side):return 1001+(int(r['x_'+side])-x0)*278/660,y+97+(int(r['y_'+side])-y0)*278/660
        draw.line((*pos('left'),*pos('right')),fill=rust,width=2)
y=1010
text(24,y-54,'f71r.1    Where the two rules predict the first o',20)
axis(y,135,175)
plate.paste(strip(im,c,o,135,800,161),(24,y))
g=next(float(r['clockwise_deg']) for r in csv.DictReader(open('independent_landmarks.csv')) if r['axis']=='ground' and r['scan']=='1006202')
g-=next(float(r['clockwise_deg']) for r in csv.DictReader(open('independent_landmarks.csv')) if r['axis']=='ground' and r['scan']=='1006201')
for rotation in (fifth,g):
    mark(24+round((d+rotation-135)*20),y+27,rust)
text(862,y+35,f'Star 5       {d+fifth:.1f}°',19,rust)
text(862,y+71,f'Ground    {d+g:.1f}°',19,rust)
plate.save('aries.jpg',quality=94,subsampling=0)
