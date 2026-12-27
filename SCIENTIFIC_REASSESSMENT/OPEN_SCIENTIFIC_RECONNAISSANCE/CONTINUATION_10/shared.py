"""From this directory run python -B shared.py PACK 12.zip"""
import csv,sys,re,zipfile,io,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
def read(p):
    with open(p+'.csv') as f:return list(csv.DictReader(f))
hits=[r for r in read('T09/masks') if r['run']=='standard' and r['overlap_credit']=='1']
assert len(hits)==7
screen=read('T04/screen')
with open('shared.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('ordinal target answer side support triple pair_id RFexp RFred GC IT measurement'.split())
    for h in hits:
        support=[r for r in read('T09/supports') if r['ordinal']==h['ordinal']]
        assert sorted(r['side'] for r in support)==['left','right']
        for s in support:
            a,=[r for r in screen if r['ZL']==s['triple'] and {r['A'],r['B']}=={h['row'],s['row']}]
            w.writerow([h['ordinal'],h['row'],h['answer'],s['side'],s['row'],s['triple'],a['id'],a['RFexp'],a['RFred'],a['GC'],a['IT'],a['decision']])
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
blocks=b.decode().split('===== BEGIN SOURCE: ')[1:6]
with open('reciprocal.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['file','row','text'])
    for block in blocks:
        for row,line in re.findall(r'^<(f103v\.6|f107v\.35),.P0>[ \t]+(.+)',block,re.M):
            w.writerow([block.split()[0],row,line])
z=zipfile.ZipFile(sys.argv[2])
navy='#122f43';red='#92361a';gray='#47616b'
font=lambda n,b=False:ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
canvas=Image.new('RGB',(1320,738),'#f8f6ef')
d=ImageDraw.Draw(canvas)
d.text((34,18),'One shared sequence supplies two answers',font=font(34,True),fill=navy)
d.text((35,68),'The red group was hidden in each ZL prediction. Both answers are visible here.',font=font(23),fill=gray)
for i,(name,n,cx,cy,spans,gc) in enumerate([
    ('f103v.6',1006255,1800,522,[(1862,1992),(2014,2209),(2227,2364)],'1c79'),
    ('f107v.35',1006263,1418,2320,[(1479,1627),(1656,1852),(1886,2031)],'1c89')]):
    fn=next(s for s in z.namelist() if str(n) in s)
    src=z.read(fn)
    print(hashlib.sha256(src).hexdigest(),fn)
    im=Image.open(io.BytesIO(src)).crop((cx,cy-60,cx+670,cy+60)).convert('RGB')
    y=151+297*i
    canvas.paste(im.resize((1005,180),Image.Resampling.BICUBIC),(269,y))
    d.text((35,y+40),name,font=font(32,True),fill=navy)
    d.text((35,y+91),'Yale '+str(n),font=font(20),fill=gray)
    for j,((a,b),s,t) in enumerate(zip(spans,['shedy','qokaiin','chedy'],['2c89','4oham',gc])):
        a,b=[269+round((u-cx)*1.5) for u in (a,b)]
        color=red if i==j else navy
        d.text(((a+b)//2,y-28),s,anchor='mm',font=font(26,True),fill=color)
        d.line((a,y-5,b,y-5),width=5,fill=color)
        d.text(((a+b)//2,y+210),t,anchor='mm',font=font(24,j==2),fill=navy)
    d.text((281,y+210),'GC',anchor='lm',font=font(21,True),fill=gray)
d.text((35,689),'GC distinguishes the final groups. The two passages agree exactly in ZL.',font=font(23),fill=gray)
canvas.save('reciprocal.jpg',quality=93)
