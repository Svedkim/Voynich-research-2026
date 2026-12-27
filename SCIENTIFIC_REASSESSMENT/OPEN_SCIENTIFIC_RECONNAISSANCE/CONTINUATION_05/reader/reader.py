"""Replay manual observations. python reader.py TIFF_DIRECTORY [CORPUS_PACK]"""
import csv, re, hashlib, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
out = Path(__file__).resolve().parent
source = Path(sys.argv[1])
def check(file, sha):
    if hashlib.sha256(file.read_bytes()).hexdigest()!=sha:
        raise ValueError(f'Unexpected input {file}')
    return file
def scan(oid,sha):
    file = next(source.glob(f'*{oid}.tif'))
    return Image.open(check(file,sha)).convert('RGB')
r = scan(1006251,'da5cddbda9eb2c0b5356ad1ffb1bec1aaeb58f0397da7f56a6166af668409df5')
v = scan(1006253,'003e5036d21a97c74978dd4bde35a08185be0accdde078d841087f2c5f5f2490')
if len(sys.argv)>2:
    pack=check(Path(sys.argv[2]),'8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')
    rows=[]
    for line in pack.read_text(encoding='utf-8').splitlines():
        if line.startswith('===== BEGIN SOURCE: '):
            version=line.split()[3]
        m=re.match(r'^<(f102r2\.(?:1[3-9]|2[0-2])|f102v1\.[1-6]),([^>]+)>\s+(.+)$',line)
        if m:
            rows.append((version,*m.groups()))
    assert len(rows)==80
    with (out/'loci.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f)
        w.writerow(['source','locus','position_type','raw_reading_with_annotations'])
        w.writerows(rows)

paper,navy,teal,red='#f8f6ef','#162f3f','#00655d','#a4391a'
board=Image.new('RGB',(1512,1908),paper)
d=ImageDraw.Draw(board)
def txt(x,y,s,size=25,bold=False,color=navy,anchor='lt'):
    font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    assert x+font.getlength(s)*(0.5 if anchor=='mt' else 1)<1510, s
    d.text((x,y),s,font=font,fill=color,anchor=anchor)
def panel(im,box,x,y,scale):
    a,b,c,e=box
    board.paste(im.crop(box).resize((round((c-a)*scale),round((e-b)*scale)),Image.Resampling.LANCZOS),(x,y))
    return lambda u,w:(x+round((u-a)*scale),y+round((w-b)*scale))
def rule(p,start,end,y,color=teal,number=None):
    a,b=p(start,y)
    c,_=p(end,y)
    d.line((a,b,c,b),fill=paper,width=8)
    d.line((a,b,c,b),fill=color,width=4)
    if number:
        m=(a+c)//2
        d.rounded_rectangle((m-24,b+4,m+24,b+34),radius=5,fill=color)
        txt(m,b+9,number,19,True,paper,'mt')

txt(36,22,'Reading a row of drawings',42,True)
txt(36,86,'A    f102r2     Two short labels sit on opposite sides of their nearby stems',30,True,teal)
p=panel(r,(5120,1990,8000,3390),36,137,.5)
rule(p,5895,6125,2745,teal,'.21')
rule(p,6945,7205,2825,teal,'.22')
rule(p,5540,5700,2451,red)
txt(36,855,'The last paragraph line (.20) starts just below the orange mark. The green marks pick out .21 and .22.',23)
txt(36,919,'B    f102v1     Which drawing gets the third label?',30,True,teal)
p=panel(v,(350,250,2750,1150),36,966,.6)
for a,b,y,num in [(644,785,793,'.2'),(1160,1295,650,'.3'),(1550,1747,659,'.4'),(2000,2120,608,'.5'),(2460,2675,609,'.6')]:
    rule(p,a,b,y,red if num in ('.4','.5') else teal,num)
txt(36,1527,'Detail of .4    Horizontal gaps at y = 594',26,True,red)
txt(940,1527,'Detail of .5    Both sides are close',26,True,red)
p=panel(v,(1440,490,1870,636),36,1573,2)
q=panel(v,(1880,466,2148,612),940,1573,2)
for a,b in [(1520,1551),(1746,1760)]:
    x,y=p(a,594)
    z,_=p(b,594)
    d.line((x,y,z,y),fill=red,width=3)
    for u in (x,z): d.line((u,y-8,u,y+8),fill=red,width=3)
    txt((x+z)//2,y+25,'~%d px'%(b-a),19,True,red,'mt')
    print(a,b,b-a)
txt(36,1881,'Beinecke MS 408    •    Yale 1006251 and 1006253    •    Numbers refer to ZL loci. Both details shown at 2× native scale.',20)
board.save(out/'labels.jpg',quality=95,subsampling=0)
