"""Full clockwise annuli with an arbitrary origin per strip, in shuffled order.
Run python strips.py DIRECTORY_OF_TIFFS next to sector.py. Requires Python 3.10+,
NumPy, SciPy, Pillow and DejaVu Sans. The top ticks give local degrees only.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import map_coordinates
from sector import pages, hits, bearing
import sys, random
def band(root,page,offset,rad,width=1680,outer=176):
    oid,x,y,_,name=pages[page]
    phase=np.deg2rad(np.arange(3*width)/14+offset)[None,:]
    radius=rad+np.arange(outer,-163,-1)[:,None]
    p=x+radius*np.sin(phase)
    q=y-radius*np.cos(phase)
    x0,y0=int(p.min())-4,int(q.min())-4
    file,=root.glob('*'+str(oid)+'.tif')
    with Image.open(file) as t:
        raw=np.asarray(t.crop((x0,y0,int(p.max())+4,int(q.max())+4)).convert('RGB'))
    channels=[map_coordinates(c,[q-y0,p-x0],order=1) for c in raw.transpose(2,0,1)]
    return Image.fromarray(np.stack(channels,axis=-1))
def grid(im,letter):
    w=im.width//3
    h=im.height+42
    canvas=Image.new('RGB',(w,3*h),'#1d3540')
    f=ImageFont.truetype('DejaVuSans.ttf',21)
    d=ImageDraw.Draw(canvas)
    for i in range(3):
        canvas.paste(im.crop((i*w,0,i*w+w,im.height)),(0,h*i+42))
        for j in range(0,120,5):
            x=14*j
            y=h*i
            d.line((x,y+(29 if j%10==0 else 35),x,y+41),fill='#f9faf8',width=2)
            if j%10==0:d.text((x+2,y+3),str(j+i*120)+'°',font=f,fill='#f9faf8')
        d.text((w-33,h*i+2),letter,font=f,fill='#b9f5ed')
    return canvas
if __name__=='__main__':
    root=Path(sys.argv[1])
    rng=random.Random(4321)
    seq=list(zip(hits[:5],[875,1140,1120,1160,970]))
    rng.shuffle(seq)
    for letter,(item,rad) in zip('ABCDE',seq):
        offset=rng.randrange(360)
        page=item[0].split('.')[0]
        im=band(root,page,offset,rad)
        grid(im,letter).save('strip_'+letter+'.jpg',quality=92,subsampling=0)
        print(letter,page,rad,offset,'local coordinate of selected group',round((bearing(item)-offset)%360,1))
    # Supplement after both readers flagged loss of text above strip C.
    grid(band(root,'f72v3',187,1140,outer=366),'C').save('wide_C.jpg',quality=92,subsampling=0)
