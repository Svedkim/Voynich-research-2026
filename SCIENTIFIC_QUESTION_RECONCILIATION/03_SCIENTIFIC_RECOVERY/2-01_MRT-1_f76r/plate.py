"""Create the calibrated photographic plate. Python + Pillow + DejaVu fonts.
Run after replay.py, with the native TIFF path and results directory."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import csv,hashlib,sys
t=Path(sys.argv[1])
assert hashlib.sha256(t.read_bytes()).hexdigest()=='f8d7578469431eb6bcb2b4e398213b9871d469d85ca0a666b631b9d43f0f9cbd'
dest=Path(sys.argv[2] if len(sys.argv)>2 else 'replayed')
def read(name):
    with (dest/(name+'.csv')).open(encoding='utf8') as f:return list(csv.DictReader(f))
lines=read('lines'); marks=read('crosswalk')
with (Path(__file__).parent/'observations/proseread.csv').open(encoding='utf8') as f:prose=list(csv.DictReader(f))
im=Image.open(t).convert('RGB')
navy='#163348'; green='#006361'; red='#AB411A'; mute='#506371'; pale='#E8F1F0'; cream='#FAF9F5'
plate=Image.new('RGB',(2670,2490),cream)
d=ImageDraw.Draw(plate)
def txt(x,y,s,size=28,col=navy,bold=False,anchor='lm',serif=False):
    font=ImageFont.truetype('DejaVu'+('Serif' if serif else 'Sans')+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),str(s),fill=col,font=font,anchor=anchor)
def stroke(coords,col,w=4):
    d.line(coords,fill=col,width=w)
txt(54,48,'VOYNICH    /    SCIENTIFIC RECOVERY  2-01                                      MRT-1     •     BEINECKE MS 408     /     f76r',27,green,True)
txt(54,117,'Nine marginal signs beside 29 lines of prose',59,navy,True,serif=True)
txt(54,184,'Numbers follow physical lines. Boxes enclose the marginal ink. The final sign lies between rows 28 and 29.',31,mute)
txt(56,249,'ROW',21,mute,True);txt(157,249,'MARK',21,mute,True)
txt(2560,249,'ROW',21,mute,True)
box=(115,110,2455,1960)
plate.paste(im.crop(box),(230,272))
X=lambda x:115+float(x)
Y=lambda y:162+float(y)
for row in lines:
    i=int(row['row']);y=Y(row['left_body_y'])
    m=row['mark'];color=red if i in (28,29) else green if m else mute
    txt(86,y,f'{i:02}',31,color,True,'mm')
    if m:
        txt(171,y,m,26,color,True,'mm')
        stroke((219,y,253,y),color,4)
    else:stroke((167,y,208,y),'#B4C0C3',3)
    y2=Y(prose[i-1]['y_right'])
    txt(2599,y2,f'{i:02}',26,color,True,'mm')
for m in marks:
    color=red if m['mark']=='M09' else green
    l,h,r,b=X(m['x0'])-7,Y(m['y0'])-7,X(m['x1'])+7,Y(m['y1'])+7
    d.rectangle((l,h,r,b),outline=color,width=3)
    stroke((253,Y(m['body_y']),l-4,Y(m['anchor'])),color,3)
    if m['mark']=='M09':
        for x in range(251,int(l)-5,13):
            y0=Y(lines[27]['left_body_y'])
            def ordinate(x):return y0+(Y(m['anchor'])-y0)*(x-251)/(l-251)
            stroke((x,ordinate(x),x+7,ordinate(x+7)),red,3)
stroke((45,2143,2620,2143),navy,3)
crop=im.crop((205,1733,476,1866))
plate.paste(crop.resize((542,266)),(150,2172))
for y,word,c in [(1787.5,'28',navy),(1813.5,'M09',red),(1835,'29',navy)]:
    v=2172+(y-1733)*2
    txt(94,v,word,24,c,True,'mm');stroke((135,v,218,v),c,3)
txt(730,2194,'The last pairing is uncertain',39,red,True,serif=True)
txt(730,2256,'At twice native size, the mark sits 21.5 native pixels above row 29 and 26 below row 28.',30)
txt(730,2306,'Assigning it to row 29 agrees with the prior roster. Both readings are retained.',30)
txt(730,2371,'Yale University, Beinecke Rare Book and Manuscript Library   •   Image 1006210   •   First paragraph and next initial',24,mute)
txt(730,2419,'Main crop at native scale, x 115–2454 and y 110–1959. Row labels follow the local writing height at each end.',24,mute)
plate.save(dest/'f76r_plate.jpg',quality=91,subsampling=0,optimize=True)
