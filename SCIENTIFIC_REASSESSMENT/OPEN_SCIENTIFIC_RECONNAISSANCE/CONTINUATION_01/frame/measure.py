"""Recreate the visual bearings and audit plates from the four native TIFF scans.

Run with Python, NumPy, Pillow and DejaVu fonts.
    python measure.py PATH_TO_TIFFS OUTPUT_DIRECTORY
All supplied landmarks are in unrotated crop coordinates and are converted to
native Yale scan coordinates for output. The center fits read the raster.
"""
from pathlib import Path
import sys, csv, math, itertools
import numpy as np
from PIL import Image, ImageFilter, ImageFont, ImageDraw

if len(sys.argv) != 3:
    raise SystemExit(__doc__)
src, dest = map(Path,sys.argv[1:])
dest.mkdir(exist_ok=True, parents=True)
# key, TIFF, top-left x/y and width of the square crop
crops = [
 ('Taurus I',1006203,1080,1090,680), ('Taurus II',1006203,2895,1075,650),
 ('Gemini',1006203,4785,1115,650), ('Leo',1006204,1805,1285,950),
 ('Virgo',1006204,4170,1330,900), ('Libra',1006205,1275,1315,770),
 ('Scorpio',1006206,875,1340,750)]
imgs,origin,tifs={},{},{}
for tid,items in itertools.groupby(crops,key=lambda x:x[1]):
    with Image.open(src/f'{tid}.tif') as im:
        for name,n,x,y,width in items:
            imgs[name]=im.crop((x,y,x+width,y+width))
            origin[name]=np.array([x,y])
            tifs[name]=f'{n}.tif'

def write(name,columns,rows):
    with (dest/name).open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)
def fixed(t):
    return f'{t:.2f}'
def scan(name,p):
    return [fixed(t) for t in origin[name]+p]
def angle(p,q,offset=0.):
    dx,dy=np.subtract(q,p)
    return (math.degrees(math.atan2(dx,-dy))+offset)%360
def signed(t):
    return (t+180)%360-180

# Estimate medallion center from thin circular borders. Search inside narrow
# radial windows. Use median contrast over a short arc to avoid isolated marks.
def sample(im,x0,y0,r):
    aa=np.arange(0,360,15)
    arc=aa[:,None,None] + np.linspace(-4,4,41)[None,:,None]
    radii=np.arange(r-14,r+15)
    xx=np.rint(x0+radii*np.sin(np.radians(arc))).astype(int)
    yy=np.rint(y0-radii*np.cos(np.radians(arc))).astype(int)
    blurred=im.convert('L').filter(ImageFilter.GaussianBlur(1.0))
    intens=np.asarray(blurred,dtype=float)[yy,xx]
    contrast=0.5*(intens[:,:,0:-8]+intens[:,:,8:])-intens[:,:,4:-4]
    profile=np.median(contrast,axis=1)
    index=profile.argmax(axis=1)
    peak=np.max(profile,axis=1)
    radii=radii[4:-4][index]
    pts=np.stack([x0+radii*np.sin(np.radians(aa)),y0-radii*np.cos(np.radians(aa))],axis=1)
    use=(peak>=3)&(np.abs(radii-r)<10)
    return aa[use],pts[use]
def fit(pts):
    cen=pts.mean(axis=0)
    x,y=(pts-cen).T
    a,b,c=np.linalg.lstsq(np.c_[2*x,2*y,np.ones(len(pts))],x*x+y*y,rcond=None)[0]
    ctr=cen+[a,b]
    rs=np.linalg.norm(pts-ctr,axis=1)
    return ctr,rs.mean(),np.sqrt(np.mean((rs-rs.mean())**2))

