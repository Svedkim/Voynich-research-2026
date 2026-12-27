"""Run with Python 3. Manual inputs from Continuation 05/dividers/stars.jpg, stars.csv."""
from statistics import mean, median
import csv
from pathlib import Path
# Plate coordinates at x=72+12*angle within each 120° strip.
# ZL ID, strip (0-based), star, first loop/curve from stars.csv after adding 72,
# and new approximate face midpoint at eye height, leftmost & rightmost lettering.
# Face .4 uses seam. Last part of .10 wraps into bottom strip.
picks=[
 (4,0,157,208,70,201,346),
 (5,0,532,571,437,564,704),
 (6,0,968,953,840,945,1089),
 (7,0,1313,1361,1203,1352,1496),
 (8,1,388,414,265,404,566),
 (9,1,825,854,715,845,973),
 (10,1,1307,1338,1180,1330,1440+160),
 (11,2,388,408,270,400,556),
 (2,2,792,814,673,805,1020),
 (3,2,1243,1266,1110,1257,1392)]
rows=[]
for i,(r,k,s,a,f,l,h) in enumerate(picks):
    _,j,t,_,g,_,_=picks[(i+1)%10]
    d=(j-k)%3*1440
    g+=d
    t+=d
    m=(l+h)/2
    rows.append([r,s,a,f,l,h,g,t,g-s,h-l,a-s,a-f,g-a,g-h,t-s,m-(s+t)/2,m-(f+g)/2])
print("id star to next face / span / opening shift / closing room / center minus star bisector / center minus face bisector")
for x in rows:
    print(x[0],*(round(n/12,2) for n in [*x[8:11],x[13],*x[-2:]]))
for i in [10,11,12,13]:
    y=[x[i] for x in rows]
    print(i,"range",round((max(y)-min(y))/12,2),"median abs prediction residual",round(median([abs(n-median(y[:j]+y[j+1:])) for j,n in enumerate(y)])/12,2))
with open(Path(__file__).with_name("picks.csv"),"w",newline="")as file:
    w=csv.writer(file)
    w.writerow("locus_suffix star loop face left right next_face next_star star_to_next_face span loop_after_star loop_after_face loop_before_next_face end_to_next_face star_to_star mid_minus_star_bisector mid_minus_face_bisector".split())
    w.writerows(rows)
# Mark heights on plate, in pixels from image top. Eye, star, opening, last edge.
ys=[(310,274,346,363),(322,306,365,332),(311,287,387,405),
    (314,321,387,371),(719,681,793,782),(725,705,785,790),
    (707,687,802,835),(1162,1113,1205,1211),
    (1144,1094,1200,1181),(1135,1090,1194,1222)]
# Common centre robustness. Angles unwrapped with x = 72 + 12*deg.
import math
def pos(x,y,k,dx,dy):
    theta=math.radians((x-72)/12+120*k)
    r=1200-(y-(171+400*k))
    return x/12 + math.degrees(math.atan2(-dx*math.cos(theta)-dy*math.sin(theta),
                                  r-dx*math.sin(theta)+dy*math.cos(theta)))
margins=[999.,999.,999.]
for dx in range(-40,41):
    for dy in range(-40,41):
        for i,row in enumerate(rows):
            r,s,a,f,l,h,g,t,*_=row
            k=picks[i][1]
            j=(i+1)%10
            m=picks[j][1]
            ey,sy,ay,hy=ys[i]
            u,v=ys[j][:2]
            face=(pos(f,ey,k,dx,dy)+pos(g,u+400*(k-m),k,dx,dy))/2
            star=(pos(s,sy,k,dx,dy)+pos(t,v+400*(k-m),k,dx,dy))/2
            start=pos(l,ay,k,dx,dy)
            end=pos(h,hy,k,dx,dy)
            mid=(pos(l,ay,k,dx,dy)+end)/2
            margins=[min(a,b) for a,b in zip(margins,[face-start,end-face,star-mid])]
print("Least margins, degrees",margins)
print('face counts, nearer preceding, next')
for k in (2,5,'mid'):
    n=sum((x[k] if k!='mid' else (x[4]+x[5])/2)<(x[3]+x[6])/2 for x in rows)
    print(k,n,10-n)
print("midpoints closer to preceding star",sum(x[-2]<0 for x in rows))
print("Midway between faces, angle before star bisector, Aries")
print([round((x[1]+x[7]-x[3]-x[6])/24,2) for x in rows])
