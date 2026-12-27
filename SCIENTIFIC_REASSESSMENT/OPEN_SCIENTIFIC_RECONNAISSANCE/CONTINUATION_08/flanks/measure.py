"""python measure.py DIRECTORY_WITH_TIFFS > measures.csv"""
from pathlib import Path
from PIL import Image,ImageFilter
from scipy import ndimage as nd
import numpy as np
import csv,itertools,sys

# x positions within blank divisions before chol, before daiin, after daiin
# null exterior positions mark sites where they are not needed
cases=[
('f21r.12',1006114,1633,1689,1251,1399,1560),
('f28v.5',1006129,846,901,None,1200,1372),
('f28v.5_low',1006129,866,903,None,1200,1372),
('f28v.6',1006129,921,977,None,2080,2240),
('f32v.10',1006137,1723,1770,1180,1355,None)]
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('row method cutoff minink before_chol inside_chol chol_to_daiin inside_daiin after_daiin'.split())
for name,yale,y0,y1,l,c,r in cases:
    im=Image.open(next(Path(sys.argv[1]).glob('*%d.tif'%yale))).crop((0,y0,2600,y1)).convert('L')
    for method,p in [('raw',im),('median',im.filter(ImageFilter.MedianFilter(3)))]:
      for cutoff,minink in itertools.product((145,150,155),(2,3)):
        a=np.array(p)<cutoff
        lab,n=nd.label(a,structure=np.ones((3,3)))
        a[np.bincount(lab.ravel())[lab]<12]=False
        xs=np.flatnonzero(a.sum(0)>=minink)
        def face(split):
            i=np.searchsorted(xs,split)
            return int(xs[i]-xs[i-1]-1)
        def inside(x,y):
            return int(np.diff(xs[(xs>=x)&(xs<y)]).max()-1)
        out.writerow([name,method,cutoff,minink,face(l) if l else '',inside(l,c) if l else '',face(c) if c!=2080 else '',inside(c,r) if r else '',face(r) if r else ''])
