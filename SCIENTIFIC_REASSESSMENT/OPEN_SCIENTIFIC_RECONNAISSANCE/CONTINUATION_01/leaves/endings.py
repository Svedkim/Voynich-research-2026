"""python endings.py TIFF_FOLDER [OTHER_TIFF_FOLDER]
MS 408 terminal forms. Inputs are Yale TIFFs ending in the numeric ID.
"""
from pathlib import Path
import sys
import hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

# ZL line, ID suffix, approximate end sign x,y, transcription of local detail.
# Optional (x in gap, top, bottom) for repeated r + g comparison only.
CASES=[
 ('f18r.11',8,1253,1206,'chor.g',(1235,1157,1215)),
 ('f18r.3',8,2196,622,'ytcharg',(2172,594,642)),
 ('f18v.2',9,2641,583,'s.g',None),
 ('f18v.1',9,2649,509,'ytdg',None),
 ('f23r.3',18,1184,611,'cth[?:o].g',None),
 ('f23r.2',18,2049,537,'dain,g',None),
 ('f23v.9',19,2390,1099,'chees.g',None),
 ('f23v.7',19,2386,946,'ylg',None),
 ('f17r.6',6,1243,1015,'cheteg',None),
 ('f23v.2',19,2384,578,'otchg',None)]
folders=[Path(a) for a in sys.argv[1:]]
plate=Image.new('RGB',(1340,2100),'#102637')
d=ImageDraw.Draw(plate)
def label(x,y,txt,size=22,color='#FBF8F1',strong=False):
    font=ImageFont.truetype('DejaVuSans-Bold.ttf' if strong else 'DejaVuSans.ttf',size)
    d.text((x,y),txt,font=font,fill=color)

label(35,23,'A recurring sign at the ends of lines',36,strong=True)
label(35,79,'On the first four rows, compare a separate g on the left with another line ending on the same page.',22)
label(35,115,'The final row adds a faded example from the next sheet out and one more unseparated ending.',21,'#BDCED8')
seen=set()
for i,(locus,n,x,y,form,measure) in enumerate(CASES):
    oid=1006100+n
    paths=[p for folder in folders for p in folder.glob(f'*{oid}.tif')]
    if not paths: raise FileNotFoundError(str(oid))
    if oid not in seen:
        print(oid,hashlib.sha256(paths[0].read_bytes()).hexdigest())
        seen.add(oid)
    u,v=x-175,y-62
    with Image.open(paths[0]) as im:
        part=im.crop((u,v,u+234,v+122)).convert('RGB')
    print(locus,form,'crop',u,v,234,122)
    px=37+(i%2)*648
    py=225+(i//2)*365
    label(px,py-47,locus,25,'#6FE5CD',True)
    label(px+150,py-47,form,25,strong=True)
    label(px+440,py-46,f'Yale {oid}',21,'#BDCED8')
    plate.paste(part.resize((604,315),Image.Resampling.LANCZOS),(px,py))
    if measure:
        q,top,bottom=measure
        green=np.asarray(part)[top-v:bottom-v,q-u-30:q-u+30,1].astype(float)
        profile=gaussian_filter(green,.9).min(axis=0)
        for offset in [25,35,45]:
            cols=np.flatnonzero(profile < np.median(green)-offset)+q-30
            a,b=max(cols[cols<q]),min(cols[cols>=q])
            print('offset',offset,'edges',a,b,'blank columns',b-a-1)
            if offset==35:
                x1,x2=[px+round((k-u+.5)*604/234) for k in [a,b]]
                d.line((x1,py-6,x2,py-6),fill='#6FE5CD',width=5)
label(36,2022,'The bars above the first two images mark the projected gaps. All details are upright at the same enlargement.',20)
label(36,2058,'Beinecke Rare Book and Manuscript Library, Yale University   ·   MS 408   ·   ZL readings, sometimes cropped at left',19,'#BDCED8')
plate.save('endings.jpg',quality=94,subsampling=0)
