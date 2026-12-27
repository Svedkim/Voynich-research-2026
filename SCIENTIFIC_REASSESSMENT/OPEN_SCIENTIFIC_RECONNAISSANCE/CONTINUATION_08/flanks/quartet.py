from pathlib import Path
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
import csv,sys,itertools
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('row filter threshold minimum band yq lsh yq2'.split())
for id,n,xy in [('f78r.40',1006214,[(545,2937),(669,2937),(858,2932)]),('f80r.35',1006218,[(1025,1964),(1135,1965),(1300,1962)])]:
 im=Image.open(next(Path(sys.argv[1]).glob('*%d.tif'%n))).convert('L')
 for filt,t,m,h in itertools.product(('raw','median'),(125,135,145,155),(2,3),(12,16,24)):
    vals=[]
    for x,y in xy:
        p=im.crop((x-70,y-h,x+70,y+h))
        if filt=='median':p=p.filter(ImageFilter.MedianFilter(3))
        a=np.array(p)<t
        lab,k=nd.label(a,structure=np.ones((3,3)))
        a[np.bincount(lab.ravel())[lab]<12]=False
        xs=np.flatnonzero(a.sum(0)>=m)
        i=np.searchsorted(xs,70)
        vals.append(xs[i]-xs[i-1]-1 if 0<i<len(xs) else '')
    out.writerow([id,filt,t,m,h,*vals])
