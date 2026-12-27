"""python compare.py PACK.txt TIFF_FOLDER > checks.txt
Python 3 with Pillow, NumPy, SciPy and DejaVu Sans. Read-only inputs.
"""
import hashlib
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.spatial.distance import cdist

pack,folder = map(Path,sys.argv[1:])
print("Pack",hashlib.sha256(pack.read_bytes()).hexdigest())
for i,line in enumerate(pack.read_text(encoding="utf-8-sig").splitlines(),1):
    if line.startswith("===== BEGIN SOURCE:"):
        source = line.split()[3]
    if re.match(r"^<f(18v\.[2356]|23r\.[489]),",line):
        print(i,source,line)

pages = {}
for n in (109,118):
    file, = folder.glob(f"*1006{n}.tif")
    print("Yale",1006000+n,hashlib.sha256(file.read_bytes()).hexdigest())
    with Image.open(file) as im:
        pages[n] = im.convert("RGB")
gray = {n:np.asarray(pic.convert("L")) for n,pic in pages.items()}

# Hand-selected edge windows, left top right bottom, half-open.
pairs = [
 (109,"18v.6 otchy.qokeees",(1895,885,1936,934),(1940,883,1980,931)),
 (109,"18v.6 qokeees.chy",(2125,866,2164,922),(2175,886,2204,921)),
 (118,"23r.9 she.qokeees",(1210,1003,1238,1038),(1250,998,1285,1035)),
 (118,"23r.9 qokeees.y full",(1415,981,1448,1047),(1454,1010,1489,1047)),
 (118,"23r.9 qokeees.y omit tip",(1415,981,1440,1047),(1454,1010,1489,1047)),
 (118,"23r.9 y.oly",(1460,1010,1487,1046),(1491,1006,1535,1047)),
 (109,"18v.5 ychoees.ykchy",(1642,763,1687,826),(1699,799,1740,840)),
 (109,"18v.3 sh-y in qokshy",(2384,650,2410,687),(2412,650,2446,686)),
 (118,"23r.8 sh-y in qokshy",(451,927,477,965),(478,926,504,965)),
 (109,"18v.2 k-sh in okshy",(2032,570,2056,600),(2057,570,2090,600)),
 (118,"23r.9 k-sh in ok,shy",(504,976,531,1009),(533,985,557,1014)),
]
def points(n, box, threshold):
    x,y,u,v = box
    return np.array(np.nonzero(gray[n][y:v,x:u]<threshold)[::-1]).T+[x,y]

print("Selected nearest distances at 115,125,135. X and closest coordinates at 125.")
for n,w,a,b in pairs:
    row = []
    for t in (115,125,135):
        left,right = points(n,a,t),points(n,b,t)
        d = cdist(left,right)
        i,j = np.unravel_index(d.argmin(),d.shape)
        row.append(f"{d[i,j]:5.1f}")
        if t==125:
            info = right[:,0].min()-left[:,0].max(),left[i].tolist(),right[j].tolist()
    print(f"{w:26s}",*row,*info)

# Upper left, target x positions. Common crop dimensions within each pair.
panels = [
 [(109,1899,835,"f18v.6     …y.qokeees.ch…",[2073,2091,2110]),
  (118,1199,958,"f23r.9     …e.qokeees.y.o…",[1366,1381,1403])],
 [(109,1387,511,"f18v.2     qoeees.or",[1522,1543,1560]),
  (118,913,594,"f23r.4     qokeey.of…",[1085,1108])],
 [(109,2174,587,"f18v.3     qokshy",[2389]),
  (118,266,860,"f23r.8     qokshy",[460])],
 [(109,1922,506,"f18v.2     okshy",[2094]),
  (118,412,936,"f23r.9     ok,shy",[574])],
 [(109,1552,761,"f18v.5     …ees.yk…",[1688]),
  (118,1314,971,"f23r.9     …eees.y.o…",[1452])]
]
paper,ink,teal = "#FAF8F3","#192F3C","#07636D"
out = Image.new("RGB",(1540,1840),paper)
draw = ImageDraw.Draw(out)
def write(x,y,s,size=26,bold=False,c=ink):
    f = ImageFont.truetype("DejaVuSans"+("-Bold" if bold else "")+".ttf",size)
    draw.text((x,y),s,font=f,fill=c)
write(40,16,"What matches on f18v and f23r?",43,True)
write(41,80,"The ticks point to the small curves in rows 1–2, the raised mark in 3–4 and the interval before y in 5.",25,False,teal)
y = 138
for i,row in enumerate(panels):
    draw.line((40,y,1500,y),fill="#baccc8",width=2)
    scale = 3 if i==4 else 2
    for j,(n,x0,y0,desc,xs) in enumerate(row):
        x = 40+j*740
        write(x,y+10,desc,28,True)
        w,h = 720//scale,240//scale
        pic = pages[n].crop((x0,y0,x0+w,y0+h))
        out.paste(pic.resize((720,240),Image.Resampling.LANCZOS),(x,y+72))
        for u in xs:
            z = x+scale*(u-x0)
            draw.polygon([(z-8,y+51),(z+8,y+51),(z,y+70)],fill=teal)
    y += 325
write(40,y+5,"Beinecke MS 408   /   Yale 1006109 and 1006118   •   Source pixels enlarged 2× in rows 1–4 and 3× in row 5.",23)
out.crop((0,0,1540,y+56)).save("details.jpg",quality=95,subsampling=0)
