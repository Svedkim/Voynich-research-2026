"""Taurus outer labels. Run Python 3 here, optionally with the full Yale 1006203 TIFF."""
import csv,hashlib,sys
from pathlib import Path
from math import degrees,atan2
here=Path(__file__).resolve().parent
# Baseline face and star coordinates, Cont 01 wheel/outer_points.csv
points=list(csv.DictReader((here/'outer_points.csv').open()))
# Native TIFF unrolled strips. Table gives approximate first/last ink in unwrapped columns,
# 12 columns per degree from scan top, then typical label y within strip.
edges=[[(152,289,221),(569,710,221),(944,1050,240),(1290,1424,212),
        (382,529,216),(801,1018,220),(1345,1580,228),(366,555,220),
        (812,996,220),(1247,1360,220)],
       [(21,180,234),(423,534,220),(748,883,230),(1091,1252,220),
        (0,158,242),(550,801,235),(1204,1510,220),(228,476,228),
        (651,816,231),(1011,1257,224)]]

if len(sys.argv)>1:
    from PIL import Image
    import numpy as np
    from scipy.ndimage import map_coordinates
    fn=Path(sys.argv[1])
    assert hashlib.sha256(fn.read_bytes()).hexdigest()=='c52444f1f8eead5b08080ec442979259542500cbb2ace7e2d75204111a7c360c'
    im=np.asarray(Image.open(fn).convert('RGB'))
    for k,(cx,cy) in enumerate([(1430.26,1425.94),(3231.35,1397.39)]):
        a=np.deg2rad(np.arange(4320)/12)
        r=np.arange(990,550,-1)[:,None]
        x=cx+r*np.sin(a)
        y=cy-r*np.cos(a)
        out=np.stack([map_coordinates(z,[y,x],order=1) for z in im.transpose(2,0,1)],axis=-1)
        Image.fromarray(np.vstack(np.hsplit(out,3))).save("t%d.png"%k)
with (here/'taurus.csv').open('w',newline='') as out:
    w=csv.writer(out)
    w.writerow('row left_deg right_deg face_split_minus_left right_minus_face_split star_split_minus_mid'.split())
    for k in [0,1]:
        ps=points[k*10:k*10+10]
        for i,(l,h,y) in enumerate(edges[k]):
            off=(0 if i<4 else 120 if i<7 else 240)
            a=off+l/12
            b=off+h/12
            m=(a+b)/2
            def bisector(key):
                x=float(ps[i][key])
                z=float(ps[(i+1)%10][key])
                return m + ((x-m+180)%360-180+(z-m+180)%360-180)/2
            f=bisector('face_deg')
            s=bisector('star_deg')
            row=('f71v.' if k==0 else 'f72r1.')+str((i+2)%10+2)
            result=[row]+[round(x,2) for x in (a,b,f-a,b-f,s-m)]
            w.writerow(result)
            print(*result)
# Shift centre and retain worst signed margin for each label.
from math import radians, sin,cos
for k in [0,1]:
    ps=points[k*10:k*10+10]
    for i,(l,h,y) in enumerate(edges[k]):
        off=(0 if i<4 else 120 if i<7 else 240)
        worst=[999,999,999]
        a=off+l/12
        b=off+h/12
        m=(a+b)/2
        for dx in range(-40,41):
            for dy in range(-40,41):
                def bearing(x,y):
                    d=degrees(atan2(x-dx,-y+dy))
                    return m+(d-m+180)%360-180
                def measure(d):
                    return bearing((990-y)*sin(radians(d)),-(990-y)*cos(radians(d)))
                def split(key):
                    return sum(bearing(float(p[key+'_x'])-float(p['center_x']),
                                       float(p[key+'_y'])-float(p['center_y'])) for p in (ps[i],ps[(i+1)%10]))/2
                f=split('face')
                s=split('star')
                start=measure(a)
                end=measure(b)
                worst=[min(x,z) for x,z in zip(worst,[f-start,end-f,s-(start+end)/2])]
        print('sensitivity',k, (i+2)%10+2,*[round(x,2)for x in worst])
print("Midway between faces, angle before star bisector, Taurus")
for k in [0,1]:
    p=points[k*10:k*10+10]
    print([round((float(r["star_after_face_deg"])+float(p[(i+1)%10]["star_after_face_deg"]))/2,2)for i,r in enumerate(p)])
