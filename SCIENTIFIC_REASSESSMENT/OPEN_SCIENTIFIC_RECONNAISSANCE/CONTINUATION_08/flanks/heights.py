import sys
from pathlib import Path
from PIL import Image,ImageFilter
from scipy import ndimage as nd
import numpy as np
for name,yale,x0,x1,y0,y1 in [('21r',1006114,1325,1356,1635,1677),('28v',1006129,1134,1158,856,883),('32v',1006137,1278,1309,1716,1764)]:
 im=Image.open(next(Path(sys.argv[1]).glob('*%d.tif'%yale))).crop((x0,y0,x1,y1)).convert('L')
 for method,p in [('raw',im),('median',im.filter(ImageFilter.MedianFilter(3)))]:
  for cutoff in (145,150,155):
    a=np.array(p)<cutoff
    lab,n=nd.label(a,structure=np.ones((3,3)))
    a[np.bincount(lab.ravel())[lab]<12]=False
    ys=np.flatnonzero(a.sum(1)>=3)
    print(name,method,cutoff,ys.min()+y0,ys.max()+y0,ys.max()+1-ys.min())
