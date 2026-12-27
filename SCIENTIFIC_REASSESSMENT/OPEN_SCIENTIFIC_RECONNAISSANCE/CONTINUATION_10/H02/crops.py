"""python crops.py tiff_directory output_directory"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import hashlib,sys,csv
spec=[
("A",1006256,600,770,125),("B",1006196,597,454,153),
("C",1006252,1007,2531,136),("D",1006210,552,1533,151),
("E",1006076,891,2260,124),("F",1006249,3432,2067,140)]
def make(n,x,y,mid):
    f=next(Path(sys.argv[1]).glob(f'*{n}.tif'))
    im=Image.open(f)
    print(hashlib.sha256(f.read_bytes()).hexdigest(),n)
    return im.crop((x-mid,y-70,x-mid+280,y+70)).convert('RGB')
def panel(label,im,mid):
    row=Image.new('RGB',(920,500),'#f8f7f3')
    row.paste(im.resize((840,420),Image.Resampling.BICUBIC),(48,42))
    d=ImageDraw.Draw(row)
    font=ImageFont.truetype('DejaVuSans.ttf',16)
    d.text((3,4),label,fill='#6e271c',font=ImageFont.truetype('DejaVuSans-Bold.ttf',25))
    for x in range(0,281,10):
        xx=48+3*x
        for y in (35,462): d.line((xx,y,xx,y+6),fill='#374f77')
        if x%20==0:
            for y in (12,470):d.text((xx,y),str(x),font=font,fill='#102e4a',anchor='mt')
    for y in range(0,141,10):
        yy=42+y*3
        d.text((39,yy),str(y),fill='#152d4a',font=font,anchor='rm')
        if y%20==0:
            for x in range(0,281,10):d.point((48+x*3,yy),fill='#367db4')
    xx=48+mid*3
    d.polygon([(xx-6,484),(xx+6,484),(xx,465)],fill='#ad3723')
    d.polygon([(xx-6,1),(xx+6,1),(xx,35)],fill='#ad3723')
    return row
if __name__=='__main__':
    out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    for i,(l,n,x,y,m) in enumerate(spec):
        if i%2==0:canvas=Image.new('RGB',(920,1000),'white')
        canvas.paste(panel(l,make(n,x,y,m),m),(0,i%2*500))
        if i%2: canvas.save(out/(str(i//2+1)+'.png'))
