"""Use the project pack and directory containing 1006209.tif. Picks are exploratory."""
import csv, hashlib, math, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

pack = Path(sys.argv[1]).read_bytes()
scan = Path(sys.argv[2])/'1006209.tif'
assert hashlib.sha256(pack).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
assert hashlib.sha256(scan.read_bytes()).hexdigest() == 'fddea36e4b932714a70d8b542a37ba7ed56a06c696fa19644e8678d6e7346ec5'
src = {}
for data in pack.decode().split('===== BEGIN SOURCE: ')[1:6]:
    src[data.split()[0]] = {int(n):(code,t.strip()) for n,code,t in re.findall(
        r'^<f75v\.(\d+),(.Ln)>[ \t]+(.+)',data,re.M)}
ZL = next(iter(src.values()))
assert [ZL[j][0] for j in range(18,38)] == ['@Ln','+Ln'] * 10
with open('readings.csv','w') as out:
    w=csv.writer(out)
    w.writerow(['stack','row','ZL_locator',*src])
    for n in range(18,38):
        w.writerow([(n-18)//2+1,'f75v.'+str(n),ZL[n][0],*(d[n][1] for d in src.values())])

# Hand picks relative to the crop, in the displayed order from left to right.
# Stream landing (x,y), outer x limits of two rows combined, sample y
# between the two writings, centreline of left and right streams there.
picks=[
(235,506,287,427,390,257,456),
(435,506,486,631,420,455,670),
(647,522,692,841,455,657,883),
(852,562,906,1072,490,875,1104),
(1072,608,1117,1188,532,1096,1208),
(1178,622,1205,1301,535,1209,1329),
(1308,653,1360,1452,558,1324,1482),
(1466,652,1502,1627,570,1475,1652),
(1624,681,1668,1785,604,1645,1817),
(1804,707,1844,1994,612,1817,None)]
with open('geometry.csv','w') as out:
    w=csv.writer(out)
    w.writerow('stack stream_to_head_x stream_to_head_y writing_left writing_right sample_y left_stream_x right_stream_x stack_x horizontal_choice horizontal_gap_px planar_choice planar_gap_px'.split())
    for j,p in enumerate(picks,1):
        x,y,l,r,h,u,v=p
        m=(l+r)/2
        assert m>u and (v is None or m<v)
        row=[j,*p,m]
        for vertical in [0,1]:
            order=sorted((math.hypot(m-X,vertical*(h-Y)),k) for k,(X,Y,*_) in enumerate(picks,1))
            row.extend([order[0][1],round(order[1][0]-order[0][0],2)])
        w.writerow(row)
# Consecutive streams bracket each stack. No right-hand stream is present for stack 10.
def assignments(i=1,used=()):
    if i>len(picks):
        yield used
        return
    for j in [i,i+1]:
        if j<=len(picks) and j not in used:
            yield from assignments(i+1, (*used,j))
assert list(assignments()) == [tuple(range(1,11))]

art=Image.open(scan).crop((315,995,2425,1991))
paper='#faf9f5'; navy='#172f41'; teal='#00675e'; rust='#9b3d18'; grey='#495f70'
im=Image.new('RGB',(1760,1455),paper)
d=ImageDraw.Draw(im)
def text(x,y,s,z=24,c=navy,b=False,a='la'):
    f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',z)
    d.text((x,y),s,font=f,fill=c,anchor=a)
text(36,25,'Ten stacks beside ten streams',44,navy,True)
text(36,94,'f75v   /   Green marks where a stream meets a head. Each orange triangle points to the space between two lines of writing.',24,grey)
im.paste(art.resize((1688,797),Image.Resampling.LANCZOS),(36,148))
for i,(x,y,l,r,h,u,v) in enumerate(picks,1):
    X=36+round(x*.8);Y=148+round(y*.8)
    m=36+round((l+r)*.4);z=148+round(h*.8)
    d.ellipse((X-8,Y-8,X+8,Y+8),fill=teal,outline=paper,width=2)
    d.ellipse((X-16,Y-46,X+16,Y-14),fill=teal,outline=paper,width=1)
    text(X,Y-31,str(i),17,'white',True,'mm')
    d.polygon([(m-8,z-5),(m+8,z-5),(m,z+6)],rust,outline=paper)
text(36,970,'Start on the left',28,teal,True)
text(920,970,'Check the far right',28,teal,True)
im.paste(art.crop((65,257,875,597)),(36,1025))
im.paste(art.crop((1290,411,2100,751)),(920,1025))
text(36,1379,'The first stack lies between streams 1 and 2.',22,navy,True)
text(920,1379,'The last stack has only stream 10 beside it.',22,navy,True)
text(36,1420,'Beinecke MS 408   /   Yale 1006209   •   Upper view at 80% of native dimensions. Lower details at native scale without overlays.',19,grey)
im.save('streams.jpg',quality=92,subsampling=0)

from itertools import product
from collections import Counter
counts=Counter()
for a in product(*[(i,i+1) for i in range(1,10)],(10,)):
    counts[10-len(set(a)),a[0]]+=1
with open('omissions.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['unused_streams','first_stack_to_1','first_stack_to_2','total'])
    for j in range(6):w.writerow([j,counts[j,1],counts[j,2],counts[j,1]+counts[j,2]])
