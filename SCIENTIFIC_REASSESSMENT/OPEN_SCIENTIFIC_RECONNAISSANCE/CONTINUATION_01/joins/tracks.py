"""python tracks.py TIFF_FOLDER CACHE [--fetch]  needs NumPy, SciPy, Pillow, DejaVu Sans.
CACHE directly contains four Voyager WebP files. Fetch missing tiles on request.
Coordinates are given from upper left in each source. No nonlinear registration.
"""
from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter, map_coordinates
import numpy as np
import sys

TIFF, CACHE = map(Path,sys.argv[1:3])
CACHE.mkdir(exist_ok=True,parents=True)
mosaic=Image.new("RGB",(512,512))
digests={
 (4,3):"96bd4d5d70a74f5f0c77204672fa70e45ce0c2c8c6795488c536b492a3830114",
 (4,4):"ba87229c62a59bc85fa0e80f086d4581466de1e80256f0b52f99c9e518dafca8",
 (5,3):"a404b769e23f7f8f2b92abccc43843afc8b9354b7073c386066dd5659ac755d1",
 (5,4):"678ae5a6738788edaa1a4d385cc120af526c58832a45baaee5940d9abe52accd"}
for (row,col),digest in digests.items():
    url=f'https://voynich.jasondavies.com/f73r/5/{row}/{col}.webp'
    path=CACHE/f'f73r_5_{row}_{col}.webp'
    if not path.exists() and '--fetch' in sys.argv:
        with urlopen(url,timeout=60) as response:
            path.write_bytes(response.read())
    if sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError(f'Check {url}')
    with Image.open(path) as tile:
        mosaic.paste(tile,((col-3)*256,(row-4)*256))
source,=TIFF.glob('*1006206.tif')
if sha256(source.read_bytes()).hexdigest()!='46a4e357618044b88b715658ac3cb8572f50f455256f4141394b04e7ac0f1f70':
    raise ValueError('Check Yale 1006206')
with Image.open(source) as im:
    patch=im.crop((495,740,895,1140)).convert('RGB')

# The small isolated speck just below the initial loop anchors both views.
c,s=np.cos(np.radians(-36)),np.sin(np.radians(-36))
paper='#102637'
light='#FBF8F1'
sub='#BED0DC'
green='#6FE5CD'
pic=Image.new('RGB',(1520,1140),paper)
d=ImageDraw.Draw(pic)
def text(x,y,string,size=21,col=light,bold=False):
    f=ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf',size)
    d.text((x,y),string,font=f,fill=col)
text(38,23,'Scorpio    /    Two tracks in two photographs',36,bold=True)
text(38,80,'f73r.5    ·    Both details are rotated to make the thin lines nearly horizontal. The green bars mark the measured interval.',21,sub)
for i,(label,base,u,v,m) in enumerate([('Voyager    ·    2004',mosaic,212,354,1.56),
                                      ('Yale 1006206    ·    2014',patch,196,184,1)]):
    # Keep sample spacing at one image pixel in both rotated arrays.
    left=round(94*m)
    high=round(61*m)
    xx=np.arange(-left,left)
    yy=np.arange(-high,round(48*m))[:,None]
    coord=(v+s*xx+c*yy,u+c*xx-s*yy)
    rgb=np.stack([map_coordinates(a,coord,order=1) for a in np.asarray(base,dtype=float).transpose(2,0,1)],axis=-1)
    g=rgb[:,:,1]
    blur=gaussian_filter(g,.6)
    lo,hi=round(-38*m),round(-14*m)
    profile=blur[:,(xx>=lo)&(xx<hi)].mean(axis=1)
    minima=[]
    for a,b in [(5,16),(25,39)]:
        k=np.argmin(np.where((yy[:,0]>=a*m)&(yy[:,0]<=b*m),profile,np.inf))
        minima.append(k-high)
        print(label, 'offsets x',lo,hi,'y',k-high,'green at y-5, y, y+5',
              *[round(float(profile[k+j]),1) for j in [-5,0,5]])
    print('Separation in source px',minima[1]-minima[0])
    x=44+742*i
    text(x,133,label,25,green,True)
    for j,arr in enumerate([rgb,160+4*(gaussian_filter(g,.7)-gaussian_filter(g,6))]):
        im=Image.fromarray(np.clip(arr,0,255).astype('uint8'))
        display=im.resize((688,399),Image.Resampling.LANCZOS)
        y=187+j*435
        pic.paste(display,(x,y))
        x1,x2=[x+round((left+q)*688/im.width) for q in [lo,hi]]
        d.line((x1,y+404,x2,y+404),fill=green,width=5)
        for k in minima:
            r=y+round((k+high+.5)*399/im.height)
            d.line((x-23,r,x-3,r),fill=green,width=4)
text(38,1054,'Colour above. Local contrast in the green channel below. Side ticks indicate the two dark bands within each interval.',21,sub)
text(38,1094,'Beinecke Rare Book and Manuscript Library, Yale University   ·   MS 408   ·   Earlier image via Jason Davies',19,sub)
pic.save('tracks.jpg',quality=96,subsampling=0)
