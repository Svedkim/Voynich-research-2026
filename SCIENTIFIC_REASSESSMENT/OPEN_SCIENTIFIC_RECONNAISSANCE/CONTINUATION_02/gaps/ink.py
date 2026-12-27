import numpy as np
from scipy.spatial.distance import cdist
tests={
"f17v.20":[(916,2200,948,2235,995,2201,1035,2236),(1000,2205,1035,2238,1035,2195,1056,2235),(1120,2200,1158,2248,1192,2205,1239,2239)],
"f79r.31":[(1324,2211,1354,2254,1381,2214,1427,2248),(1381,2214,1427,2248,1427,2207,1446,2246),(1519,2213,1549,2254,1565,2216,1594,2253)],
"f75r.24":[(565,1710,610,1755,628,1728,674,1762),(638,1728,674,1762,674,1720,703,1764),(674,1720,703,1764,708,1718,731,1766)],
"f116r.39":[(1181,2516,1228,2556,1230,2521,1266,2554),(1230,2521,1266,2555,1266,2518,1301,2558),(1266,2518,1301,2558,1301,2512,1325,2558)],
"f75r.33":[(595,2350,624,2384,624,2365,655,2389),(726,2350,758,2392,779,2363,816,2396),(870,2370,915,2417,915,2387,950,2417),(1034,2385,1071,2423,1075,2385,1120,2423)],
"f81v.17":[(1451,1431,1490,1465,1490,1438,1527,1462),(1595,1439,1629,1477,1631,1431,1660,1462),(1709,1421,1738,1468,1738,1434,1766,1465),(1858,1436,1892,1470,1904,1427,1945,1469)],
"f75v.47":[(624,2478,658,2532,693,2501,731,2534),(739,2497,764,2536,764,2505,796,2538),(842,2506,879,2552,893,2505,933,2543)],
"f80v.31":[(1736,2328,1779,2372,1810,2338,1848,2372),(1849,2333,1874,2372,1874,2342,1903,2370),(1950,2338,1989,2373,1998,2334,2034,2370)]
}
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import label
from pathlib import Path
import sys
files = {
    'f75r.33':(208,375,2322,1325,2452,['l-sh','y-q','l-ch','y-q']),
    'f81v.17':(221,1350,1379,2240,1509,['l-sh','y-q','l-ch','y-q']),
    'f17v.20':(107,762,2147,1442,2265,['y-o','o-k','y-ch']),
    'f79r.31':(216,1160,2165,1840,2283,['y-o','o-k','y-ch']),
    'f75r.24':(208,366,1680,1046,1798,['n-o','o-l','l-k']),
    'f116r.39':(276,926,2467,1606,2585,['n-o','o-l','l-k']),
    'f75v.47':(209,458,2453,1138,2571,['n-o','l-sh','y-q']),
    'f80v.31':(219,1530,2295,2210,2413,['n-o','l-sh','y-q'])
}
def points(a,k,x,y,r,b):
    mask,n=label(a[y:b,x:r]<k,structure=np.ones((3,3)))
    keep=np.bincount(mask.ravel())>=7
    keep[0]=False
    return np.argwhere(keep[mask])[:,::-1]+(x,y)
def dist(a,k,t):
    l,r=points(a,k,*t[:4]),points(a,k,*t[4:])
    d=cdist(l,r)
    if not d.size:return None,None
    i,j=np.unravel_index(d.argmin(),d.shape)
    return d.min(), (l[i,0]+r[j,0])//2

print("row,photo,junction,L115,L125,L135")
for line,(num,x0,y0,x1,y1,names) in files.items():
    photo=f'1006{num:03}'
    im=Image.open(next(Path(sys.argv[1]).glob(f'*{photo}.tif')))
    a=np.asarray(im.convert("L"))
    for name,t in zip(names,tests[line]):
        results=[dist(a,k,t)[0] for k in (115,125,135)]
        print(line,photo,name,*['NA' if v is None else f'{v:.1f}' for v in results],sep=',')
    if line=='f75r.33':
        card=Image.new("RGB",(1160,8*183+20),"white")
        pen=ImageDraw.Draw(card)
        font=ImageFont.truetype("DejaVuSans.ttf",16)
        bold=ImageFont.truetype("DejaVuSans-Bold.ttf",17)
    j=list(files).index(line)
    x=180
    y=14+j*183
    pen.text((16,y+24),line,font=bold,fill='#152C45')
    pen.text((16,y+49),photo,font=font,fill='#3F566F')
    pen.text((16,y+74),'L < 135' if j in (2,3) else 'L < 125',font=font,fill='#3F566F')
    card.paste(im.crop((x0,y0,x1,y1)),(x,y))
    for i,(name,t) in enumerate(zip(names,tests[line])):
        v,h=dist(a,135 if j in (2,3) else 125,t)
        u=x+int(h)-x0
        b=y+y1-y0
        col='#A13E1A' if i==(2 if j<2 else 1) else '#214965'
        pen.line((u,b,u,b+10),fill=col,width=2)
        if j>=2 and i!=1: u+=(-11 if i==0 else 15)
        pen.text((u,b+12),f'{name}  {v:.1f}',anchor=(['rt','mt','lt'][i] if j>=2 else 'mt'),font=font,fill=col)
    if j%2:pen.line((16,y+171,1130,y+171),fill='#CBD5DB',width=1)
card.save("spacing.jpg",quality=96,subsampling=0)
