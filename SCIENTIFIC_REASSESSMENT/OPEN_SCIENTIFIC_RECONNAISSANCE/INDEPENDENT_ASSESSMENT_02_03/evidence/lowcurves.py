"""Recheck eight selected low-curve pairs. Run with a folder of Yale TIFFs ending in <oid>.tif.
Unrotated source pixels and half-open windows. Seeds must lie on different low curves.
Optical continuity does not establish stroke direction, order or historical identity.
"""
from pathlib import Path
from hashlib import sha256
from sys import argv
from PIL import Image
import numpy as np
from scipy.ndimage import label
files = {
  1006208: 'de9968e021f256da2f64c7e616f7e7718802f3fa279e15ff53bba72d9f4b4211',
  1006209: 'fddea36e4b932714a70d8b542a37ba7ed56a06c696fa19644e8678d6e7346ec5',
  1006226: '013e6128d569ae63bd5d0f759b6b47c81f457db1a489053bb1ace57e5ca27e77',
}
images = {}
for oid,digest in files.items():
    path=next(Path(argv[1]).glob(f'*{oid}.tif'))
    assert sha256(path.read_bytes()).hexdigest()==digest
    images[oid] = np.asarray(Image.open(path).convert('L'))
rows=[
 (1006208,'f75r.38 a','cc7',524,2696,581,2725),
 (1006208,'f75r.38 b','C7',785,2702,832,2731),
 (1006208,'f75r.39 a','C8',741,2776,794,2805),
 (1006208,'f75r.39 b','cc8',992,2775,1036,2804),
 (1006209,'f75v.47','C8',1850,2531,1894,2560),
 (1006226,'f84r.22 a','cc8',1334,1370,1370,1392),
 (1006226,'f84r.22 b','cc8',1548,1373,1588,1397),
 (1006226,'f84r.15','C7',1003,997,1045,1022),
]
print('Yale','locus','GC','window','seeds','first8','first4',sep='\t')
for oid,loc,code,x,y,X,Y in rows:
    plane=images[oid]
    tile=plane[y:Y,x:X]
    for seed_level in (95,100):
        cc,n=label(tile<seed_level,structure=np.ones((3,3)))
        seeds=[]
        for k in np.argsort(np.bincount(cc.ravel())[1:])[-2:]+1:
            dy,dx=np.unravel_index(np.argmin(np.where(cc==k,tile.astype(float),256)),tile.shape)
            seeds.append((int(x+dx),int(y+dy)))
        seeds.sort()
        for pad in (0,4):
            out=[]
            for mode in (8,4):
                for level in range(1,256):
                    z=plane[y-pad:Y+pad,x-pad:X+pad]
                    m,_=label(z<level,structure=np.ones((3,3)) if mode==8 else None)
                    a,b=[m[j-y+pad,i-x+pad] for i,j in seeds]
                    if a==b and a:
                        out.append(level)
                        break
            if seed_level==95 and pad==0:
                primary=out
                print(oid,loc,code,(x,y,X,Y),seeds,*out,sep='\t')
            else:
                assert out==primary
