"""Prepare only masked reader stimuli first."""
import hashlib,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter
import numpy as np
HERE=Path(__file__).resolve().parent
CENTER={
 'A':(1260,1735,1006206,'46a4e357618044b88b715658ac3cb8572f50f455256f4141394b04e7ac0f1f70'),
 'B':(1680,1700,1006207,'8331bc4ab4eacf6ece3652555be52ec238294c647198bceb69601e2c51a7ca49')}
def polar(source,p):
    cx,cy,oid,sha=CENTER[p]
    path,=Path(source).glob(f'*{oid}.tif')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    a=np.radians(np.arange(5760)/16)
    r=1100-np.arange(500)[:,None]
    im=np.asarray(Image.open(path).convert('RGB'))
    return np.stack([map_coordinates(z,[cy-r*np.cos(a),cx+r*np.sin(a)],order=1) for z in im.transpose(2,0,1)],axis=-1)
def font(s):
    return ImageFont.truetype('DejaVuSans.ttf',s)
if __name__=='__main__':
    dest=Path(sys.argv[2])
    dest.mkdir(parents=True,exist_ok=True)
    for p in CENTER:
        raw=polar(sys.argv[1],p)
        canvas=Image.new('RGB',(1440,4*360),'#fcfcff')
        for q in range(4):
            y=q*360
            crop=raw[:,(np.arange(1440)+1440*q+{'A':-110,'B':-85}[p])%5760]
            for a,b in [(165,282),((426 if p=='A' else 418),(455 if p=="A" else 438))]:
                g=gaussian_filter(crop[a:b,:,1].astype(float),1)
                im=Image.fromarray(np.uint8(np.clip(184+4*(g-gaussian_filter(g,13)),0,255)))
                canvas.paste(im,(0,y+a-140))
            d=ImageDraw.Draw(canvas)
            bottom=285 if p=='A' else 277
            for x in range(0,1440,25):
                for t in [0,1]:
                    z=y+[142,bottom][t]
                    delta=[1,-1][t]
                    d.line((x,z,x,z+delta*(12 if x%50==0 else 6)),fill='#176677',width=2)
                    if x%50==0:d.text((max(6,x),z+delta*24),str(x),font=font(14),fill='#08576a',anchor='mm')
                d.line((x,y+208,x,y+216),fill='#b6c1cf')
            d.text((10,y+208),p+str(q+1),font=font(22),fill='#094165',anchor='lm')
        canvas.save(dest/(p+'.jpg'),quality=88,subsampling=0)
