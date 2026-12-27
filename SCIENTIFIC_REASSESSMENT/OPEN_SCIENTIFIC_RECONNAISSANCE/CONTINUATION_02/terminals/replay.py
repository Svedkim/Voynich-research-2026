"""Run python replay.py PACK_PATH TIFF_DIRECTORY (Pillow with DejaVuSans).
Outputs beside this script. Endpoints are manual readings, not detections.
"""
import csv, hashlib, re, sys
from pathlib import Path
from collections import Counter
from PIL import Image, ImageDraw, ImageFont

out = Path(__file__).resolve().parent
pack = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest() == "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52"
blocks = pack.decode().split('===== BEGIN SOURCE: ')[1:6]
records = {b.split()[0]:dict(re.findall(r"^<(f(?:1[7-9]|2[0-4])[rv]\.\d+),.P0>[ \t]+(.*)$", b, re.M)) for b in blocks}
zl = records["ZL3b-n.txt"]
def sheet(k):
    n = int(k[1:3])
    return 'C'+str(min(n-16,25-n))
def cleaned(k):
    return re.sub(r'<[^>]*>', '', zl[k]).strip()
for sh in ('C1','C2','C3','C4'):
    counts = Counter(cleaned(k)[-1] if cleaned(k)[-1] in 'gmyn' else 'other' for k in zl if sheet(k)==sh)
    print(sh,sum(counts.values()),counts)
s_set = {k for k in zl if re.search(r'[.,]s(?:[.,]g)?$',cleaned(k))}
assert s_set == set('f24r.15 f24r.18 f18v.2 f23v.1 f19v.6 f20v.8 f21r.9'.split())
# locus, x of s/n, rightmost x, upper locus number & x, lower locus number & x
# For f23r.2 the short paragraph closing .3 is recorded separately.
marks = [
('f18v.2',2613,2655,1,2667,3,2634),
('f21r.9',1877,1877,8,1903,10,1934),
('f23r.2',2026,2062,1,2091,4,2062),
('f18r.2',2213,2213,1,2220,3,2213),
('f20r.6',2004,2004,5,1977,7,1970),
('f21r.2',1957,1957,1,1967,3,1560),
('f21v.2',2487,2487,1,2484,3,2478),
('f23v.9',2353,2410,8,2430,10,2384),
('f23v.11',2410,2410,10,2384,None,None)]
with (out/'reach.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('locus anchor_right end_right above_line above_right below_line below_right extension above_minus_anchor below_minus_anchor'.split())
    for k,a,b,p,x,q,y in marks:
        w.writerow([k,a,b,p,x,q,y,b-a,x-a,y-a if y else None])
# Three plates, every tile one native pixel per output pixel. Dot beside
# each photograph identifies the baseline of interest without covering ink.
plates = {
'pair':(1,1170,320,[
 ('f18v.2',1620,425,585,'qokchy.qokchy.s.g'),
 ('f21r.9',1370,1230,1415,'cthody.cthy.s')]),
'contexts':(2,420,196,[
 ('f24r.15',940,1420,1525,'dal.s'),
 ('f24r.18',940,1633,1734,'chol.s'),
 ('f23v.1',2060,406,506,'qotchar.s'),
 ('f19v.6',1450,771,870,'chocthy.s'),
 ('f20v.8',1600,1140,1252,'daiin.d.s'),
 ('f23r.3',884,510,606,'cth[?:o].g'),
 ('f23v.9',2080,998,1105,'chees.g'),
 ('f23v.11',2080,1139,1244,'ols')]),
'n':(2,450,314,[
 ('f23r.2',1670,392,548,'okchol.dain,g'),
 ('f18r.2',1860,418,576,'chol.dain'),
 ('f20r.6',1670,860,1034,'choiin.daiin'),
 ('f21r.2',1620,640,818,'cthy.daiin'),
 ('f21v.2',2140,466,645,'tchol.daiin'),
 ('f23r.5',1370,589,745,'dol.dain (paragraph end)')])}
font = ImageFont.truetype('DejaVuSans.ttf',18)
with (out/'passages.csv').open('w', newline='') as f:
    w=csv.writer(f)
    w.writerow('plate locus sheet TIFF SHA256 crop_left crop_top width height focus_y'.split()+list(records))
    for name,(cols,cw,ch,rows) in plates.items():
        plate = Image.new('RGB',((cw+32)*cols,(ch+53)*(len(rows)//cols)+10),'#f5f2eb')
        d=ImageDraw.Draw(plate)
        for i,(k,a,b,y,ending) in enumerate(rows):
            t = Path(sys.argv[2])/f"1006{106+2*(int(k[1:3])-17)+(k[3]=='v')}.tif"
            w.writerow([name,k,sheet(k),t.name,hashlib.sha256(t.read_bytes()).hexdigest(),a,b,cw,ch,y]+[records[s].get(k,'') for s in records])
            x0=22+(i%cols)*(cw+32)
            y0=43+(i//cols)*(ch+53)
            d.text((x0,y0-32),f'{sheet(k)}   {k}      {ending}',font=font,fill='#173754')
            with Image.open(t) as im:
                assert a+cw <= im.width and b+ch <= im.height
                plate.paste(im.crop((a,b,a+cw,b+ch)),(x0,y0))
            yy=y0+y-b
            d.ellipse((x0-16,yy-4,x0-8,yy+4),fill='#a43515')
        plate.save(out/(name+'.jpg'),quality=93,subsampling=0)
