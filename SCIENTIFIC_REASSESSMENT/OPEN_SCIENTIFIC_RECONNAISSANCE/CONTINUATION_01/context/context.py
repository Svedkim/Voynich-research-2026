"""Run python context.py PACK.txt YALE_TIFF_DIRECTORY > observations.txt.
Requires Python 3, Pillow, NumPy, SciPy and the DejaVu Sans fonts.
Crops use decoded TIFF coordinates. No resizing or filtering for distances.
"""
from pathlib import Path
import hashlib
import re
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import label, find_objects
from scipy.spatial import cKDTree

pack, folder = map(Path, sys.argv[1:])
print("Pack", hashlib.sha256(pack.read_bytes()).hexdigest())
# Intervals deliberately local, including the two paragraphs on f75v.
loci = {p + "." + str(i) for p, a, b in [
    ("f75v", 38, 49), ("f79v", 7, 9), ("f81r", 11, 13)
] for i in range(a, b+1)}
native = {}
for i, line in enumerate(pack.read_text(encoding="utf-8-sig").splitlines(), 1):
    if line.startswith("===== BEGIN SOURCE:"):
        source = line.split()[3]
        native[source] = {}
    m = re.match(r"^<([^,]+),.P0>\s+(.*)", line)
    if m and m[1] in loci:
        native[source][m[1]] = m[2]
        if source == "ZL3b-n.txt" or m[1] not in {"f75v."+str(j) for j in (38,39,40,45,46,48,49)}:
            print(source, i, line)
assert all(set(n) == loci for s,n in native.items() if s.endswith(".txt"))
for source in ("ZL3b-n.txt", "RF1b-er.txt", "IT2a-n.txt"):
    t = native[source]
    for row, s in [("f79v.8","ol.sheedy.qokeey"),("f79v.9","ol.sheey.qokeedy")]:
        assert s in t[row]
        print(source, row, s, len(s.replace(".","")), s.replace("d",""))

# f75v, ZL identifier, left x, right x, top, bottom, x between the two bodies.
rows=[
    (38, 'tolsheor', 531, 578, 1944, 1978, 558),
    (38, 'olchey', 1786, 1846, 2016, 2048, 1813),
    (39, 'qol,sheedy', 1068, 1135, 2012, 2054, 1111),
    (40, 'ol.sheedy', 1368, 1452, 2089, 2131, 1400),
    (40, 'ol,sheey', 2020, 2085, 2106, 2145, 2050),
    (41, 'ol,shey', 1343, 1425, 2140, 2176, 1382),
    (41, 'ol.shey', 1559, 1633, 2153, 2192, 1596),
    (41, 'qol,cheey', 2002, 2064, 2160, 2196, 2030),
    (42, 'o,l.sheey', 542, 599, 2174, 2212, 570),
    (42, 'qolshey', 823, 890, 2175, 2219, 846),
    (43, 'solshey', 1251, 1306, 2268, 2305, 1282),
    (44, 'olshees', 514, 571, 2328, 2376, 538),
    (44, 'ol,sheckhy', 745, 811, 2320, 2366, 775),
    (44, 'ol.chedy', 1300, 1376, 2315, 2362, 1329),
    (44, 'qol.chedy', 1585, 1655, 2322, 2359, 1624),
    (44, 'qolchedy', 2193, 2240, 2308, 2346, 2221),
    (45, 'olchedy', 866, 923, 2373, 2417, 898),
    (46, 'olchedy', 2300, 2350, 2421, 2474, 2328),
    (47, 'olshey', 738, 789, 2490, 2529, 763),
    (47, 'ol.shedy', 1284, 1355, 2506, 2557, 1320),
    (47, 'olshedy', 2212, 2260, 2494, 2538, 2241),
    (48, 'ol.cheedy', 1632, 1716, 2575, 2616, 1675),
    (49, 'qolsheol', 1200, 1263, 2615, 2658, 1242),
    (49, 'olchedy', 1447, 1495, 2612, 2655, 1470),
]
motif = re.compile(r"o[.,]?l[.,]?(?:sh|ch)")
edges = []
for i in range(38,50):
    observed = motif.findall(native["ZL3b-n.txt"]["f75v."+str(i)])
    coded = [motif.search(w)[0] for n,w,*_ in rows if n == i]
    assert observed == coded
