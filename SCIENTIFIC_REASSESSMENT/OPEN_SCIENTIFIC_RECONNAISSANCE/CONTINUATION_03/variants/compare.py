"""python compare.py /path/to/CONTINUATION_02/details/"""
from PIL import Image, ImageFont, ImageDraw
from pathlib import Path
import sys
plates=[Image.open(Path(sys.argv[1])/s) for s in ('controls.jpg','touch.jpg')]
# Plate index, target center in plate coordinates.
sites=[(0,250,313),(1,1078,719),(0,194,120),(1,1079,256),(0,534,116),(0,736,298),(1,363,254),(1,385,727),(0,396,112)]
for stage,xr,yr in [(1,28,22),(2,69,69)]:
    W,H=8*xr+12,8*yr+39
    canvas=Image.new('RGB',(3*W,3*H),'#f6f4ed')
    pen=ImageDraw.Draw(canvas)
    for idx,(j,x,y) in enumerate(sites):
        z=1+j
        crop=plates[j].crop((x-xr*z,y-yr*z,x+xr*z,y+yr*z))
        u,v=(idx%3)*W,(idx//3)*H
        canvas.paste(crop.resize((8*xr,8*yr),Image.Resampling.NEAREST),(u+6,v+32))
        pen.text((u+W//2,v+16),chr(65+idx),anchor='mm',font=ImageFont.truetype('DejaVuSans.ttf',20),fill='#142e3a')
    canvas.save('view%d.jpg'%stage,quality=94,subsampling=0)
