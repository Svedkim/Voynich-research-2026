"""Rebuild the masked plates. Run in this directory with the Yale archive directory as argument."""
import csv,sys,random,io,hashlib,zipfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

def read(f):
    with open(f+'.csv') as s: return list(csv.DictReader(s))

def sha(b): return hashlib.sha256(b).hexdigest()

def make(archive):
    tr=read('training')
    cases=read('centres')
    rng=random.Random(1006208)
    rng.shuffle(cases)
    fonts=ImageFont.truetype('DejaVuSans.ttf',22)
    imgs={}
    with open('sources.csv','w') as out:
        print('part,name,sha256',file=out)
        for p,part in [('f75r',8),('f75v',8),('f84r',9),('f108v',12),('f111r',13)]:
            with zipfile.ZipFile(Path(archive)/f'{part}.zip') as z:
                name,=[n for n in z.namelist() if n.startswith('MS408_'+p+'_Yale_')]
                b=z.read(name)
            print(part,name,sha(b),sep=',',file=out)
            imgs[p]=Image.open(io.BytesIO(b)).convert('RGB')
    for f,rows in [('guide',tr),('set1',cases[:16]),('set2',cases[16:])]:
        dst=Image.new('RGB',(1200,190*(len(rows)//4)),'#f8f6ef')
        draw=ImageDraw.Draw(dst)
        for i,r in enumerate(rows):
            x,y=int(r['x']),int(r['y'])
            a,b=i%4*300,i//4*190
            roi=imgs[r['page']].crop((x-34,y-18,x+34,y+18))
            dst.paste(roi.resize((272,144),Image.Resampling.LANCZOS),(a+14,b+36))
            label=('A' if r['class']=='C' else 'B') if f=='guide' else str(cases.index(r)+1)
            draw.text((a+150,b+16),label,'#1c383c',font=fonts,anchor='mm')
        dst.save(f+'.jpg',quality=95,subsampling=0)
if __name__=='__main__':
    make(sys.argv[1])
