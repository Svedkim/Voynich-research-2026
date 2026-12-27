"""Use a cache directory for Yale Voyager tiles, add --fetch to download missing tiles.
python older.py CACHE [--fetch]
"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from hashlib import sha256
from math import atan2,degrees
from urllib.request import urlopen
import csv,sys
root=Path(sys.argv[1]);root.mkdir(exist_ok=True,parents=True)
source='f71v_f72r1_f72r2_f72r3'
hashes=[]
manifest=Path(__file__).with_name('tiles.tsv')
prev={}
if manifest.exists():
 with open(manifest) as f:
    prev={item['file']:item['sha256'] for item in csv.DictReader(f,delimiter='\t')}
def mosaic(x,y,w,h):
 im=Image.new('RGB',(w*256,h*256))
 for i in range(x,x+w):
    for j in range(y,y+h):
        url=f'https://voynich.jasondavies.com/{source}/6/{j}/{i}.webp'
        file=root/f'{source}_6_{j}_{i}.webp'
        if not file.exists() and '--fetch' in sys.argv:
            file.write_bytes(urlopen(url,timeout=30).read())
        hsh=sha256(file.read_bytes()).hexdigest()
        if prev:assert hsh==prev[file.name]
        hashes.append([file.name,hsh,url])
        im.paste(Image.open(file).convert('RGB'),((i-x)*256,(j-y)*256))
 return im

# Local medallion windows start at tile (4,4), (12,4). Text at (6,2), (14,2).
# Text points use global pixels at level 6. Each green chord was chosen from
# an isolated central crop by a second reader with no access to the text comparison.
cases=[('Light Taurus',4,(508,640),(272,790),(450,893),(1969,666),(2063,710)),
       ('Dark Taurus',12,(672,612),(492,801),(668,865),(4005,581),(4081,603))]
paper='#f6f5ef';ink='#132f40';red='#a53719';sea='#006963'
z=Image.new('RGB',(1500,1360),paper);d=ImageDraw.Draw(z)
def label(x,y,s,n=24,b=False):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n),fill=ink)
def mark(x,y,c,r=8):
 d.ellipse((x-r,y-r,x+r,y+r),outline='white',width=5)
 d.ellipse((x-r+1,y-r+1,x+r-1,y+r-1),outline=c,width=3)
label(32,24,'Taurus on the earlier Yale photograph',38,True)
label(34,84,'Four windows from Voyager. The marks on the ground were picked without seeing the text windows.')
for j,(title,i,c,p,q,a,o) in enumerate(cases):
 x=30+735*j
 im=mosaic(i,4,4,5)
 text=mosaic(i+2,2,3,2)
 cx,cy=c[0]+i*256,c[1]+1024
 def bear(m):return degrees(atan2(m[0]-cx,cy-m[1]))
 gn=degrees(atan2(q[1]-p[1],q[0]-p[0]))
 print(title,'center',cx,cy,'ground',gn,'a',bear(a),'o',bear(o),'a minus ground',bear(a)-gn)
 label(x,146,title,29,True)
 off=(125,276) if j==0 else (295,251)
 z.paste(im.crop((*off,off[0]+705,off[1]+705)),(x,196))
 for m in [c,p,q]:
    mark(x+m[0]-off[0],196+m[1]-off[1],sea if m!=c else ink)
 z.paste(text.crop((30,5,735,270)),(x,922))
 for m in [a,o]:
    u=x+m[0]-(i+2)*256-30
    v=922+m[1]-512-5-22
    d.polygon([(u-9,v-17),(u+9,v-17),(u,v)],fill=red,outline='white')
 label(x,1215,'First a    %.1f°        Ground normal    %.1f°'%(bear(a),gn),24,True)
 label(x,1264,'Difference    %+.1f°      /      First o    %.1f°'%(bear(a)-gn,bear(o)))
label(32,1312,'Yale, Beinecke MS 408, f71v and f72r1. Upper and lower windows use the same pixel scale.',21)
z.save('older.jpg',quality=94,subsampling=0)
with open('tiles.tsv','w') as f:
 csv.writer(f,delimiter='\t',lineterminator='\n').writerows([['file','sha256','url']]+hashes)
