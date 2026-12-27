"""Bearings clockwise from scan top. Pixels increase right and down. Each pair uses a common centre."""
import math,csv,itertools
cases=[
('Light Aries','f71r.2 to .12 first o',1006202,1280,1760,454,1247,714,1250),
('Light Aries','f71r.2 to .12 second o',1006202,1280,1760,504,1181,770,1198),
('Light Aries','f71r.15 to .18 oteeol',1006202,1280,1760,1760,2048,1051,1552),
('Dark Aries','f70v1.1 to .12',1006201,1670,1672,1389,581,1724,2336),
('Cancer','f72r3.1 to .34 okeos',1006203,7015,1450,7985,969,6840,1452),
('Cancer','f72r3.14 to .34 oteos',1006203,7015,1450,6869,636,7047,1647),
('Libra','f72v1.1 first to .33',1006205,1645,1695,551,1277,1802,1501),
('Libra','f72v1.1 second to .33',1006205,1645,1695,2198,641,1802,1501)]
with open('geometry.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow('panel sites scan cx cy x1 y1 x2 y2 bearing1 bearing2 separation minimum maximum dx dy'.split())
 for row in cases:
  _,_,_,cx,cy,x,y,u,v=row
  def bearing(a,b):return math.degrees(math.atan2(a,-b))%360
  def angle(i,j):
   a,b=bearing(x-cx-i,y-cy-j),bearing(u-cx-i,v-cy-j)
   return a,b,abs((b-a+180)%360-180)
  vals=[angle(i,j)[2] for i,j in itertools.product(range(-40,41),repeat=2)]
  w.writerow([*row,*[round(a,2) for a in (*angle(0,0),min(vals),max(vals))],u-x,v-y])
