"""python plate.py DIRECTORY   (contains originals under 01.zip, 02.zip, 03.zip or canonical ZIP names)"""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from io import BytesIO
import sys
from PIL import Image, ImageDraw, ImageFont
root=Path(sys.argv[1])
cache={}
def crop(n,box):
    if n not in cache:
        k='01' if n<1006093 else ('02' if n<1006113 else '03')
        with ZipFile(next(root.glob('*'+k+'.zip'))) as z:
            name=next(p for p in z.namelist() if p.endswith(str(n)+'.tif'))
            data=z.read(name)
            print(k,name,sha256(data).hexdigest())
            cache[n]=Image.open(BytesIO(data)).convert('RGB')
    return cache[n].crop(box)
ink='#183848'
def txt(x,y,s,size=27):d.text((x,y),s,font=ImageFont.truetype('DejaVuSans.ttf',size),fill=ink)
im=Image.new('RGB',(1320,1610),'#fbf9f3')
d=ImageDraw.Draw(im)
txt(32,20,'Where does daiin.dam end?',43)
txt(32,86,'Top three details at 1.5×. The last mark of dam is aligned near the middle.',25)
for i,(n,x,y,title) in enumerate([
(1006117,1210,1060,'f22v.8     At the end of the row, below the leaf'),
(1006097,1380,2050,'f11v.2     At the stalk, with more writing across it'),
(1006118,1250,460,'f23r.2     Inside the row, followed by okchol and dain,g')]):
    h=130+297*i
    txt(35,h,title)
    im.paste(crop(n,(x,y,x+830,y+155)).resize((1245,233)),(36,h+45))
txt(34,1025,'f23v.8     Two dam endings on one row, at the petal and in open space')
im.paste(crop(1006119,(1230,914,2480,1123)),(35,1078))
for j,x in enumerate([1470,2240]):
    im.paste(crop(1006119,(x,975,x+280,1093)).resize((560,236)),(48+j*650,1305))
txt(35,1555,'f23v at 1× and 2×.  Beinecke Rare Book and Manuscript Library, Yale University, MS 408.',23)
im.save('crossing.jpg',quality=92)
im=Image.new('RGB',(1320,1150),'#fbf9f3')
d=ImageDraw.Draw(im)
txt(32,20,'The adjacent sheets of quire 1',43)
txt(32,96,'A2     f2v.5     A disputed m at the lower edge of the leaf')
im.paste(crop(1006079,(850,2180,1680,2350)).resize((1245,255)),(36,148))
txt(32,424,'A3     f3r.2–7     Compare cham at the end of row 2 and inside rows 4 and 5')
im.paste(crop(1006080,(260,615,1510,1145)),(35,480))
txt(35,1030,'Upper detail at 1.5×, lower detail at native scale. ZL readings.',25)
txt(35,1085,'Beinecke Rare Book and Manuscript Library, Yale University, MS 408.',23)
im.save('adjacent.jpg',quality=92)
