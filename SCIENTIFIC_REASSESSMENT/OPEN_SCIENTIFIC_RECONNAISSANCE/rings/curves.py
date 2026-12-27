"""A small visual check. Run python curves.py PACK TIFF_DIRECTORY. See SECTOR.md."""
from sector import pages, hits, bearing, tokens, extract
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from math import radians,cos,sin
from random import Random
import sys
def new(loc,i,t,r):
    _,cx,cy,_,_=pages[loc.split('.')[0]]
    return (loc,i,round(cx+r*sin(radians(t))),round(cy-r*cos(radians(t))))
rows=hits+[new('f71v.1',3,324.8,913),new('f72r1.1',1,330.8,899),
           new('f72v3.1',37,239.0,1235),new('f72v2.1',13,38.1,1128)]
Random(9285).shuffle(rows)
if __name__=='__main__':
    src=extract(Path(sys.argv[1]).read_text().split('===== BEGIN SOURCE: ')[1])
    root=Path(sys.argv[2])
    canvas=Image.new('RGB',(1280,1360),'#FAF8F3')
    d=ImageDraw.Draw(canvas)
    for j,item in enumerate(rows):
        loc,i,x,y=item
        oid=pages[loc.split('.')[0]][0]
        theta=radians(bearing(item))
        a,b=cos(theta),sin(theta)
        file,=root.glob('*'+str(oid)+'.tif')
        with Image.open(file) as img:
            crop=img.transform((197,86),Image.Transform.AFFINE,(a,-b,x-23*a+58*b,b,a,y-23*b-58*a),
                resample=Image.Resampling.BICUBIC)
        key=chr(65+j)
        x0,y0=(j%2)*640,272*(j//2)
        d.text((x0+10,y0+115),key,font=ImageFont.truetype('DejaVuSans-Bold.ttf',30),fill='#184751')
        canvas.paste(crop.resize((591,258),Image.Resampling.LANCZOS),(x0+42,y0+7))
        print(key,loc,i,oid,x,y,tokens(src[loc])[i-1])
    canvas.save('curves.png')
