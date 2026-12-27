"""Run with two arguments, the 1006203 TIFF and the transliteration pack."""
from pathlib import Path
from math import atan2, degrees, asin, hypot, sin, cos, radians
import sys, csv, hashlib, re
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import map_coordinates

base = Path(__file__).resolve().parent
src, pack = map(Path, sys.argv[1:])
for item, expected in [(src,'c52444f1f8eead5b08080ec442979259542500cbb2ace7e2d75204111a7c360c'),
                       (pack,'8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')]:
    assert hashlib.sha256(item.read_bytes()).hexdigest()==expected, item
cx,cy = 7015,1450
# Manual loop centres, original TIFF, upper-left pixel (0,0)
picks = [(1,'okeey',5996,1076),(1,'oteo',6133,813),(1,'okeos',7985,969),
         (14,'oteos',6869,636),(34,'oteos',7047,1647)]
def angle(x,y):
    return degrees(atan2(x-cx,cy-y))%360
with (base/'loops.csv').open('w',newline='') as handle:
    w = csv.writer(handle)
    w.writerow(['locus','ZL','x','y','radius_px','deg_CW','max_delta_deg_center10px'])
    for line,word,x,y in picks:
        r = hypot(x-cx,y-cy)
        w.writerow([f'f72r3.{line}',word,x,y,round(r,2),round(angle(x,y),3),round(degrees(asin(10/r)),3)])
with (base/'readings.csv').open('w',newline='') as handle:
    w = csv.writer(handle)
    w.writerow(['source','locus','exact_dot_count','raw_line'])
    for part in pack.read_text().split('===== BEGIN SOURCE: ')[1:6]:
        name = part.split()[0]
        for n in (1,14,26,34):
            line = next(i for i in part.splitlines() if i.startswith(f'<f72r3.{n},@Cc>'))
            words = re.sub('<[^>]*>','',line).strip().split('.')
            count = words.count('okcos' if name.startswith('GC') else 'oteos')
            assert count == int(n in (14,34))
            if n == 1:
                assert words[2] == ('okco' if name.startswith('GC') else 'oteo')
            w.writerow([name,f'f72r3.{n}',count,line])
im = Image.open(src).crop((5500,0,8865,3018)).convert('RGB')
a = np.asarray(im)
def sample(x,y):
    return Image.fromarray(np.stack([map_coordinates(c,[y,x-5500],order=1)
                                    for c in a.transpose(2,0,1)],axis=2))
def polar(lo,hi,rl,rh,m):
    t = np.deg2rad(np.arange((hi-lo)*m)/m + lo)[None,:]
    r = np.arange(rh,rl,-1)[:,None]
    return sample(cx+r*np.sin(t),cy-r*np.cos(t))
ink,teal,light = '#142e43','#006961','#dce7ee'
def label(x,y,text,size=24,color=ink,bold=False):
    font = ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf',size)
    d.text((x,y),text,fill=color,font=font)
q = Image.new('RGB',(1600,1340),'white')
d = ImageDraw.Draw(q)
label(32,20,'Cancer   /   The four circular texts on f72r3',34,bold=True)
label(32,73,'Clockwise from scan top   •   Vertical cuts follow constant angles   •   The inner bands stretch horizontally')
left = 214
for j,(start,end,fill) in enumerate([(258,274,light),(274,290,light),(290,306,teal),(306,322,light),(322,338,light)]):
    u = left+16*(start-258)
    d.rectangle((u,125,u+254,170),fill)
    label(u+44,132,f'{start}° – {end}°',22,'white' if j==2 else ink,True)
for i,(line,rl,rh) in enumerate([(1,1020,1180),(14,755,895),(26,465,605),(34,116,256)]):
    v = 188+183*i
    label(32,v+40,f'f72r3.{line}',24,bold=True)
    label(32,v+79,f'r {rl}–{rh}',19)
    q.paste(polar(258,338,rl,rh,16),(left,v))
    for b in [274,290,306,322]:
        u = left+16*(b-258)
        for offset in (-9,rh-rl):
            d.rectangle((u-2,v+offset,u+2,v+offset+8),teal if b in (290,306) else ink)
label(32,919,'The outer text resumes at the fold near 290°. Its third readable group is oteo, with the opening loop near 306°.',23,bold=True)
label(32,1078,'Outer .1',24,bold=True)
label(32,1117,'r 990–1210',19)
q.paste(polar(226,306,990,1210,16),(left,1022))
for b in [226,234,242,250,258,266,274,282,290,298,306]:
    u = left+16*(b-226)
    label(u-25,978,f'{b}°',20,teal if b==290 else ink)
    d.rectangle((u-2,1006,u+2,1021),teal if b==290 else ink)
label(32,1273,'Yale University Library   /   Beinecke MS 408   /   1006203   •   Centre (7015, 1450)   •   Radii in scan pixels',21)
q.save(base/'bands.jpg',quality=94,subsampling=0)
q = Image.new('RGB',(1560,1350),'white')
d = ImageDraw.Draw(q)
label(32,20,'Cancer   /   Where the writing resumes',35,bold=True)
label(32,82,'Gemini at left, Cancer at right   •   Scan orientation',22,teal,True)
label(833,82,'Rotated details   •   Tick marks locate the first o',22,teal,True)
q.paste(im.crop((150,465,910,1605)),(32,132))
for i,(line,word,x,y) in enumerate(picks):
    v = 129+i*232
    t = radians(angle(x,y))
    dy,dx = np.mgrid[-80:87,-205:485]/2.3
    view = sample(x+dx*cos(t)-dy*sin(t),y+dx*sin(t)+dy*cos(t))
    label(834,v,f'f72r3.{line}    {word}     {angle(x,y):.1f}°     ({x}, {y})',24,bold=True)
    q.paste(view,(834,v+46))
    d.rectangle((1036,v+34,1042,v+45),teal)
    d.rectangle((1036,v+213,1042,v+224),teal)
    if i<2:
        u,z = x-5650+32,y-465+132
        d.ellipse((u-16,z-16,u+16,z+16),outline=teal,width=2)
label(32,1293,'Yale University Library   /   Beinecke MS 408   /   1006203   •   Clockwise from scan top   •   Centre (7015, 1450)',22)
q.save(base/'loops.jpg',quality=93,subsampling=0)