for i,w,x0,x1,y0,y1,c in rows:
    # Exclude a tail from the row above in these two right-hand windows.
    rtop = 2521 if (i,w) == (47,"ol.shedy") else y0
    rleft = 1688 if i == 48 else c
    edges.append((209,str(i)+" "+w,(x0,y0,c,y1),(rleft,rtop,x1,y1)))

# Opposing boxes, (x0,y0,x1,y1) half open. The two sites either side of
# ol in f79v.8 and f81r.11-12 reuse the first report's windows.
additional=[
(209,'44 qol.chedy | qol,keey',(1760,2332,1795,2373),(1838,2330,1868,2357)),
(209,'44 qolchedy | chealy',(2324,2316,2356,2361),(2364,2317,2395,2346)),
(209,'47 ol.shedy | qokedy',(1440,2524,1475,2571),(1492,2518,1536,2555)),
(209,'47 olshedy | oldy',(2347,2502,2379,2540),(2393,2500,2433,2529)),
(217,'8 qotey | okedy',(1371,789,1409,828),(1439,793,1475,826)),
(217,'8 tedyol before o',(1703,783,1731,816),(1732,781,1759,805)),
(217,'8 ol | sheedy',(1760,770,1789,808),(1805,766,1832,805)),
(217,'8 sheedy | qokeey',(1931,762,1968,800),(1981,764,2020,801)),
(217,'9 ol | sheey',(1187,854,1215,882),(1253,865,1279,888)),
(217,'9 sheey | qokeedy',(1373,852,1403,894),(1442,850,1475,885)),
(220,'11 sheckhedy | ol',(1171,1395,1199,1425),(1231,1395,1268,1422)),
(220,'11 oltedy before t',(1271,1386,1300,1417),(1290,1362,1329,1386)),
(220,'12 tedy | ol',(789,1448,823,1484),(844,1444,876,1473)),
(220,'12 ol | sheedy',(883,1438,915,1473),(931,1447,962,1471)),
(220,'12 sheedy | qokeey',(1084,1450,1122,1488),(1136,1450,1177,1489))
]

# Seeds inside the o bodies. The second qolchedy o on .44 touches the q.
seeds = {
    209: [("41 ol,shey",1324,2147),("41 ol.shey",1542,2160),
          ("44 ol.chedy",1282,2331),("44 qol.chedy",1575,2337),
          ("47 olshey",720,2504),("47 ol.shedy",1268,2531),("47 olshedy",2194,2514)],
    217: [("8 okedy",1461,804),("8 tedyol",1745,786),("9 ol",1177,868)],
    220: [("11 oltedy",1255,1400),("12 ol",862,1449)]
}
folio = {209:"f75v",217:"f79v",220:"f81r"}
paths = {}
def points(gray, rect, t):
    x,y,u,v = rect
    return np.array(np.nonzero(gray[y:v,x:u] < t)[::-1]).T + [x,y]

def separation(gray, a, b, t):
    left, right = points(gray,a,t), points(gray,b,t)
    d, k = cKDTree(left).query(right)
    j = d.argmin()
    return d[j], right[:,0].min()-left[:,0].max(), left[k[j]].tolist(), right[j].tolist()

for n, f in folio.items():
    path, = folder.glob("*1006"+str(n)+".tif")
    print("\n",f,"Yale 1006"+str(n), hashlib.sha256(path.read_bytes()).hexdigest())
    paths[n] = path
    with Image.open(path) as im:
        gray = np.asarray(im.convert("L"))
    seg, _ = label(gray < 125, structure=np.ones((3,3)))
    boxes = find_objects(seg)
    for w, x, y in seeds[n]:
        k = seg[y,x]
        assert k
        b, a = boxes[k-1]
        print("o, width x height @125",w,a.stop-a.start,"x",b.stop-b.start)
    del seg, boxes
    print("Line and location            D<115  D<125  D<135   X<125   closest pair @125")
    for page,w,a,b in edges+additional:
        if page != n:
            continue
        d,x,left,right = separation(gray,a,b,125)
        lo,hi = [separation(gray,a,b,t)[0] for t in (115,135)]
        print(f"{w:28s} {lo:5.1f}  {d:5.1f}  {hi:5.1f}  {x:6d}  {left} {right}")

