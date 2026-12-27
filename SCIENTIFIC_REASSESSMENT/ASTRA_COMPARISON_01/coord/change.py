"""Between-sheet coordination, with matched bases, blocked shuffles and out-of-sheet prediction."""
import numpy as np
import re,csv,sys,hashlib,itertools
from refit import blocked
from collections import defaultdict,Counter
from pathlib import Path
out=Path(__file__).resolve().parent
B=1999
rng=np.random.default_rng(563542)
def write(name,header,rows):
 with (out/(name+'.tsv')).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def get(w,axis):
 if axis=='len':
  m=re.fullmatch('(.*?)(?<!e)(ee?)dy',w)
  if m:return ('e',m[1],len(m[2])-1)
  m=re.fullmatch('(.*?)a(ii?)n',w)
  if m:return ('i',m[1],len(m[2])-1)
 if axis=='d' and (m:=re.fullmatch('(.+?)(d?)y',w)) and m[1].endswith('e'):return ('d',m[1],int(bool(m[2])))
 if axis=='ch' and (m:=re.fullmatch('(ch|sh)(.+)',w)):return ('ch',m[2],int(m[1]=='sh'))
def run(code,mode,axis,omit=False):
 slots=[]; obs=defaultdict(list);folds=defaultdict(list)
 for l in data.splitlines():
  if '$Q=' in l and l.startswith('<f'):tags=dict(re.findall(r'\$(\w)=([^ >]+)',l))
  m=re.match(r'<(f[^,]+),.P.>\s*(.*)',l)
  if not m:continue
  loc,s=m.groups()
  if hand:=re.search('<@H=(.)>',s):tags['H']=hand[1]
  h=tags['H'];sheet=tags['Q']+tags['B'];page=loc.split('.')[0]
  if h not in ('2','3') or loc=='f78v.8':continue
  s=re.sub('<[-~]>','.!.' ,s)
  if omit and sheet in ('M4','T6'):continue
  w=re.sub('<[^>]+>','',s).strip('.').replace(',','' if mode=='join' else '.').split('.')
  pos={}
  for j,t in enumerate(w):
   if not re.fullmatch('[a-z]+',t):pos.clear();continue
   v=get(t,axis)
   if not v:continue
   a=len(slots);pos[j]=a;slots.append((v[:2],v[2],h,sheet,page,loc,j+1,t))
   for dist in [1,2,3]:
    if j-dist not in pos:continue
    i=pos[j-dist];u=slots[i][0]
    if u==v[:2]:continue
    pair=(u,v[:2]);family=''.join(sorted([u[0],v[0]]))
    obs[family,dist,tuple(sorted(pair))].append((i,a))
    folds[family,dist,h].append((i,a))
 if not slots:return
 real=np.array([x[1] for x in slots],dtype='int8')
 keys=defaultdict(list)
 for i,(stem,y,h,sh,pg,*_) in enumerate(slots):keys[h,pg,stem].append(i)
 # Every physical token receives a single randomized state, reused at every comparison.
 arr=np.tile(real,(B+1,1))
 for ii in keys.values():
  if np.ptp(real[ii]):arr[1:,ii]=rng.permuted(arr[1:,ii],axis=1)
 groups=defaultdict(list)
 for (fam,d,bases),pairs in obs.items():
  for (x,y),(a,b) in itertools.combinations(pairs,2):
   if slots[x][3]==slots[a][3]:continue
   ori='same' if slots[x][0]==slots[a][0] else 'reverse'
   if ori=='reverse':a,b=b,a
   groups[fam,d,ori].append((x,y,a,b))
 for (fam,d,ori),g in sorted(groups.items()):
  label=mode if not omit else mode+'-omit-M4-T6'
  bucket=[code,label,fam,d,ori]
  count=np.zeros((B+1,4),int)
  for start in range(0,len(g),512):
   i,j,k,m=np.array(g[start:start+512]).T
   dx=arr[:,k]-arr[:,i];dy=arr[:,m]-arr[:,j]
   count[:,0]+=((dx==0)&(dy==0)).sum(1)
   count[:,1]+=((dx==0)^(dy==0)).sum(1)
   count[:,2]+=(dx*dy>0).sum(1);count[:,3]+=(dx*dy<0).sum(1)
  n=count[:,2]+count[:,3];net=count[:,2]-count[:,3]
  lines=set();dyads=set()
  for x,y,a,b in g:
   if real[x]==real[a] or real[y]==real[b]:continue
   lines.update((slots[x][5],slots[a][5]));dyads.add(tuple(sorted((slots[x][3],slots[a][3]))))
   if mode=='split':
    changes.append(bucket+[slots[x][5],slots[x][6],slots[x][-1],slots[y][-1],slots[a][5],min(slots[a][6],slots[b][6]),slots[a][-1],slots[b][-1],int(real[a]-real[x]),int(real[b]-real[y])])
  stats.append(bucket+[len(g),*count[0],len(lines),len(dyads),n[1:].mean(),(n>=n[0]).mean(),net[0],net[1:].mean(),(net>=net[0]).mean()])
 # Give each target one score. Learn association from all other sheets of this hand.
 for (fam,d,h),pairs in sorted(folds.items()):
  counts=Counter();within=Counter()
  for i,j in pairs:
   key=(slots[i][0],slots[j][0]);sh=slots[i][3]
   for x in (-1,real[i]):
    counts[key,x,real[j]]+=1;within[sh,key,x,real[j]]+=1
  label=mode if not omit else mode+"-omit-M4-T6"
  r=[]
  # One common log odds ratio in each training fold, with half added once to the sums.
  # Each specific ordered pair of bases is a stratum.
  beta={}
  for sh in sorted({slots[i][3] for i,j in pairs}):
   B0=B1=.5
   for k in sorted({(slots[i][0],slots[j][0]) for i,j in pairs}):
    a,b,c,d1=[counts[k,x,z]-within[sh,k,x,z] for x,z in [(0,0),(0,1),(1,0),(1,1)]]
    n=a+b+c+d1
    if n:
     B0+=a*d1/n
     B1+=b*c/n
   beta[sh]=np.log(B0/B1)
  for i,j in pairs:
   key=(slots[i][0],slots[j][0]);sh=slots[i][3]
   def freq(x,z):return counts[key,x,z]-within[sh,key,x,z]
   tot=freq(-1,0)+freq(-1,1)
   if tot<2:continue
   p=(freq(-1,1)+.5)/(tot+1)
   a,b=freq(real[i],0),freq(real[i],1)
   q=(b+4*p)/(a+b+4)
   gain=np.log2((q if real[j] else 1-q)/(p if real[j] else 1-p))
   # Solve for intercept with marginal predicted rate p, using training x only.
   px=(freq(1,1)+freq(1,0)+.5)/(tot+1)
   lo,hi=-40.,40.
   for _ in range(48):
    z=(lo+hi)/2
    if (1-px)/(1+np.exp(-z))+px/(1+np.exp(-z-beta[sh]))<p:lo=z
    else:hi=z
   pooled=1/(1+np.exp(-z-beta[sh]*real[i]))
   gp=np.log2((pooled if real[j] else 1-pooled)/(p if real[j] else 1-p))
   r.append((sh,gain,gp))
   pred.append([code,label,fam,d,h,sh,slots[i][5],slots[i][6],slots[i][-1],slots[j][-1],tot,a+b,p,q,real[j],gain,pooled,gp,beta[sh]])
  if r:
   by=defaultdict(float)
   bp=defaultdict(float)
   for sh,gain,gp in r:by[sh]+=gain;bp[sh]+=gp
   if fam in ('ee','dd') and d==1 and not omit:
    summary,bysh=blocked(arr,slots,pairs)
    assert summary[0]==len(r) and abs(summary[1]-sum(bp.values())/len(r))<1e-8
    checks.append([code,label,fam,h,*summary])
    bysheet.extend([[code,label,fam,h,*z] for z in bysh])
   score.append([code,label,fam,d,h,len(pairs),len(r),len(by),sum(x>1e-9 for x in by.values()),sum(by.values())/len(r),min(by.values()),max(by.values()),sum(x>1e-9 for x in bp.values()),sum(bp.values())/len(r)])
