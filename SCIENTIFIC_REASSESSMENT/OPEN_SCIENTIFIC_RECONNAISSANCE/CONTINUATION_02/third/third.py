"""python third.py PACK.txt TIFF_FOLDER > measurements.txt
Requires Pillow, NumPy, SciPy and DejaVu Sans. The figure is written beside the script.
"""
from pathlib import Path
import hashlib, sys, re

from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.spatial.distance import cdist

pack, root = map(Path, sys.argv[1:])
def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()
print('Pack', digest(pack))
for i,row in enumerate(pack.read_text(encoding='utf-8-sig').splitlines(),1):
    if row.startswith("===== BEGIN SOURCE:"):
        name = row.split()[3]
    if re.match(r"^<f(18v\.6|23r\.9|113r\.3[456]),",row):
        print(i,name,row)
photos = {}
for n in (109,118,270):
    file, = root.glob(f"*1006{n}.tif")
    with Image.open(file) as im:
        photos[n] = im.convert('RGB')
    print("Yale",1006000+n,photos[n].size,digest(file))
gray = {n:np.array(im.convert('L')) for n,im in photos.items()}

# Unchanged windows from Continuation 01 leaves/compare.py, followed by local analogues.
edges = [
 (109,"18v.6 otchy.qokeees",(1895,885,1936,934),(1940,883,1980,931)),
 (109,"18v.6 qokeees.chy",(2125,866,2164,922),(2175,886,2204,921)),
 (118,"23r.9 she.qokeees",(1210,1003,1238,1038),(1250,998,1285,1035)),
 (118,"23r.9 qokeees.y",(1415,981,1448,1047),(1454,1010,1489,1047)),
 (118,"23r.9 qokeees.y omit tip",(1415,981,1440,1047),(1454,1010,1489,1047)),
 (270,"113r.35 lkeeos.aiin",(645,2195,681,2239),(694,2211,736,2243)),
 (270,"113r.35 aiin.qokeees",(769,2206,812,2257),(822,2220,866,2269)),
 (270,"113r.35 qokeees.okchedy",(981,2200,1024,2254),(1031,2219,1067,2256)),
 (270,"113r.35 okchedy.qotaiin",(1179,2225,1212,2263),(1220,2230,1258,2267)),
]
print("Selected distances in TIFF pixels at L < 115, 125, 135. At 125 also horizontal separation and nearest pixels.")
for n,w,a,b in edges:
    print(w,a,b)
    row = []
    for t in (115,125,135):
        def points(box):
            x,y,u,v = box
            return np.array(np.nonzero(gray[n][y:v,x:u]<t)[::-1]).T+[x,y]
        l,r = points(a),points(b)
        d = cdist(l,r)
        i,j = np.unravel_index(d.argmin(),d.shape)
        row.append(round(float(d[i,j]),1))
        if t==125:
            info = int(r[:,0].min()-l[:,0].max()),l[i].tolist(),r[j].tolist()
    print(' ',row,*info)

from scipy.ndimage import label
samples = [('shee[o]',477,2213), ('lkee[o]s',622,2226), ('q[o]keees',889,2240),
           ('qokee[e]s',974,2237), ('[o]kchedy',1058,2236)]
print('f113r.35. Can the pale seed reach the edge of the 33 x 29 window by steps up/down/left/right?')
for name,x,y in samples:
    m = gray[270][y-14:y+15,x-16:x+17]
    row = []
    for t in (115,125,135):
        regions,_ = label(m>=t)
        idx = regions[14,16]
        assert idx>0
        edge = np.concatenate((regions[0],regions[-1],regions[:,0],regions[:,-1]))
        row.append('open' if idx in edge else 'closed')
    print(name,x,y,*row)

paper,ink,teal = '#FAF8F3','#192F3C','#07636D'
plate = Image.new('RGB',(1640,1480),paper)
d = ImageDraw.Draw(plate)
def write(x,y,txt,size=26,bold=False,c=ink,anchor='lt'):
    font = ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),txt,fill=c,font=font,anchor=anchor)
def show(n,box,x,y,w):
    crop = photos[n].crop(box)
    h = round(crop.height*w/crop.width)
    plate.paste(crop.resize((w,h),Image.Resampling.LANCZOS),(x,y))
    return y+h
def tick(x,y):
    d.line((x,y+2,x,y+18),fill=teal,width=4)
write(40,25,'The third qokeees',45,True)
write(40,90,'f113r.34–36   /   The target is in the second line of the starred paragraph.',27)
show(270,(100,2060,2260,2330),40,135,1560)
write(40,360,'f113r.35   /   Five local comparisons',31,True)
bottom = show(270,(255,2165,1125,2295),40,411,1560)
for name,x,y in samples:
    pos = 40+round(1560*(x-255)/870)
    tick(pos,bottom)
    write(pos,bottom+22,name,22,True,teal,'mt')
write(40,725,'Three occurrences and one near match',31,True)
write(40,773,'Equal enlargement from the TIFFs. Ticks indicate the three low curves between k and s.',26)
for n,label,x0,y0,x,y,ticks in [
    (109,'f18v.6    …y.qokeees.ch…',1870,841,40,833,[2073,2091,2110]),
    (118,'f23r.9    …e.qokeees.y.o…',1175,957,840,833,[1366,1381,1403]),
    (270,'f113r.35    …n.qokeees.ok…',746,2180,40,1140,[941,955,971]),
    (270,'f113r.35    …o,lkeeos.ai…',401,2160,840,1140,[581,598,622])]:
    write(x,y,label,26,True)
    bottom = show(n,(x0,y0,x0+380,y0+120),x,y+32,760)
    for pos in ticks:
        tick(x+2*(pos-x0),bottom)
write(40,1444,'Beinecke MS 408   /   Yale University Library   /   1006270, 1006109, 1006118',20,c=teal)
plate.save(Path(__file__).with_name('third.jpg'),quality=89,subsampling=0)
