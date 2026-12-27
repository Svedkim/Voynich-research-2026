"""A limited check of f78v against its own reverse. Python contact.py TIFF_FOLDER.
Only a translation is allowed. The f81r illustration is for visual comparison.
"""
import sys
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
import numpy as np
from scipy import ndimage as nd, signal as sig
root=Path(sys.argv[1])
def read(oid):
    f,=root.glob('*'+str(oid)+'.tif')
    with Image.open(f) as m: return m.convert('RGB')
v=ImageOps.mirror(read(1006215))
r=read(1006214)
s=read(1006220)
x,y=v.width-1-1388,2704
def score(t,s):
    u=t-t.mean()
    z=sig.fftconvolve(s,u[::-1,::-1],mode='valid')
    def box(a):
        q=np.pad(np.cumsum(np.cumsum(a.astype(float),0),1),[(1,0),(1,0)])
        h,w=t.shape
        return q[h:,w:]-q[:-h,w:]-q[h:,:-w]+q[:-h,:-w]
    return z/np.sqrt(max(1,(u*u).sum())*np.maximum(1,box(s*s)-box(s)**2/t.size))
def process(m,k):
    a=np.asarray(m.convert('L'),dtype='float32')
    if k=='raw':return a
    if k=='clip':return np.clip(a,182,225)
    return np.clip(nd.gaussian_filter(a,1)-nd.gaussian_filter(a,12),-6,8)
for k in ['raw','clip','bandpass']:
    ref,other=process(v,k),process(r,k)
    for h in (325,185):
        xc=x+140
        q=score(ref[y-h:y+h,x-h:x+h],other[y-h-130:y+h+130,xc-h-130:xc+h+130])
        j,i=np.unravel_index(q.argmax(),q.shape)
        point=(int(xc+i-130),int(y+j-130))
        print(k,2*h,point,round(float(q.max()),4))
        if k=='raw' and h==325: selected=point
out=Image.new('RGB',(1512,618),'#FAF8F3')
d=ImageDraw.Draw(out)
def font(sz,b=False):return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',sz)
d.text((29,20),'One stain, two possible comparisons',fill='#192F3C',font=font(39,True))
for i,(m,(u,w),label) in enumerate([(v,(x,y),'f78v   /   mirrored'),(s,(1360,2756),'f81r   /   proposed source'),(r,selected,'f78r   /   reverse of f78v')]):
    left=29+492*i
    d.text((left,89),label,fill='#07636D',font=font(26,True))
    out.paste(m.crop((u-117,w-98,u+117,w+98)).resize((468,392),Image.Resampling.LANCZOS),(left,135))
    d.text((left,539),str((1388,2704) if i==0 else (u,w)),fill='#192F3C',font=font(20))
d.text((29,580),'Beinecke MS 408   /   Yale University Library     •     Centres in original pixels. Only the reverse uses a computed position.',fill='#192F3C',font=font(20))
out.save('stain.jpg',quality=95,subsampling=0)
