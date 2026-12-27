"""Derive structural screens and observer panels from native Yale TIFFs."""
from pathlib import Path
import csv, io, hashlib, zipfile,sys
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

def read(p):
    with open(p,encoding='utf8') as f: return list(csv.DictReader(f))
def write(p,rows):
    with open(p,'w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
font=lambda s: ImageFont.truetype('DejaVuSans.ttf',s)
def pages():
    for i in range(1,4):
        src=next(Path('src').glob(f'*part{i:02}.zip'))
        with zipfile.ZipFile(src) as z:
            for name in sorted(z.namelist()):
                p=name.split('_')[1]
                if p not in sheets: continue
                raw=z.read(name)
                im=Image.open(io.BytesIO(raw)).convert('RGB')
                m=dict(page=p,sheet=sheets[p],part=i,member=name,width=im.width,height=im.height,sha256=hashlib.sha256(raw).hexdigest())
                yield p,im,m
def peaks(im):
    # Select centers by density of dark strokes in the left prefix only.
    w,h=im.size
    a=np.asarray(im.crop((int(.19*w),0,int(.32*w),h)).convert('L')).astype(float)
    s=(gaussian_filter1d(a,48,axis=0)-a>35).mean(1)
    d=gaussian_filter1d(s,8)
    cand=find_peaks(d,distance=55,height=.033)[0]
    yy=[]
    for y in cand:
        if 265<=y<h-250 and (not yy or y-yy[-1]>=200): yy.append(int(y))
    return yy
def mask(im,yy):
    out=im.copy()
    for y in yy: out.paste((67,71,79),(int(.32*im.width),y-76,im.width,y+77))
    return out
def screen(im,yy,p):
    b=mask(im,yy)
    draw=ImageDraw.Draw(b)
    for y in yy:
        for x in range(900,b.width,100):
            draw.text((x,y),str(x),font=font(30),fill='#c4c9ce',anchor='mm')
            for j in [-1,1]: draw.line((x,y+j*48,x,y+j*76),fill='white',width=3)
        draw.text((20,y),str(y),anchor='lm',font=font(52),fill='red',stroke_width=1,stroke_fill='white')
    draw.text((40,35),p,font=font(95),fill='red')
    b.resize((b.width//4,b.height//4)).save('screen/'+p+'.jpg',quality=91)
def prep():
    Path('screen').mkdir(exist_ok=True)
    src=[];bands=[]
    for p,im,m in pages():
        src.append(m)
        if sheets[p][0]=='A': continue
        yy=peaks(im)
        bands.extend(dict(page=p,y=y) for y in yy)
        screen(im,yy,p)
    write('sources.csv',src)
    write('bands.csv',bands)

sheets={}
for q,pairs in [('A',[(1,8),(2,7),(3,6),(4,5)]),('B',[(9,16),(10,15),(11,14),(13,)]),('C',[(17,24),(18,23),(19,22),(20,21)])]:
    for i,pp in enumerate(pairs,1):
        for n in pp:
            for side in 'rv':
                if q!='A' or f'f{n}{side}' in 'f2r f6r f3r f7r f8r f8v'.split(): sheets[f'f{n}{side}']=f'{q}-{i}'
if __name__=='__main__' and sys.argv[1]=='prep': prep()