checks=[];bysheet=[];stats=[];changes=[];pred=[];score=[]
pack=Path(sys.argv[1]).read_text()
for code,mode in [('ZL3b','split'),('IT2a','split'),('ZL3b','join')]:
 data=pack.split('===== BEGIN SOURCE: '+code+'-n.txt =====')[1].split('===== END SOURCE:')[0]
 for axis in ('len','d','ch'):run(code,mode,axis)
for code in ['ZL3b','IT2a']:
 data=pack.split('===== BEGIN SOURCE: '+code+'-n.txt =====')[1].split('===== END SOURCE:')[0]
 for axis in ('len','d'):run(code,'split',axis,True)
write('comparisons' ,'reading commas family distance order pairs stable one_change parallel opposite both_lines both_sheet_pairs mean_both tail_both net mean_net tail_net',stats)
write('changes','reading commas family distance order line1 slot1 A1 B1 line2 slot2 A2_aligned B2_aligned deltaA deltaB',changes)
write('predictions','reading commas family distance hand sheet line slot word1 word2 train condition_n base_long conditional_long actual gain_bits pooled pooled_gain_bits log_OR',pred)
write('performance','reading commas family distance hand all tested sheets positive_sheets mean_gain_bits min_sheet_total max_sheet_total pooled_positive pooled_mean',score)

write('refit','reading commas family hand tested gain mean_null q95_null upper_tail',checks)
write('sheets','reading commas family hand sheet tested total_gain mean_null_total',bysheet)
