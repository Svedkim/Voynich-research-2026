"""Hand-picked horizontal strips across key boundaries. Crop coordinates in native pixels."""
from PIL import Image, ImageFilter
import numpy as np, csv, sys
from pathlib import Path
cases=[
 ('f23r.6','y,kor | qokaiin',1006118,602,770,821),
 ('f23v.6','shor | shkshy',1006119,1050,863,916),
 ('f18v.4','qokchy | ykcho',1006109,2140,702,757),
 ('f18v.4','ykcho | ydl',1006109,2344,702,757),
 ('f21v.7','ykcho | lchol',1006115,1094,1030,1076),
 ('f18v.6','otchy | qokeees',1006109,1944,876,920),
 ('f18v.6','chy | s',1006109,2288,870,920),
 ('f21v.7','otchy | s',1006115,1872,1041,1099),
 ('f20v.5','tshol | folchol',1006113,998,959,1021),
 ('f23r.6','tshol | y,kor',1006118,457,770,821),
 ('f23v.6','tshol | shor',1006119,889,863,916)]
with open('spacing.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow('locus boundary scan x_split y_start y_end_exclusive mode cutoff min_dark_pixels left_last right_first blank'.split())
 for l,b,n,x,a,z in cases:
  with Image.open(Path(sys.argv[1])/f'{n}.tif') as im:
   r=np.asarray(im.crop((x-110,a,x+110,z)).convert('L'))
  for mode in ('raw','median3'):
   if mode=='median3':r=np.asarray(Image.fromarray(r).filter(ImageFilter.MedianFilter(3)))
   for level in [135,145,155,165]:
    for count in [2,3]:
     cols=np.flatnonzero((r<=level).sum(axis=0)>=count)+x-110
     if (cols<x).any() and (cols>=x).any():
      left,right=max(cols[cols<x]),min(cols[cols>=x])
      w.writerow([l,b,n,x,a,z,mode,level,count,left,right,right-left-1])
     else:w.writerow([l,b,n,x,a,z,mode,level,count,'','',''])
