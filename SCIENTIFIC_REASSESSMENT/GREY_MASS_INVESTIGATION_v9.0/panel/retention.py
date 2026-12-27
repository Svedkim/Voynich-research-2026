"""Run python retention.py Step4A.jsonl ../refs. Label counts identical to panel.py.
The original word lengths define eligible swaps for all draws. Only the whole-form labels vary.
"""
import numpy as np
import csv,sys,json
from pathlib import Path
from itertools import combinations
from collections import Counter
rows=[r for r in map(json.loads,open(sys.argv[1])) if r['quire_code']=='T']
N=sum(r['token_count'] for r in rows)
target=np.array(sorted(Counter(w for r in rows for w in r['tokens']).values(),reverse=True))
# Reuse the allocation and input encoding functions of panel.py.
from panel import encode,alloc
E=list(csv.DictReader(open('Edges.csv')))
results=[]
def evaluate(a):
 masks=[];cuts=[];z=0
 for r in rows:
  n=r['token_count']
  sh=int(r['physical_bifolio'][-1])-1
  masks.extend([sh]*n);cuts.extend(range(z,z+n-1))
  z+=n
 masks=np.array(masks);cuts=np.array(cuts)
 allix=[]
 z=0
 for r in rows:
  n=r['token_count']
  for i,j in combinations(range(z+1,z+n-1),2):
   if len(a[i])!=len(a[j]) or a[i]==a[j]:continue
   b=sorted({i-1,i,j-1,j})
   src=[(k,k+1) for k in b]
   rev={i:j,j:i}
   alt=[(rev.get(k,k),rev.get(k+1,k+1)) for k in b]
   if len(b)<4: # duplicate same unaltered factor on both sides
    src.append(src[0]);alt.append(src[0])
   allix.append([src,alt])
  z+=n
 arr=np.array(allix)
 def score(x):
  both=x*10000+np.roll(x,-1)
  # Lookup each tested ordered pair in the other five folds.
  keys=x[arr[:,:,:,0]]*10000+x[arr[:,:,:,1]]
  uq,inv=np.unique(np.r_[both[cuts],keys.ravel()],return_inverse=True)
  tab=np.zeros((6,len(uq)),dtype=np.int64)
  np.add.at(tab,(masks[cuts],inv[:len(cuts)]),1)
  fold=masks[arr[:,0,0,0]]
  weights=1+tab.sum(axis=0)[None,:]-tab
  m=np.prod(weights[fold[:,None,None],inv[len(cuts):].reshape(keys.shape)],axis=2)
  return 100*((m[:,0]>m[:,1]).mean()+0.5*(m[:,0]==m[:,1]).mean())
 return score
for i,f in enumerate(sorted(Path(sys.argv[2]).glob('*.txt'))):
 v=f.read_text().split();st=(len(v)-N)//2
 a=v[st:st+N]
 x=encode(a)
 if len(set(a))>len(target):continue
 score=evaluate(a)
 def rate(rule):return float(next(r['pct'] for r in E if (r['text'],r['unit'],r['sample'],r['rule'])==(f.stem,'pool','all',rule)))
 print(f.stem,score(x),rate('whole'),flush=True); assert abs(score(x)-rate('whole'))<.00051
 for method in ['largest','tight']:
  y=alloc(x,method)
  g=np.random.default_rng(715+i)
  lab=np.repeat(np.arange(len(y)),target)
  parent=y[lab]
  ranks=np.argsort(parent,kind='stable')
  scores=[]
  for _ in range(99):
   p=np.lexsort((g.random(N),x));syn=np.empty_like(x);syn[p]=lab[ranks]
   assert np.array_equal(y[syn],x)
   scores.append(score(syn))
  lo,med,hi=np.quantile(scores,[.025,.5,.975],method='inverted_cdf').round(3)
  results.append(dict(text=f.stem,allocation=method,draws=len(scores),edge=rate('end_start'),whole=rate('whole'),relabeled_low=lo,relabeled_median=med,relabeled_high=hi))
with open('Retention.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(results[0]),lineterminator='\n')
 w.writeheader();w.writerows(results)