# Does the l belong to the same dark component as the y on the line above?
# The crop brackets both signs. This is strictly a test on the digital image.
with Image.open(paths[209]) as im:
    gray = np.asarray(im.convert("L"))
print("\nf75v l and preceding row y connected (8-neighbor) under 105 / 115 / 125 / 135")
for w, x,y,u,v in [("41 ol.shey",1562,2165,1574,2115),
                   ("44 qol.chedy",1596,2340,1593,2290),
                   ("44 qolchedy",2199,2328,2216,2283)]:
    a,b = x-40,v-28
    q = gray[b:y+30,a:x+58]
    for t in (105,115,125,135):
        r,_ = label(q<t,structure=np.ones((3,3)))
        assert r[y-b,x-a] and r[v-b,u-a]
        print(w,t,bool(r[y-b,x-a]==r[v-b,u-a]))

def plate(file, title, subtitle, panels):
    bg, ink, cue = "#FAF8F3", "#192F3C", "#07636D"
    out = Image.new("RGB",(1660,1580),bg)
    d = ImageDraw.Draw(out)
    def write(x,y,s,size,bold=False,c=ink):
        face = "DejaVuSans" + ("-Bold" if bold else "") + ".ttf"
        font = ImageFont.truetype(face,size)
        assert x+d.textlength(s,font) < 1644
        d.text((x,y),s,font=font,fill=c)
    write(40,20,title,44,True)
    write(41,85,subtitle,26,False,cue)
    y=143
    for row in panels:
        d.line((40,y,1620,y),fill="#bfceca",width=2)
        for j,(n,x0,y0,desc,ticks) in enumerate(row):
            w=790 if len(row)==1 else 390
            h=138 if n==209 else 106
            x=40+800*j
            write(x,y+12,desc,28,True)
            with Image.open(paths[n]) as im:
                pic=im.crop((x0,y0,x0+w,y0+h)).convert("RGB")
            out.paste(pic.resize((2*w,2*h),Image.Resampling.LANCZOS),(x,y+73))
            for u in ticks:
                a=x+2*(u-x0)
                d.polygon([(a-10,y+53),(a+10,y+53),(a,y+71)],fill=cue)
        y += 101+2*h
    write(40,y+2,"Yale University Library   /   Beinecke MS 408      •      Upright crops at twice the source size. Ticks locate the gaps.",23)
    out.crop((0,0,1660,y+53)).save(file,quality=95,subsampling=0)

plate("f75v.jpg","Three comparisons in two neighboring paragraphs",
      "f75v   /   Yale 1006209      •      The first row is continuous. Each lower row shows two details from the same line.",[
    [(209,1115,2077,"41      ol,shey   ol.shey     ·     19.2 and 27.3 px",[1378,1595])],
    [(209,1464,2260,"44      qol.chedy     ·     26.0 px",[1625]),
     (209,2048,2247,"44      qolchedy     ·     8.1 px",[2218])],
    [(209,1170,2448,"47      ol.shedy     ·     29.4 px",[1316]),
     (209,2100,2434,"47      olshedy     ·     10.2 px",[2239])]
])
plate("parallel.jpg","Three comparisons around ol",
      "Details aligned on the left edge of ol. The last strip is the next line on f79v, shifted horizontally for comparison.",[
    [(217,1514,735,"f79v.8     /     1006217       … tedyol.sheedy.qokeey …",[1731,1797,1973])],
    [(220,629,1400,"f81r.12    /     1006220       … tedy.ol.sheedy.qokeey …",[833,920,1127])],
    [(217,942,814,"f79v.9     /     1006217       … ol.sheey.qokeedy …",[1234,1422])]
])
