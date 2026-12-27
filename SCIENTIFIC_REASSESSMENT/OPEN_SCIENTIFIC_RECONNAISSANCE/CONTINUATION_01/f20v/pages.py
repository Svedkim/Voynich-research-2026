"""Run with one or more TIFF directories as arguments."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import random,string,sys
def sources(n):
 for d in sys.argv[1:]:
    for p in Path(d).glob('*1006%03d.tif'%n):
        return Image.open(p).convert('RGB')
 raise FileNotFoundError(n)
def mk(seq,w,h,cols,name):
 seq=list(seq)
 r=Image.new('RGB',(cols*w,(h+31)*((len(seq)+cols-1)//cols)),'#f6f5ef')
 for k,(n,label) in enumerate(seq):
    a=(k%cols)*w;b=(k//cols)*(h+31)
    ImageDraw.Draw(r).text((a+10,b+2),label,font=ImageFont.truetype('DejaVuSans-Bold.ttf',21),fill='#143244')
    im=sources(n)
    im.thumbnail((w-6,h-4),Image.Resampling.LANCZOS)
    r.paste(im,(a+(w-im.width)//2,b+30))
 r.save(name+'.jpg',quality=91,subsampling=0)
ids=list(range(108,123))+[102,104,128,130,181]
random.Random(241).shuffle(ids)
mk(zip(ids,string.ascii_uppercase),266,361,5,'shuffled')
with open('pages.tsv','w') as w:
 w.write('letter\tyale\tfolio\n')
 for tag,n in zip(string.ascii_uppercase,ids):
    folio='f54v' if n==181 else 'f'+str((n-72)//2)+'rv'[n%2]
    w.write(f'{tag}\t{1006000+n}\t{folio}\n')
mk([(113,'f20v'),(115,'f21v'),(117,'f22v')],525,750,3,'plants')
