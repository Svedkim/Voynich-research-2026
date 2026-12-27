"""Measure from the TIFFs in their numbered zip archives. No pair key required."""
from PIL import Image,ImageFilter,ImageDraw,ImageFont
import hashlib, csv, io, sys, zipfile,itertools
from pathlib import Path
from scipy.ndimage import label
import numpy as np

def source(name):
    f=names[name]
    data=zipfile.ZipFile(zips[f]).read(f)
    assert hashlib.sha256(data).hexdigest()==sums[f]
    return Image.open(io.BytesIO(data)).convert('L')
def apply(band,cutoff,n):
    lab,_=label(np.asarray(band)<cutoff,np.ones((3,3)))
    keep=(lab>0)&(np.bincount(lab.ravel())[lab]>=12)
    return np.flatnonzero(keep.sum(axis=0)>=n)
def widths(xs,limits):
    spans=[xs[(xs>=a)&(xs<b)] for a,b in zip(limits,limits[1:])]
    for j,(l,r) in enumerate(zip(spans,spans[1:])):
        if len(l)<3 or len(r)<3:yield j,None,None,None
        else:yield j,l[-1],r[0],r[0]-l[-1]-1

if __name__=='__main__':
    Image.MAX_IMAGE_PIXELS=None
    root=Path(sys.argv[1])
    sums={l.split()[1]:l.split()[0] for l in Path('TIFFS.sha256').read_text().splitlines()}
    names={f.split('_')[1].replace('f85r','f86'):f for f in sums}
    zips={f:z for z in root.glob('[0-9]*.zip') for f in zipfile.ZipFile(z).namelist() if f in sums}
    plate=Image.new('RGB',(1400,1335),'white')
    d=ImageDraw.Draw(plate)
    font=ImageFont.truetype('DejaVuSans.ttf',14)
    with open('widths.csv','w') as file:
        w=csv.writer(file,lineterminator='\n')
        w.writerow('order half median cutoff n edge last first gap'.split())
        for i,(r,o) in enumerate(zip(csv.DictReader(open('marks.csv')),csv.DictReader(open('order.csv')),strict=True)):
            assert r['order']==o['order']==str(i+1)
            name=o['locus'].split('.')[0].replace('f86v6','f86').replace('f89v1','f89v')
            im=source(name)
            splits=list(map(int,r['x_sequence'].split()))
            assert len(splits)==len(o['GCmiddle'])+1
            y=int(r['cy'])
            x=(splits[0]+splits[-1])//2-190
            band=im.crop((x,y-53,x+380,y+45))
            l,t=60+i%3*460,i//3*110
            plate.paste(band,(l,t))
            d.text((l-52,t+20),str(i+1)+'\n'+o['GCmiddle'],'black',font)
            for j,xx in enumerate(splits):
                u=l+xx-x
                col='#087769' if j in [0,len(splits)-1] else '#902834'
                d.line((u,t+22,u,t+40),col,2)
                d.line((u,t+66,u,t+88),col,2)
            d.line((l,t+53,l+21,t+53),'#902834',2)
            limits=[splits[0]-90,*splits,splits[-1]+90]
            for half,med in itertools.product((10,15),(0,1)):
                crop=im.crop((limits[0],y-half,limits[-1],y+half+1))
                if med:crop=crop.filter(ImageFilter.MedianFilter(3))
                for cutoff,n in itertools.product((125,140,155),(2,3)):
                    for j,a,b,g in widths(apply(crop,cutoff,n)+limits[0],limits):
                        w.writerow([i+1,half,med,cutoff,n,j,a,b,g])
    plate.save('cuts.jpg',quality=87,subsampling=0)
