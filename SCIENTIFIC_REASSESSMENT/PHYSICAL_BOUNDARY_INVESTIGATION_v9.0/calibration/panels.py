"""Prepare the calibration packets and provenance. Requires Pillow, native TIFFs and v3 manifest."""
import csv, hashlib,random,sys,zipfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
src,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)
sites=list(csv.DictReader((D/'nomination.csv').open()))
random.Random(41426).shuffle(sites)
m=list(csv.DictReader((src/'manifest.csv').open(encoding='utf-8-sig')))
def digest(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert digest(src/'01.zip')==m[0]['archive_sha256']=='1c8d6f238031c655cfc62f30d46372887b60b1db8f2a00fae727dc10a926cd95'
with zipfile.ZipFile(src/'01.zip') as archive:
 ix=[]
 for p in sorted({r['page'] for r in sites}):
  item,=[item for item in m if '_'+p+'_' in item['image_filename']]
  n=item['image_filename'];data=archive.read(n)
  assert int(item['zip_crc32'],16)==archive.getinfo(n).CRC
  if not (src/n).exists():(src/n).write_bytes(data)
  assert (src/n).read_bytes()==data
  ix.append(dict(page=p,file=n,crc32=item['zip_crc32'],sha256=digest(src/n)))
def write(file,rows):
 with open(file,'w',newline='') as f:
  w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
write(out/'TIFF.csv',ix)
for i,r in enumerate(sites):
 r['ID']='C%02d'%(i+1)
write(out/'key.csv',sites)
# All figures display source pixels, ruler marks are relative to field origin.
for mode in ['masked','visible']:
 for j in range(0,len(sites),4):
  page=Image.new('RGB',(2000,4*277),'white')
  for k,r in enumerate(sites[j:j+4]):
   x,y=int(r['left']),int(r['centre'])
   im=Image.open(next(src.glob('MS408_'+r['page']+'_*'))).convert('RGB')
   width=min(im.width-x,1850)
   if r['kind']=='clip':width=340
   panel=im.crop((x-65,y-108,x+width,y+109))
   if mode=='masked':
    d=ImageDraw.Draw(panel)
    for t in sites:
     if t['page']==r['page']:
      mid=108+int(t['centre'])-y
      d.rectangle((185,mid-33,panel.width,mid+33),fill='#c2cbd0')
   a=Image.new('RGB',(2000,277),'#fafafa');a.paste(panel,(20,30))
   d=ImageDraw.Draw(a)
   for b in range(0,width,20):
    for yp,sg in [(30,-1),(247,1)]:
     d.line((85+b,yp,85+b,yp+sg*(10 if b%100==0 else 4)),fill='black')
     if b%100==0:d.text((85+b,yp+sg*20),str(b),anchor='mm',fill='black',font_size=15)
    if mode=='masked' and b>=120:
     d.line((85+b,132 if b%100==0 else 136,85+b,144 if b%100==0 else 140),fill='#263250')
     if b%100==0:d.text((85+b,121),str(b),anchor='mm',fill='#263250',font_size=14)
   for x0 in (14,90+width):
    for z in [-11,11]:d.line((x0-5,138+z,x0+4,138+z),fill='red',width=2)
    d.line((x0-9,138,x0+10,138),fill='#0042bb',width=2)
   d.text((4,2),r['ID'],font_size=20,fill='#15477a')
   page.paste(a,(0,277*k))
  page.save(out/(mode+str(1+j//4)+'.jpg'),quality=96,subsampling=0)
