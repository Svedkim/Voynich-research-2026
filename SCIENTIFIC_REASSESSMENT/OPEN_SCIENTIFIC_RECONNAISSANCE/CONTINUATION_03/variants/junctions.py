"""python junctions.py TIFF_DIR > junctions.tsv
Use Pillow, NumPy, SciPy. Files named by Yale ID with .tif extension.
"""
from PIL import Image,ImageDraw,ImageFont
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from scipy.ndimage import label
pictures={}
for i,digest in [(209,'fddea36e4b932714a70d8b542a37ba7ed56a06c696fa19644e8678d6e7346ec5'),(213,'06a1c08d8a609acf2a06fb2864d20e078c5c56aad9caf4d259a3f02c9f8df245')]:
    src=Path(sys.argv[1])/f'1006{i}.tif'
    assert sha256(src.read_bytes()).hexdigest()==digest
    pictures[i]=Image.open(src)
canvas=Image.new('RGB',(1480,1050),'#f7f7f0')
draw=ImageDraw.Draw(canvas)
def title(x,y,s):
    draw.text((x,y),s,font=ImageFont.truetype('DejaVuSans.ttf',23),fill='#153842')
for row,(x,y,caption) in enumerate([(875,734,'f75v.14    First head meets ink from above.                       Second head stands clear.'),(1050,2375,'f75v.46    First head stands clear.                                       Second head meets ink from above.')]):
    title(20,10+row*405,caption)
    chip=pictures[209].crop((x,y,x+480,y+120))
    canvas.paste(chip.resize((1440,360),Image.Resampling.NEAREST),(20,40+row*405))
for j,(x,y,name) in enumerate([(990,756,'f75v.14   first'),(1210,760,'f75v.14   second'),(1180,2410,'f75v.46   first'),(1400,2410,'f75v.46   second')]):
    title(24+j*365,818,name)
    chip=pictures[209].crop((x,y,x+90,y+93))
    canvas.paste(chip.resize((180,186),Image.Resampling.NEAREST),(24+j*365,854))
    gray=np.asarray(chip.convert('L'))
    canvas.paste(Image.fromarray(np.where(gray<145,0,255).astype('uint8')).resize((180,186),Image.Resampling.NEAREST),(205+j*365,854))
canvas.save('across.jpg',quality=92,subsampling=0)
print('locus','test','first_4','first_8',sep='\t')
for name,i,(x,y,u,v),p,q in [
 ('f75v.14 first',209,(1000,763,1104,851),(1062,780),(1033,808)),
 ('f77v.38 first',213,(1340,2780,1440,2870),(1385,2826),(1359,2855)),
 ('f75v.46 second',209,(1410,2395,1490,2490),(1473,2430),(1446,2449))]:
    gray=np.asarray(pictures[i].crop((x,y,u,v)).convert('L'))
    for k in [0,2]:
        values=[]
        for kind in [4,8]:
            for cut in range(1,256):
                a,_=label(gray<cut,structure=None if kind==4 else np.ones((3,3)))
                def IDs(pt):
                    i,j=pt[0]-x,pt[1]-y
                    return set(a[j-k:j+k+1,i-k:i+k+1].ravel())-{0}
                if IDs(p)&IDs(q):
                    values.append(cut)
                    break
        print(name,'seed' if k==0 else '5x5 boxes',*values,sep='\t')
