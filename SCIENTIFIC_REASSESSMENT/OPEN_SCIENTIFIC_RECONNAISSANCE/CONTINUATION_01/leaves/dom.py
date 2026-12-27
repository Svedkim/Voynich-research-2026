"""Run python dom.py TIFF_DIRECTORY [MORE_TIFF_DIRECTORIES ...]
Python 3 with Pillow and DejaVu Sans. Outputs dom.jpg and dom.tsv."""
import csv
import hashlib
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont

# Half-open coordinates on the unrotated Yale TIFFs. The four boxes per
# row isolate the preceding stroke and each of the three following bodies.
cases = [
 (1006109,"f18v.10","ykol.dom","Last row of the text",
  "85738916db2410ee1a6f5c9c41cd9ff1bf39d19115de8d081c29aca192abc251",
  [(2167,1201,2206,1247),(2229,1196,2262,1247),(2263,1200,2296,1247),(2297,1196,2337,1247)]),
 (1006118,"f23r.1","pydchdom.chy","First group on the first row",
  "026a7d4c704c23696a9ad9b75900be5e29184bcda4bfeed1d3abe8dc8774c50e",
  [(402,422,435,458),(436,408,461,456),(461,419,481,457),(482,409,518,457)]),
 (1006111,"f19v.8","qokchs.dom","First row of paragraph two",
  "a47656c4a22187b3fdf020724b7cc9764ef856bb36f07e5f502f08735ec60342",
  [(1641,1016,1676,1073),(1687,1016,1723,1073),(1723,1040,1747,1072),(1747,1030,1783,1072)]),
 (1006116,"f22r.2","ckhy.dom","Second row of paragraph one",
  "00f7eef26ec615298c2594482af0fe683016187ba2dd2258f927ef99e3dd7b09",
  [(1797,556,1827,590),(1831,540,1859,590),(1860,550,1887,586),(1888,555,1923,589)])]

def points(gray, box, threshold):
    x,y,r,b = box
    return [(u,v) for u in range(x,r) for v in range(y,b) if gray[u,v] < threshold]

def gap(a,b):
    return round(min((x-u)**2+(y-v)**2 for x,y in a for u,v in b)**.5,1)

photographs = {}
with open("dom.tsv","w",encoding="utf-8",newline="") as table:
    w=csv.writer(table,delimiter="\t",lineterminator="\n")
    w.writerow(["oid","locus","ZL_fragment","gray_lt","before_d","d_to_o","o_to_m"])
    for oid,locus,reading,position,digest,boxes in cases:
        source=next(p for d in sys.argv[1:] for p in Path(d).glob(f"*{oid}.tif"))
        assert hashlib.sha256(source.read_bytes()).hexdigest()==digest
        photo=Image.open(source).convert("RGB")
        photographs[oid]=photo
        gray=photo.convert("L").load()
        for cutoff in (120,125,135):
            marks=[points(gray,b,cutoff) for b in boxes]
            w.writerow([oid,locus,reading,cutoff]+[gap(a,b) for a,b in zip(marks,marks[1:])])

# First a wider context, then a magnification with unaltered proportions.
# The small triangle in the margin indicates the centre of the o.
locations=[((1870,1039),(2145,1159),2280),
           ((216,281),(350,374),470),
           ((1280,900),(1613,999),1734),
           ((1418,405),(1753,510),1874)]
plate=Image.new("RGB",(1530,2050),"#FAF8F4")
draw=ImageDraw.Draw(plate)
ink="#193338"
muted="#486665"
def title(x,y,text,sz,bold=False,fill=ink):
    face=ImageFont.truetype("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",sz)
    draw.text((x,y),text,fill=fill,font=face,anchor="lt")
title(34,29,"Four renderings of the sequence transcribed dom",43,True)
title(36,104,"Wider details at source scale, then 3× enlargements. Each pointer marks the middle sign.",28,False,muted)
for i,((oid,locus,reading,position,_,_),((u,v),(a,b),ox)) in enumerate(zip(cases,locations)):
    x,y=36+744*(i%2),176+923*(i//2)
    title(x,y,f"{locus}     {reading}",33,True)
    title(x,y+54,position,26,False,muted)
    for offset,x0,y0,z in [(119,u,v,1),(459,a,b,3)]:
        h=303 if z==1 else 420
        tile=photographs[oid].crop((x0,y0,x0+714//z,y0+h//z))
        plate.paste(tile.resize((714,h),Image.Resampling.BICUBIC),(x,y+offset))
        c=x+(ox-x0)*z
        r=y+offset-3
        draw.polygon([(c-10,r-17),(c+10,r-17),(c,r)], fill="#A4401F")
title(36,2001,"Beinecke Rare Book and Manuscript Library, Yale University   /   MS 408   /   1006109, 1006118, 1006111, 1006116",23,False,muted)
plate.save("dom.jpg",quality=93,subsampling=0)
