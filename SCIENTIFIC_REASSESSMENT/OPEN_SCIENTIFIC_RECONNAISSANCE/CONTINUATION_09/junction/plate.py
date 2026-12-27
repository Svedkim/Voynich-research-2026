from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
rows=[
(1006109,1350,513,'f18v.1','told.shor.ytshy'),
(1006119,635,896,'f23v.6','tshol.shor.shkshy'),
(1006115,762,562,'f21v.1','toldshy.chofchy'),
(1006108,255,780,'f18r.5','tchor.shor.cthaiin')]
plate=Image.new('RGB',(1040,4*155),'#fbfaf6')
d=ImageDraw.Draw(plate)
for i,(n,x,y,p,s) in enumerate(rows):
    f=Image.open(next(Path(sys.argv[1]).glob(f'*{n}.tif')))
    plate.paste(f.crop((x,y-87,x+770,y+53)),(259,i*155+8))
    d.text((18,i*155+43),p,fill='#14283c',font=ImageFont.truetype('DejaVuSans-Bold.ttf',22))
    d.text((18,i*155+79),s,fill='#513225',font=ImageFont.truetype('DejaVuSans.ttf',20))
plate.save('rows.jpg',quality=92)
