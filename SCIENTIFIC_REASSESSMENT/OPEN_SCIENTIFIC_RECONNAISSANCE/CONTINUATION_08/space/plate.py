from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
def plate(name,width,title,desc,rows):
 canvas=Image.new('RGB',(width+205,140+200*len(rows)), '#F7F6F0')
 d=ImageDraw.Draw(canvas)
 def write(x,y,s,pt=18,bold=False,c='#173749',a='la'):
    font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',pt)
    d.text((x,y),s,font=font,fill=c,anchor=a)
 write(26,17,title,28,True)
 write(26,59,desc,18)
 for i,(l,n,x,y,b,c,v,u) in enumerate(rows):
    p=next(Path(sys.argv[1]).glob(f'*1006{n}.tif'))
    a=Image.open(p).crop((x,y,x+width,y+116))
    row=101+200*i
    canvas.paste(a,(173,row))
    write(26,row+25,l,23,True)
    write(26,row+63,'Yale '+str(1006000+n),15)
    for k,t,col in [(b,v,'#086D74'),(c,u,'#943B22')]:
        j=k-x+173
        d.polygon([(j,row+115),(j+8,row+128),(j-8,row+128)],fill=col)
        write(j,row+134,t,21,True,col,'ma')
 write(26,canvas.height-37,'Yale, Beinecke MS 408     /     Clear columns in the original scans across 12 settings',15)
 canvas.save(name+'.jpg',quality=92)
plate('triple',656,'The wider gap changes sides','The two pointers mark the gaps before and after daiin.',[
 ('f21r.12',114,1190,1592,1399,1560,'19–25','34–39'),
 ('f28v.5',129,988,808,1200,1372,'41–43','33–37')])
plate('return',930,'Two changes within the same passage','Green marks the gap after or. Rust marks the gap just before ol.kor.',[
 ('f33r.5',138,381,590,603,941,'17–19','39–41'),
 ('f39v.5',151,1340,608,1515,2034,'38–40','18–20')])
