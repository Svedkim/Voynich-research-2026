"""Run python compare.py TIFF_DIRECTORY with Pillow and DejaVu Sans."""
import sys,hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
base=Path(sys.argv[1])
ims={}
for oid,expected in [
    (1006118,"026a7d4c704c23696a9ad9b75900be5e29184bcda4bfeed1d3abe8dc8774c50e"),
    (1006251,"da5cddbda9eb2c0b5356ad1ffb1bec1aaeb58f0397da7f56a6166af668409df5"),
    (1006110,"5c4cd361c75cd6426f2f93c63988aba79497ef01e3a27d90741f994b59a50bc7"),
    (1006253,"003e5036d21a97c74978dd4bde35a08185be0accdde078d841087f2c5f5f2490")]:
    file=next(base.glob('*'+str(oid)+'.tif'))
    assert hashlib.sha256(file.read_bytes()).hexdigest()==expected
    ims[oid]=Image.open(file)
ink='#16363c'
red='#9e3419'
def sheet(w,h):
    global page,d
    page=Image.new('RGB',(w,h),'#faf9f4')
    d=ImageDraw.Draw(page)
def label(x,y,text,s=24,color=ink,anchor='lt'):
    d.text((x,y),text,fill=color,font=ImageFont.truetype('DejaVuSans.ttf',s),anchor=anchor)
def detail(oid,box,x,y,width):
    tile=ims[oid].crop(box)
    if width!=tile.width:
        tile=tile.resize((width,round(tile.height*width/tile.width)),Image.Resampling.LANCZOS)
    page.paste(tile,(x,y))
def save(name):
    page.save(name+'.jpg',quality=92,subsampling=0)
def projection(x,left,right):
    return 6850+1000*(x-left)/(right-left)
def tick(x,y,label_text,colour):
    d.polygon([(x-7,y-14),(x+7,y-14),(x,y-1)],fill=colour)
    label(x,y-38,label_text,18,colour,'mt')
sheet(1190,1220)
label(40,22,'Where would the stems meet the bar?',35)
label(40,80,'f23r    •    The two stems and the joint between them')
detail(1006118,(300,2660,2410,3330),40,164,1110)
for x,name in [(960,'stem'),(1370,'joint'),(1835,'stem')]:
    x1=40+(x-300)*1110/2110
    x2=90+projection(x,405,2305)-6850
    tick(x1,164,name,ink)
    tick(x2,630,str(round(projection(x,405,2305))),red)
label(40,544,'213    •    Predicted positions if both sections kept their proportions')
detail(1006251,(6800,2650,7910,3160),40,630,1110)
label(40,1169,'Beinecke Library, Yale University   •   MS 408   •   1006118 and 1006251',19)
save('stems')
print('left stem, joint, right stem:',[projection(x,405,2305) for x in (960,1370,1835)])
print('left alone, right alone:',projection(960,405,1370),projection(1835,1370,2305))
sheet(1360,600)
label(30,24,'The joint and the two stalk bases on f23r, compared with 213',33)
for j,(oid,x,y,title) in enumerate([(1006118,1370,3080,'Joint'),(1006118,960,3060,'Left stem'),(1006118,1835,3050,'Right stem'),(1006251,7300,3010,'213')]):
    label(28+j*330,87,title)
    detail(oid,(x-80,y-116,x+80,y+94),28+j*330,124,320)
label(28,565,'All four details at 2× linear scale   •   Beinecke Library, Yale University   •   MS 408',19)
save('junctions')
sheet(1370,1250)
label(30,22,'What survives at the top of the root?',35)
label(30,84,'f19r   •   Full plant, lower portion')
label(703,84,'f102v1   •   Fragment 240')
detail(1006110,(690,1660,2350,3540),30,134,640)
detail(1006253,(1130,1760,1970,2712),703,134,640)
label(30,887,'240   •   Follow the paired strokes above the collar')
detail(1006253,(1300,1850,1850,2090),30,936,550)
detail(1006110,(1250,2430,1800,2670),704,936,550)
label(704,887,'f19r   •   Same image scale as left')
label(30,1200,'Beinecke Library, Yale University   •   MS 408   •   1006110 and 1006253',19)
save('collars')
