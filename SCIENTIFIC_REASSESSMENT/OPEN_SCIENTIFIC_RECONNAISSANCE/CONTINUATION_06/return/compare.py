from collections import defaultdict,Counter
import sys,re,itertools,csv,hashlib
from pathlib import Path
pack=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources=pack.decode().split('===== BEGIN SOURCE: ')[1:6]
sheets={}
for t in sources[0].splitlines():
 if t.startswith('<f') and '$Q=' in t:
  k=dict(re.findall(r'\$(\w)=(\w)',t));sheets[t[1:t.index('>')]]=k['Q']+k['B']
def sheet(l):return sheets[l.split('.')[0]]
def get(src,kind='P0'):
 return dict(re.findall(r'^<(f[^,\n]+),.'+kind+r'>[ \t]+(.+)',src,re.M))
def windows(rows,n):
 for l,s in rows.items():
  for seg in s.replace('<%>','').replace('<$>','').split('<->'):
   g=seg.split('.')
   for j in range(len(g)-n+1):
    a=tuple(g[j:j+n])
    if all(x.isascii() and x.isalnum() for x in a):yield l,a
def table(name,fields):
 w=csv.writer(open(name+'.csv','w'));w.writerow(fields.split());return w
cases=table('returns','file first_sheet first_line first_window second_sheet second_line second_window start_pair_count end_pair_count')
sums=table('counts','file windows_5_to_9 cross_sheet_pairs same_length_pairs')
raw=table('readings','file sheet row raw')
for b in sources:
 rows=get(b);v=b.split()[0];pairs=Counter(t for l,t in windows(rows,2))
 idx=defaultdict(list);N=total=same=0
 for n in range(5,10):
  for l,t in windows(rows,n):
   total+=1
   key=t[:2],t[-2:]
   for j,h in idx[key]:
    if sheet(j)!=sheet(l) and t[2]!=h[2] and t[-3]!=h[-3]:
     cases.writerow([v,sheet(j),j,'.'.join(h),sheet(l),l,'.'.join(t),*(pairs[x] for x in key)])
     N+=1;same+=int(len(t)==len(h))
   idx[key].append((l,t))
 sums.writerow([v,total,N,same])
 pat=r'oe[.,]?hoy' if v.startswith('GC') else r'ol[.,]?kor'
 for l,s in rows.items():
  z=s.replace('<%>','').replace('<$>','').replace('<->','.')
  if re.search('(?:^|[.,])'+pat+'(?:$|[.,])',z) or l in 'f77v.36 f84r.22 f111v.39 f82v.22 f86v4.6 f99v.34'.split():
   raw.writerow([v,sheet(l),l,s])
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import label
from functools import lru_cache
import numpy as np
cuts=[('f33r.5',138,632,688,(925,1018,1142,1260)),('f39v.5',151,650,710,(2030,2116,2235,2330)),('f95r1.8',241,975,1030,(3300,3372,3460,3620)),('f95r2.6',241,900,940,(5711,5777,5880,5980))]
@lru_cache(3)
def img(n):
 p=Path(sys.argv[2])/f'1006{n}.tif'
 print(hashlib.sha256(p.read_bytes()).hexdigest(),p.name)
 return Image.open(p)
out=table('gaps','row yale y0 y1 x0 split1 split2 x1 cutoff l_end k_start inside_gap r_end next_start following_gap')
points={}
for l,n,y,v,(x,d,m,u) in cuts:
 A=np.asarray(img(n).crop((x,y,u,v)).convert("L"))
 for t in [125,135,145,155,165]:
  a,k=label(A<t,np.ones((3,3)));hits=np.bincount(a.ravel());hits[0]=0
  j=np.where((hits[a]>=7).any(0))[0]+x
  vals=[]
  for h in (d,m):
   L,R=int(j[j<h][-1]),int(j[j>=h][0]);vals.extend((L,R,R-L-1))
  out.writerow([l,1006000+n,y,v,x,d,m,u,t,*vals])
  if t==155:points[l]=vals
paper='#faf9f5';blue='#183246';teal='#006a65';rust='#993711'
im=Image.new('RGB',(1430,1310),paper);draw=ImageDraw.Draw(im)
def tx(x,y,s,size=22,color=blue,b=False):
 draw.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size),fill=color)
tx(34,22,'Two fifth rows   /   Where the sequence returns',37,blue,True)
tx(34,86,'Both passages begin with or.aiin and return to ol.kor after different material. ZL marks the first division in ol,kor as uncertain.',20)
for i,(l,n,y,v,_) in enumerate(cuts[:2]):
 base=149+i*231
 x,top,first,last,end1,end2,words=[(323,585,523,714,956,1131,'or.aiin     otaiin     ol,kor'),(1260,591,1437,1634,2044,2223,'or.aiin     okaiin.ckhol     ol.kor')][i]
 tx(34,base,l,24,blue,True);tx(227,base,words,22);tx(1080,base,'Yale '+str(1006000+n),20)
 im.paste(img(n).crop((x,top,x+1150,top+135)),(227,base+45))
 for L,R,col in ((first,last,teal),(end1,end2,rust)):
  xx,xx2,yy=227+L-x,227+R-x,base+191
  draw.line((xx,yy-9,xx,yy,xx2,yy,xx2,yy-9),fill=col,width=4)
tx(34,620,'The same letters on f95r   /   A much tighter interval',30,blue,True)
tx(34,674,'All four details at twice native scale. Orange ticks mark the measured inner gap. Green ticks mark the gap that follows.',21)
for i,(l,n,y,v,(x,d,m,u)) in enumerate(cuts):
 L,R,gap,E,S,after=points[l];xx=38+(i%2)*697;yy=732+(i//2)*252
 tx(xx,yy,l,23,blue,True);tx(xx+178,yy,f'Inside   {gap} px',21,rust,True);tx(xx+390,yy,f'Following   {after} px',21,teal,True)
 left=d-137;cy=(y+v)//2
 im.paste(img(n).crop((left,cy-53,left+326,cy+39)).resize((652,184),Image.Resampling.NEAREST),(xx,yy+40))
 for h,col in [(L,rust),(R,rust),(E,teal),(S,teal)]:
  z=xx+2*(h-left);draw.line((z,yy+222,z,yy+237),fill=col,width=2)
tx(34,1258,'Yale MS 408   •   The two lower views share scan 1006241. Counts are blank columns in selected bands at gray below 155.',20)
im.save('passages.jpg',quality=93,subsampling=0)
