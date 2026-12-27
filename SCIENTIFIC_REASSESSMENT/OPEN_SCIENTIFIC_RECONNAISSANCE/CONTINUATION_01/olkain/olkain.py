"""Replay in an empty directory. Python 3, Pillow, numpy, scipy, DejaVu Sans.
python olkain.py PACK.txt 1006221.tif
"""
import csv
import hashlib
from pathlib import Path
import re
import sys
from statistics import median

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import label
from scipy.spatial.distance import cdist

pack, tif = map(Path, sys.argv[1:])
for file, digest in [(pack, "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52"),
                     (tif, "78005ed6fa01c2794692ba2b63122c14fe3cb276326a29cffba1d0ff426c023a")]:
    if hashlib.sha256(file.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected input {file}")
photo = Image.open(tif).convert("RGB")
gray = np.array(photo.convert("L"))

# Half-open x0,y0,x1,y1 in the unrotated TIFF. From left to right, boxes
# for preceding o, right-facing part of l, left-facing part of k. Several
# loops extend outside the boxes. The aim is to isolate the facing edges.
boxes = {
"2a":((1682,474,1720,510),(1722,470,1753,506),(1770,449,1796,501)),
"2b":((1949,470,1981,500),(1987,458,2019,497),(2021,440,2038,497)),
"3":((1210,555,1243,590),(1244,546,1279,591),(1282,534,1303,590)),
"4":((1664,600,1699,631),(1701,595,1730,634),(1740,573,1762,626)),
"8":((1557,847,1586,875),(1587,843,1615,881),(1620,824,1643,879)),
"19":((982,1568,1012,1598),(1013,1554,1037,1595),(1042,1535,1058,1589)),
"21":((1840,1651,1870,1685),(1871,1653,1902,1692),(1903,1644,1922,1692)),
"23":((1483,1774,1513,1800),(1514,1764,1549,1805),(1549,1744,1564,1804)),
"26a":((1951,1940,1980,1972),(1980,1936,2014,1975),(2015,1915,2035,1979)),
"26b":((2149,1942,2178,1973),(2178,1940,2206,1977),(2206,1920,2224,1977)),
"27":((1307,2022,1341,2060),(1342,2010,1371,2060),(1371,1999,1391,2060))}
extent = {
"2a":((1682,474,1753,510),(1770,447,1899,503)),
"2b":((1949,458,2019,502),(2021,430,2146,496))}

# Only use whole-piece envelopes for the adjacent pair. At .23 the tail
# descending from above approaches the right edge of the last sign.
readings = dict(zip(boxes, ["ol.kain", "olkain", "olkeedy", "ol,kaiin", "qolkeedy",
                           "solkeey", "qolky", "olkain", "olkeol", "olkeedy", "olkeedy"]))
outer = {
    "sar / ol": ((1628,466,1657,515),(1683,478,1719,511)),
    "kain / olkain": ((1867,469,1898,499),(1948,468,1979,500)),
    "olkain / al": ((2111,448,2144,492),(2169,458,2208,485)),
    "p1 foot / k2a top": ((1786,421,1808,447),(1770,447,1822,478)),
    "k2b foot / k3 right top": ((2019,464,2053,500),(1991,501,2041,530)),
}

def save(name, rows):
    with open(name, "w", newline="", encoding="utf-8") as out:
        w = csv.DictWriter(out, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

passages, hits = [], []
for number, line in enumerate(pack.read_text(encoding="utf-8-sig").splitlines(), 1):
    if m := re.match(r"===== BEGIN SOURCE: (\S+)", line):
        source = m[1]
    if m := re.match(r"<f81v\.(\d+),[+@]P0>\s*(.*)$", line):
        row, text = m.groups()
        if source == "ZL3b-n.txt":
            hits.extend([row] * len(re.findall(r"ol[,.]?k", text)))
        if row in {n.rstrip("ab") for n in boxes} | {"1","5"}:
            passages.append(dict(file=source, pack_line=number, source_row=line))
assert hits == [n.rstrip("ab") for n in boxes]
assert len(passages) == 55
save("passages.tsv", passages)

def pts(box, t):
    x, y, u, v = box
    return np.column_stack(np.where(gray[y:v,x:u] < t)[::-1]) + [x,y]

def distance(p, q):
    z = cdist(p, q)
    i, j = np.unravel_index(z.argmin(), z.shape)
    return dict(near_px=round(z[i,j],1), x1=p[i,0], y1=p[i,1], x2=q[j,0], y2=q[j,1])

def span(a, axis):
    return int(np.ptp(a[:,axis])) + 1

edges, pieces, checks = [], [], []
for t in [125,120,135]:
    for n, (o,l,k) in boxes.items():
        o, l, k = (pts(b,t) for b in (o,l,k))
        # On each raster line occupied by both facing marks within the o
        # height, measure distance between the closest horizontal centres.
        rows = set(l[:,1]) & set(k[:,1]) & set(range(o[:,1].min(), o[:,1].max()+1))
        gaps = [int(k[k[:,1]==y,0].min()-l[l[:,1]==y,0].max()) for y in rows]
        h = span(o,1)
        blank = k[:,0].min() - l[:,0].max() - 1
        edges.append(dict(f81v=n,ZL=readings[n],lt=t,**distance(l,k),
                          blank_cols=blank, body_median=median(gaps), body_min=min(gaps),
                          sampled_rows=len(rows), o_height=h, body_over_h=round(median(gaps)/h,2),
                          note={"19":"faint k, exclude","26a":"o near lower writing"}.get(n,"")))
    for n, windows in extent.items():
        a,b = (pts(box,t) for box in windows)
        left, right = a[:,0].max(), b[:,0].min()
        pieces.append(dict(f81v=n,lt=t,ol_first=a[:,0].min(),ol_last=left,
                           kain_first=right,kain_last=b[:,0].max(),ol_w=span(a,0),
                           blank_cols=right-left-1,kain_w=span(b,0),full=span(np.vstack([a,b]),0)))
    for key, (left,right) in outer.items():
        a, b = pts(left,t), pts(right,t)
        for dx in ([0,-18] if key.startswith("p1") else [0]):
            checks.append(dict(pair=key,lt=t,shift_second_x=dx,**distance(a,b + [dx,0])))
save("edges.tsv", edges)
save("widths.tsv", pieces)
save("neighbors.tsv", checks)

# Does any continuous path of dark pixels connect the .2 left stem to
# the .3 loop? Small windows at both ends avoid reliance on a single pixel.
contacts = []
for t in (100,120,125,135):
    c, _ = label(gray[465:550,1758:1796] < t, structure=np.ones((3,3)))
    top = set(c[18:29,23:32].flat) - {0}
    bottom = set(c[45:53,26:35].flat) - {0}
    contacts.append(dict(lt=t,connected=int(bool(top & bottom)),
                         x1784_y501=gray[501,1784],x1784_y502=gray[502,1784],
                         x1784_y503=gray[503,1784]))
save("contact.tsv", contacts)

# Plates use rectangular source details only. Labels and guides stay clear
# of the crops. No local contrast correction, deskewing, or glyph warping.
ink, red, blue, grey = "#152F37", "#A53D23", "#15695F", "#4A636A"
paper = "#FAF8F3"
def make(w,h):
    global plate, pen
    plate = Image.new("RGB", (w,h),paper)
    pen = ImageDraw.Draw(plate)
def text(x,y,s,sz=24,bold=False,color=ink,align="lt"):
    family = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    pen.text((x,y),s,font=ImageFont.truetype(family,sz),fill=color,anchor=align)
def crop(box,x,y,scale,method=Image.Resampling.BICUBIC):
    tile = photo.crop(box)
    plate.paste(tile.resize((tile.width*scale,tile.height*scale),method),(x,y))
def write(name):
    plate.save(name, quality=94, subsampling=0)
make(1460,1440)
text(42,32,"Six EVA characters occupy 204 and 190 columns",39,True)
text(42,98,"f81v   /   rows 1–5, in place   ·   The repeated sequence is on row 2.",27,color=grey)
crop((1500,349,2170,696),80,155,2)
for n,y in enumerate((428,495,552,615,669),1):
    text(43,155+(y-349)*2,str(n),28,True,red if n==2 else grey,"mm")
for i,p in enumerate(pieces[:2]):
    x=42+700*i
    y=939
    text(x,885,["2a     ol.kain","2b     olkain"][i],30,True)
    # Identical 3x scale, aligned to the leftmost o and approximately to its base.
    start = p["ol_first"]-8
    top = [434,424][i]
    crop((start,top,start+220,top+89),x,y,3)
    w1,g,w2 = p["ol_w"], p["blank_cols"], p["kain_w"]
    cur = x+24
    for z, span_x, color in ((f"ol   {w1}",w1,blue),(str(g),g,red),(f"kain   {w2}",w2,blue)):
        end = cur+3*span_x
        pen.rectangle((cur,1217,end-1,1230),fill=color)
        text((cur+end)//2,1248,z,24,True,color,"mt")
        cur = end
text(42,1313,"Lower details at equal scale   ·   Teal bars show the two widths. Red marks the intervening blank columns.",23,color=grey)
text(42,1367,"Beinecke Rare Book and Manuscript Library, Yale University   /   MS 408   /   image 1006221",21,color=grey)
write("pair.jpg")

make(1460,1370)
text(40,32,"Nine other ol + k sites in the prose on f81v",39,True)
text(40,93,"Each crop at the same scale. Distances in source pixels. The dot and comma follow ZL.",25,color=grey)
for i,r in enumerate(edges[2:11]):
    x=40+(i%3)*467
    y=157+(i//3)*368
    n=r["f81v"]
    text(x,y,f'.{n}    {r["ZL"]}',28,True)
    # Guide is the midpoint of the nearest two points, not an asserted cut.
    mid=round((r["x1"]+r["x2"])/2)
    oy=pts(boxes[n][0],125)[:,1].max()
    crop((mid-85,int(oy)-78,mid+135,int(oy)+31),x,y+57,2)
    if n != "19":
        pen.polygon([(x+162,y+39),(x+178,y+39),(x+170,y+54)], fill=red)
        title = f'Nearest  {r["near_px"]:.1f}     Body median  {r["body_median"]:g}'
    else:
        title = "Faint k   ·   comparison withheld"
    text(x,y+295,title,22,color=grey)
text(40,1272,"Each triangle locates the gap. At .26a the preceding o lies close to the writing below.",23,color=grey)
text(40,1322,"Beinecke Rare Book and Manuscript Library, Yale University   /   MS 408   /   image 1006221",21,color=grey)
write("page.jpg")

# A lossless enlargement to check the contact at source pixels. The
# original gray values, rather than this plate, enter the calculation.
make(1380,990)
text(34,29,"Where the tall signs on rows 2 and 3 meet",39,True)
for i,(x,y) in enumerate([(1731,416),(1977,410)]):
    xx = 35+675*i
    text(xx,103,["2a    ·    above the k in dykain","2b    ·    above the k in shek"][i],27,True)
    crop((x,y,x+106,y+119),xx,166,6,Image.Resampling.NEAREST)
text(35,909,"6× by pixel replication   /   Yale, MS 408   /   image 1006221   /   crop origins  (1731, 416)  and  (1977, 410)",23,color=grey)
plate.save("contact.png")
