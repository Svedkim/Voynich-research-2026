"""Stress test selected d changes with one intervening word, preserving pairs on both sides."""
from pathlib import Path
import re,csv,collections,itertools,random,statistics
import sys
D=Path(__file__).resolve().parent
R=1999
def de(w):
 m=re.fullmatch('(.+?)(d?)y',w)
 return (m[1],int(bool(m[2]))) if m and m[1].endswith('e') else None
def run(code,mode):
 rng=random.Random(548)
 storage=collections.defaultdict(list)
 for l in Path(sys.argv[1]).read_text().split('===== BEGIN SOURCE: '+code+'-n.txt =====')[1].split('===== END SOURCE:')[0].splitlines():
  if '$Q=' in l and l.startswith('<f'):tags=dict(re.findall(r'\$(\w)=([^ >]+)',l))
  m=re.match(r'<(f[^,]+),.P.>\s*(.*)',l)
  if not m:continue
  loc,s=m.groups()
  if hand:=re.search('<@H=(.)>',s):tags['H']=hand[1]
  h=tags['H'];sheet=tags['Q']+tags['B'];page=loc.split('.')[0]
  if h not in ('2','3') or loc=='f78v.8':continue
  s=re.sub('<[-~]>','.!.' ,s)
  w=re.sub('<[^>]+>','',s).strip('.').replace(',','' if mode=='join' else '.').split('.')
  for x,y,z in zip(w,w[1:],w[2:]):
   if all(re.fullmatch('[a-z]+',t) for t in (x,y,z)): storage[sheet,page,h,y].append((de(x),de(z)))
 fixed=[];moving=[]
 for (sh,pg,h,y),g in storage.items():
  L,T=map(list,zip(*g))
  if not any(L) or not any(T):continue
  if len(set(T))==1 or len(set(L))==1: fixed.extend((sh,x,z) for x,z in g if x and z)
  else:moving.append((sh,[(j,x) for j,x in enumerate(L) if x],T))
 def calculate(items):
  table=collections.defaultdict(lambda:collections.defaultdict(list))
  for sh,(b,x),(c,y) in items:
   if b==c:continue
   if b<c:table[b,c][sh].append((0,x,y))
   else:table[c,b][sh].append((1,y,x))
  score=[0]*8
  for key,a in table.items():
   if len(a)<2:continue
   special=key==('che','she')
   for j,k in itertools.combinations(a.values(),2):
    for o,x,y in j:
     for p,u,v in k:
      r=int(o!=p);t=(x-u)*(y-v)
      score[r]+=t;score[r+2]+=1
      if not special:score[r+4]+=t;score[r+6]+=1
  return score
 sims=[]
 for b in range(R+1):
  items=fixed.copy()
  for sh,L,T in moving:
   if b:rng.shuffle(T)
   items.extend((sh,x,T[j]) for j,x in L if T[j])
  sims.append(calculate(items))
 for ix in (0,1,4,5):
  g=[a[ix] for a in sims]
  yield [code,mode,'omit_che_she' if ix>=4 else 'full','reverse' if ix%2 else 'same',sims[0][ix+2],g[0],statistics.mean(g[1:]),statistics.mean(s[ix+2] for s in sims[1:]),sum(x>=g[0] for x in g)/len(g)]
with (D/'skip.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('reading commas scope orientation pairs net null_net null_pairs upper_tail'.split())
 for code,mode in [('ZL3b','split'),('IT2a','split'),('ZL3b','join')]:w.writerows(run(code,mode))