circles={}
ring_rows=[]
# Circle seeds were set from the visible contours. The Taurus circles are
# diagnostic only. They do not determine any selected bearing.
for nm,x,y,r1,r2 in [('Taurus I',352,336,239,290),('Taurus II',341,322,238,279),
                     ('Virgo',432,454,282,358),('Scorpio',385,403,233,287)]:
    for tag,r in [('inner',r1),('outer',r2)]:
        aa,pts=sample(imgs[nm],x,y,r)
        c,rad,rms=fit(pts)
        drop=max(np.linalg.norm(fit(pts[aa//90!=j])[0]-c) for j in range(4))
        circles[nm,tag]=(c,rad)
        ring_rows.append([nm,tifs[nm],tag,*scan(nm,[x,y]),r,len(pts),*scan(nm,c),fixed(rad),fixed(rms),fixed(drop)])
write('ring_fits.csv','diagram scan contour seed_x seed_y seed_radius sectors_of_24 center_x center_y radius_px rms_px max_center_shift_omit_quadrant_px',ring_rows)

# BLIND SELECTION. Each pair is (endpoint A, endpoint B, placement tolerances
# in pixels). Baselines point left to right. The star vector starts centrally.
measurements=[
 ('Taurus I','ground',(154,461),(320,548),7,8),
 ('Taurus I','foot',(201,497),(365,569),7,5),
 ('Taurus II','ground',(170,475),(343,532),10,9),
 ('Taurus II','foot',(141,458),(381,537),5,5),
 ('Gemini','none',None,None,None,None),
 ('Leo','foot',(292,667),(719,723),7,7),
 ('Virgo','star',circles['Virgo','inner'][0],(266,279),5,5),
 ('Libra','beam',(250,316),(537,298),3,3),
 ('Scorpio','foot',(323,581),(480,609),9,7),
 ('Scorpio','star',circles['Scorpio','inner'][0],(387,265),5,7)]
def get(nm,kind):
    return next((p,q) for n,k,p,q,_,_ in measurements if n==nm and k==kind)
reported={}
rows=[]
for nm,kind,a,b,ea,eb in measurements:
    if kind=='none':
        rows.append([nm,tifs[nm],kind]+['']*10)
        continue
    raw=angle(a,b)
    method='radius' if kind=='star' else 'up_normal'
    value=angle(a,b,0 if kind=='star' else -90)
    uncertainty=math.degrees(math.asin((ea+eb)/np.linalg.norm(np.subtract(a,b))))
    reported[nm,kind]=(value,uncertainty)
    rows.append([nm,tifs[nm],kind,*scan(nm,a),*scan(nm,b),ea,eb,fixed(raw),method,fixed(value),fixed(uncertainty)])
write('landmarks.csv','diagram scan feature ax ay bx by placement_a_px placement_b_px a_to_b_cw_deg direction bearing_cw_deg placement_bound_deg',rows)

# SUPPLEMENTARY DIAGNOSTICS. Do not substitute these for the fixed bearings.
tests=[]
def check(nm,base,label,p,q,offset=-90,extra=''):
    val=angle(p,q,offset)
    tests.append([nm,tifs[nm],base,label,*scan(nm,p),*scan(nm,q),
                  'up_normal' if offset else 'direct',fixed(val),fixed(signed(val-reported[nm,base][0])),extra])
taurus={
 'Taurus I':((237,520),((164,473),(274,545)),((330,345),(443,348)),(145,455,340,555)),
 'Taurus II':((257,513),((171,482),(344,539)),((272,315),(414,313)),(150,460,355,552))
}
pigment={}
for nm,(mid,thin,back,box) in taurus.items():
    a,b=get(nm,'ground')
    check(nm,'ground','left_half',a,mid)
    check(nm,'ground','right_half',mid,b)
    check(nm,'ground','fine_lower_trace',*thin)
    if nm=='Taurus II':
        check(nm,'ground','lower_trace_with_faint_tail',thin[0],(380,550))
        check(nm,'ground','lower_trace_before_merge',thin[0],(255,521))
    check(nm,'ground','back_outline',*back)
    midpoint=np.add(a,b)*.5
    for tag in ('inner','outer'):
        c,r=circles[nm,tag]
        ra,rb=[np.linalg.norm(pt-c) for pt in [a,b]]
        check(nm,'ground','toward_'+tag+'_center',midpoint,c,0,
              f'Endpoint distances to center {ra:.1f} and {rb:.1f} px')
    # Both colored edges count. Each occupied x-column contributes one
    # median height. Fit a straight line, then test its two halves.
    xx0,yy0,xx1,yy1=box
    rgb=np.asarray(imgs[nm].crop(box))
    yy,xx=np.where(rgb[:,:,1]>rgb[:,:,0])
    xx=xx+xx0
    yy=yy+yy0
    x=np.unique(xx)
    y=np.array([np.median(yy[xx==u]) for u in x])
    pigment[nm]=(x,y)
    split=(x.min()+x.max())/2
    for name,keep in [('all',x>0),('left',x<=split),('right',x>split)]:
        xi,yi=x[keep],y[keep]
        m,h=np.polyfit(xi,yi,1)
        p,q=[(u,m*u+h) for u in [xi.min(),xi.max()]]
        rms=np.sqrt(np.mean((yi-(m*xi+h))**2))
        check(nm,'ground','green_columns_'+name,p,q,-90,
              f'{len(xi)} columns. Vertical RMS {rms:.1f} px')
for nm in ('Virgo','Scorpio'):
    a,b=get(nm,'star')
    check(nm,'star','outer_center',circles[nm,'outer'][0],b,0)
for nm,other in [('Taurus I',(327,544)),('Taurus II',(327,519)),
                 ('Leo',(597,709)),('Scorpio',(424,608))]:
    check(nm,'foot','other_hindfoot',get(nm,'foot')[0],other)
check('Libra','beam','central_hanger',(401,298),(393,160),0)
check('Libra','beam','pan_rims',(234,449),(568,416))
write('sensitivity.csv','diagram scan selected_feature diagnostic ax ay bx by direction bearing_cw_deg signed_change_deg detail',tests)

# Native crops are unrotated. These graphics are for audit, not for measuring.
ink='#192F3C'
muted='#45616D'
paper='#FBFAF7'
blue='#004C93'
red='#A43112'
purple='#6C2988'
green='#005C42'
white='#FFFEFA'
small='#DBE3E3'
colors={'foot':red,'star':purple,'ground':blue,'beam':blue}
def font(size,style=''):
    return ImageFont.truetype('DejaVu'+('Serif' if style=='serif' else 'Sans')+('-Bold' if style=='b' else '')+'.ttf',size)
def text(dc,x,y,s,size,col=ink,style='',anchor='lt'):
    dc.text((x,y),s,font=font(size,style),fill=col,anchor=anchor)
def dot(dc,p,c,size=5):
    x,y=p
    dc.ellipse((x-size-1,y-size-1,x+size+1,y+size+1),fill=white)
    dc.ellipse((x-size,y-size,x+size,y+size),outline=c,width=3)
def line(dc,p,q,c,width=3,dashed=False):
    a=np.asarray(p,dtype=float)
    v=np.subtract(q,a)
    L=np.linalg.norm(v)
    for i in (range(0,int(L),16) if dashed else [0]):
        seg=tuple(a+v*i/L),tuple(a+v*min(i+9,L)/L if dashed else a+v)
        dc.line(seg,fill=white,width=width+2)
        dc.line(seg,fill=c,width=width)
def arrow(dc,p,q,c):
    a=np.array(p,dtype=float)
    v=np.subtract(q,a)
    v=v/np.linalg.norm(v)
    w=np.array([-v[1],v[0]])
    line(dc,p,q,c,3)
    for size,fill in [(13,white),(10,c)]:
        tip=q+v*(size-10)
        dc.polygon([tuple(tip),tuple(q-v*size+w*(size*.58)),tuple(q-v*size-w*(size*.58))],fill=fill)
def install(out,name,x0,y0,side):
    im=imgs[name]
    out.paste(im.resize((side,side),Image.Resampling.LANCZOS),(x0,y0))
    factor=side/im.width
    return lambda p: np.array([x0,y0])+factor*np.array(p)

s=446
margin=46
gap=26
w=margin*2+4*s+3*gap
sheet=Image.new('RGB',(w,1306),paper)
dc=ImageDraw.Draw(sheet)
text(dc,margin,32,'Directions in the central drawings',47,ink,'serif')
text(dc,margin,99,'Clockwise from scan top. Each crop keeps the original orientation. The drawings are shown at different scales.',23,muted)
for idx,(nm,tid,_,_,_) in enumerate(crops):
    x=margin+(s+gap)*(idx%4)
    y=160+(idx//4)*555
    text(dc,x,y,nm,28,ink,'b')
    text(dc,x+s,y+7,str(tid),19,muted,anchor='rt')
    tr=install(sheet,nm,x,y+42,s)
    cursor=x
    for n,k,p,q,e1,e2 in measurements:
        if n!=nm:
            continue
        if k=='none':
            text(dc,x,y+501,'No secure reference',22,muted)
            continue
        a,b=tr(p),tr(q)
        col=colors[k]
        val,err=reported[nm,k]
        if k=='star':
            arrow(dc,a,b,col)
        else:
            line(dc,a,b,col,3,k=='foot')
            t=(.18 if k=='ground' else .88) if nm in taurus else .5
            v=a+(b-a)*t
            end=v+69*np.array([math.sin(math.radians(val)),-math.cos(math.radians(val))])
            arrow(dc,v,end,col)
        dot(dc,a,col,5)
        dot(dc,b,col,5)
        label=f'{k.capitalize()} {val:.1f}°'
        text(dc,cursor,y+501,label,22,col,'b')
        cursor+=dc.textlength(label,font=font(22,'b'))+29
x=margin+3*(s+gap)
y=715
text(dc,x,y,'Reading the marks',27,ink,'b')
for j,(col,head,caption1,caption2) in enumerate([
    (blue,'Ground or beam','The arrow is perpendicular to','the chord through the endpoints.'),
    (red,'Foot line','The dashed line joins the lowest','forefoot and hindfoot.'),
    (purple,'Star radius','The arrow runs from a fitted','circle center to the star center.')]):
    yy=y+66+132*j
    line(dc,(x+1,yy+12),(x+54,yy+12),col,4,col==red)
    text(dc,x+69,yy,head,24,col,'b')
    text(dc,x,yy+39,caption1,23,ink)
    text(dc,x,yy+70,caption2,23,ink)
text(dc,x,y+465,'No direction identifies a starting',22,muted)
text(dc,x,y+496,'point by itself.',22,muted)
dc.line([(margin,1260),(w-margin,1260)],fill=small,width=2)
text(dc,margin,1276,'Yale, Beinecke MS 408  /  TIFF image numbers above each crop. Estimated placement bounds are in landmarks.csv.',18,muted)
sheet.save(dest/'landmarks.jpg',quality=94,subsampling=0)

# Unmarked details are juxtaposed with the chosen chord, fine edge, and
# chromatic trace. All segments are drawn on the same scale in each column.
sheet=Image.new('RGB',(1698,1236),paper)
dc=ImageDraw.Draw(sheet)
text(dc,46,32,'The two Taurus ground strokes',46,ink,'serif')
text(dc,46,100,'The complete green strokes slope down to the right. Both become flatter toward the hindfeet.',23,muted)
for i,nm in enumerate(taurus):
    x=46+i*826
    a,b=get(nm,'ground')
    mid,thin,back,box=taurus[nm]
    val,err=reported[nm,'ground']
    name='Taurus I   /   pale bull' if i==0 else 'Taurus II   /   red bull'
    text(dc,x,157,name,29,ink,'b')
    rect=[(132,424,392,584),(130,416,390,576)][i]
    raw=imgs[nm].crop(rect).resize((780,480),Image.Resampling.LANCZOS)
    sheet.paste(raw,(x,202))
    y=701
    # A closer vertical cut for the overlays at exactly the same scale
    top=60
    sheet.paste(raw.crop((0,top,780,423)),(x,y))
    tr=lambda p: np.array([x,y-top])+3*(np.array(p)-np.array(rect[:2]))
    line(dc,tr(a),tr(b),blue,4)
    line(dc,tr(thin[0]),tr(thin[1]),purple,3,True)
    for p in (a,b): dot(dc,tr(p),blue,8)
    for p in thin: dot(dc,tr(p),purple,6)
    vals={r[3]:float(r[9]) for r in tests if r[0]==nm}
    text(dc,x,1084,f'End to end  {val:.1f}°',23,blue,'b')
    text(dc,x+361,1084,f'Fine lower trace  {vals["fine_lower_trace"]:.1f}°',23,purple,'b')
    text(dc,x,1128,'Green pixels by column',21,muted)
    text(dc,x+283,1128,f'All  {vals["green_columns_all"]:.1f}°     Left  {vals["green_columns_left"]:.1f}°     Right  {vals["green_columns_right"]:.1f}°',21,ink,'b')
dc.line([(46,1173),(1652,1173)],fill=small,width=2)
text(dc,46,1194,'Yale, Beinecke MS 408  /  1006203.tif. Bearings are upward normals. Fine lines fade and the endpoints are estimates.',19,muted)
sheet.save(dest/'taurus.jpg',quality=94,subsampling=0)
