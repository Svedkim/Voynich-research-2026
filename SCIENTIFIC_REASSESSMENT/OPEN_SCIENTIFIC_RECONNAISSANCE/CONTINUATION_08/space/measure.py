"""Run python measure.py TIFF_DIR from this folder. Numeric .tif or Yale originals."""
import csv, sys, hashlib
from pathlib import Path
from PIL import Image,ImageFilter
import numpy as np
from scipy import ndimage as nd
from itertools import product
# Each join is a target x, top y and exclusive bottom y. Local o boxes in original pixels.
cases=[
('f33r.5',138,(524,635,555,671),[
 ('before_or',512,619,663),('or_aiin',603,611,669),('after_aiin',722,622,667),
 ('before_ol',941,632,680),('ol_kor',1018,632,688),('after_kor',1142,632,688)]),
('f39v.5',151,(1432,654,1464,690),[
 ('before_or',1420,635,692),('or_aiin',1515,634,682),('after_aiin',1639,644,680),
 ('before_ol',2034,662,700),('ol_kor',2116,650,710),('after_kor',2235,650,710)]),
('f33r.7',138,(737,749,768,789),[('or_aiin',815,739,793)]),
('f39v.1',151,(1926,396,1960,435),[('or_aiin',2002,366,432)]),
('f39v.3',151,(1662,539,1690,572),[('or_aiin',1736,521,571)]),
('f23r.6',118,(406,789,431,821),[('after_tshol',457,770,821),('next',602,770,821),('before_okol',1098,771,826),('after_okol',1255,779,828)]),
('f23v.6',119,(819,878,847,911),[('after_tshol',889,863,916),('next',1050,863,916),('before_okol',1283,868,917),('after_okol',1450,878,920)])]
def keep(a):
 lab,k=nd.label(a,structure=np.ones((3,3)))
 return a & (np.bincount(lab.ravel())[lab]>=7)
def gap(im,x,t,b,cut,c):
 a=keep(np.asarray(im.crop((x-90,t,x+90,b)))<cut)
 xs=np.flatnonzero(a.sum(0)>=c)+x-90
 left=xs[xs<x][-1];right=xs[xs>=x][0]
 return int(right-left-1)
def height(im,box,cut):
 a=keep(np.asarray(im.crop(box))<cut)
 ys=np.flatnonzero(a.sum(1)>1)
 return int(ys[-1]-ys[0]+1)
images={}
with open('gaps.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('locus join median cutoff min_pixels gap o_height ratio'.split())
 for loc,n,bx,splits in cases:
  if n not in images:
   p=next(Path(sys.argv[1]).glob(f'*1006{n}.tif'))
   print(n,hashlib.sha256(p.read_bytes()).hexdigest())
   im=Image.open(p).convert('L')
   images[n]=im,im.filter(ImageFilter.MedianFilter(3))
  for m,cut,c in product([0,1],[145,155,165],[2,3]):
   im=images[n][m]
   h=height(im,bx,cut)
   for label,x,t,b in splits:
    g=gap(im,x,t,b,cut,c)
    w.writerow((loc,label,m,cut,c,g,h,round(g/h,3)))
