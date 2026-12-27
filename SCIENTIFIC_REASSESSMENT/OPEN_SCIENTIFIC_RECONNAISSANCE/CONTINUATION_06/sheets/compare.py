"""Run in this directory with PACK TIFF_DIR. Numeric Beinecke image names."""
from collections import defaultdict,Counter
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from hashlib import sha256
from itertools import combinations,product
from os.path import commonprefix
import csv,sys,re
pack=Path(sys.argv[1]).read_bytes()
assert sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources=pack.decode().split('===== BEGIN SOURCE: ')[1:6]
sheets={}
for t in sources[0].splitlines():
 if t.startswith('<f') and '$Q=' in t:
  k=dict(re.findall(r'\$(\w)=(\w)',t));sheets[t[1:t.index('>')]]=k['Q']+k['B']
def sheet(l):return sheets[l.split('.')[0]]
def data(src):return dict(re.findall(r'^<(f[^,\n]+),.P0>[ \t]+(.+)',src,re.M))
def walks(rows,n):
 for l,s in rows.items():
  for j,run in enumerate(s.replace('<%>','').replace('<$>','').split('<->'),1):
   g=run.split('.')
   for i in range(len(g)-n+1):
    a=g[i:i+n]
    if all(x.isascii() and x.isalnum() for x in a):
     yield l,j,i+1,'.'.join(a)
def save(name,header,body):
 with open(name+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(body)
stats=[];matches=[];readings=[]
for b in sources:
 src=b.split()[0];rows=data(b)
 for n in [2,3]:
  index=defaultdict(lambda:defaultdict(list))
  for l,j,i,t in walks(rows,n):index[sheet(l)][t].append((l,j,i))
  for q in 'AC':
   for a,c in combinations([q+str(i)for i in range(1,5)],2):
    left,right=index[a],index[c];types=sorted(set(left)&set(right))
    total=0
    for t in types:
     for x,y in product(left[t],right[t]):
      total+=1
      if src.startswith('ZL') or (a,c)==('C2','C4'):matches.append([src,n,a,c,t,*x,*y])
    stats.append([src,n,a,c,len(left),len(right),len(types),total])
 for l in 'f18v.1 f18v.2 f18v.6 f18v.9 f21v.1 f21v.2 f21v.3 f23r.9'.split():
  readings.append([src,l,sheet(l),rows[l]])
save('inventory','file size sheet_A sheet_B types_A types_B shared_types occurrence_pairs',stats)
save('shared','file size sheet_A sheet_B groups locus_A segment_A group_A locus_B segment_B group_B',matches)
save('readings','file locus sheet P0',readings)
zl=data(sources[0])
hits=[(l,sheet(l),t,zl[l])for l,j,i,t in walks(zl,2) if t in ('daiin.dal','qotchy.qokchy')]
save('other_hits','locus sheet groups P0',hits)
# A retrospective description of the two-line echo. Give each cross-sheet
# pair the same flexibility. A dot can be retained, or removed throughout.
pages=[l[:-2] for l in zl if l.endswith('.1') and l[:-2]+'.2' in zl]
def initial(p,i,close):
 s=zl[p+'.'+str(i)].removeprefix('<%>')
 if close:s=s.replace('.','')
 return re.match(r'[a-z.]*',s)[0]
def length(s):return len(s.replace('.',''))
def best(a,b,shifts):return max((commonprefix([a[i:],b[j:]])for i,j in shifts),key=length)
plain=[(0,0)];flex=plain+[(0,1),(1,0)]
scores=[];controls=[]
for close,x,y,name in [(True,plain,plain,'exact'),(True,plain,flex,'shift_second'),(True,flex,flex,'shift_both'),(False,plain,flex,'keep_dots')]:
 results=[]
 for u,v in combinations(pages,2):
  if sheet(u)==sheet(v):continue
  i=best(initial(u,1,close),initial(v,1,close),x)
  j=best(initial(u,2,close),initial(v,2,close),y)
  results.append((min(length(i),length(j)),u,v,i,j))
  if name=='shift_second' and max(length(i),length(j))>=6:controls.append([u,v,i,j])
 hist=Counter(a for a,*_ in results)
 t=next(r for r in results if r[1:3]==('f18v','f21v'))
 scores.append([name,len(pages),len(results),*t[3:],t[0],max(hist),sum(x[0]>=6 for x in results),' '.join(f'{k}={hist[k]}'for k in sorted(hist))])
save('starts','rule pages cross_sheet_pairs f18v_f21v_first f18v_f21v_second shorter maximum at_least_six_on_both shorter_histogram',scores)
save('controls','page_A page_B first second',controls)
# Native pixel crops. Coloured bars approximate the span of the groups.
root=Path(sys.argv[2]);images={}
for n in [1006109,1006115,1006118]:
 images[n]=Image.open(root/f'{n}.tif')
Path('hashes.txt').write_text(''.join(f"{sha256((root/(str(n)+'.tif')).read_bytes()).hexdigest()}  {n}.tif\n"for n in images))
paper='#fbfaf6';ink='#18324b';a='#006b61';b='#a43a19';c='#573c87'
im=Image.new('RGB',(1820,1580),paper);d=ImageDraw.Draw(im)
def txt(x,y,s,size=24,color=ink,bold=False):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size),fill=color)
def crop(n,x,y,w,h,u,v):im.paste(images[n].crop((x,y,x+w,y+h)),(u,v))
def bar(x,y,x1,color):
 d.line((x,y,x1,y),fill=color,width=5)
txt(42,28,'Quire 3    /    Two neighbouring lines connect to two other pages',39,ink,True)
txt(42,96,'C4    •    f21v, rows 1–3',29,ink,True)
txt(740,98,'qotchy.qokchy    /    row 2',25,a,True)
txt(1440,98,'daiin.dal    /    row 3',25,b,True)
crop(1006115,795,427,1720,352,50,150)
bar(747,416,1184,a);bar(1486,481,1734,b)
txt(48,530,'C2    •    f18v.9',28,ink,True)
txt(404,534,'qotchy.qokchy',24,a,True)
txt(935,530,'C2    •    f23r.9',28,ink,True)
txt(1500,534,'daiin.dal',24,b,True)
crop(1006109,1390,1018,834,233,50,585);crop(1006118,1250,895,848,233,922,585)
bar(346,752,787,a);bar(1490,731,1719,b)
txt(50,852,'A second comparison    /    How the first two rows begin',33,ink,True)
txt(50,920,'f18v    •    told.shor    /    qoeees.or',26,c,True)
txt(924,920,'f21v    •    toldshy    /    oeeesoy',26,c,True)
crop(1006109,1390,404,834,305,50,981);crop(1006115,795,427,848,305,922,981)
txt(50,1320,'The first-line echo crosses a recorded space on f18v. On the next line the opening q occurs only on f18v.',26)
txt(50,1372,'Both second lines also contain qokchy. The following material diverges. The opening comparison was selected after inspection.',25)
txt(50,1478,'Beinecke MS 408    •    Yale 1006109, 1006115, 1006118    •    ZL readings. Native crops. The f21v detail repeats material above.',22)
im.save('comparison.jpg',quality=92,subsampling=0)
