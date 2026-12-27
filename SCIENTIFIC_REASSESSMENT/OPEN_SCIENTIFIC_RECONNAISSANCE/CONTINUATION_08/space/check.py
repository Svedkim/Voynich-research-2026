"""Secondary check across the bodies, plus the f81v.2 gaps in adjacent-repeat context."""
from pathlib import Path
import sys,numpy as np,csv
from PIL import Image
from scipy import ndimage as nd
def read(n):
 return np.asarray(Image.open(next(Path(sys.argv[1]).glob(f'*1006{n}.tif'))).convert('L'))
def clean(a,cut):
 z,_=nd.label(a<cut,structure=np.ones((3,3)))
 return (np.bincount(z.ravel())[z]>=8)&(z!=0)
with open('bodies.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['scan','x','y','cut','both_rows','median'])
 for n,t in [(138,[(603,652),(941,668),(1018,672)]),(151,[(1515,670),(2034,687),(2116,691)])]:
  a=read(n)
  for x,y in t:
   for c in (145,155,165):
    ink=clean(a[y-32:y+20,x-65:x+65],c)
    gaps=[65+np.where(r[65:])[0].min()-np.where(r[:65])[0].max()-1 for j,r in enumerate(ink) if r[:65].any() and r[65:].any() and abs(j-32)<=13]
    w.writerow([n,x,y,c,len(gaps),np.median(gaps)])
a=read(221)
# Full-scan facing edge boxes from the Continuation 01 script.
boxes=[(1628,466,1657,515),(1682,474,1753,510),(1770,447,1899,503),(1949,458,2019,502),(2021,430,2146,496),(2169,458,2208,485)]
with open('adjacent.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['cutoff','before','inside_first','between','inside_second','after'])
 for c in [120,125,135]:
  xs=[x+np.flatnonzero(clean(a[y:b,x:r],c).any(0)) for x,y,r,b in boxes]
  w.writerow([c]+[int(v.min()-u.max()-1) for u,v in zip(xs,xs[1:])])
