"""Run python panel.py Step4A.jsonl ../refs from this directory. Python 3.12, NumPy 2.3.5."""
import collections,csv,sys,json
import numpy as np
from pathlib import Path
def save(filename,data):
 with open(filename,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
  w.writeheader()
  w.writerows(data)
rows=[r['tokens'] for r in map(json.loads,open(sys.argv[1])) if r['quire_code']=='T']
obs=sum(rows,[])
def encode(x):
 dic={w:i for i,w in enumerate(dict.fromkeys(x))}
 return np.array([dic[t] for t in x],dtype=np.int64)
t=encode(obs)
N=len(t)
target=np.sort(np.bincount(t))[::-1]
end=np.cumsum([len(r) for r in rows])
left=end[np.searchsorted(end,np.arange(N),side='right')]-np.arange(N)
masks=[np.flatnonzero(left>=i)for i in range(5)]
def stats(x):
 base=10000
 assert len(x)==N and max(x)<base
 freq=np.bincount(x)
 tw=x*base+np.roll(x,-1)
 th=tw*base+np.roll(x,-2)
 fo=th*base+np.roll(x,-3)
 pairs,indices,cn=np.unique(tw[masks[2]],return_inverse=True,return_counts=True)
 trips,idx,c3=np.unique(th[masks[3]],return_inverse=True,return_counts=True)
 iq=masks[3]
 repeat=np.zeros(N,dtype=bool)
 repeat[masks[2]]=cn[indices]>1
 ab,rep=np.unique(tw[iq],return_counts=True)
 match=np.intersect1d(ab[rep==2],trips[c3==2]//base)
 return np.array([len(freq),(freq==1).sum(),(cn>1).sum(),(c3>1).sum(),(np.unique(fo[masks[4]],return_counts=True)[1]>1).sum(),(rep==2).sum(),len(match),(repeat[iq]&repeat[iq+1]).sum(),sum(c3[c3>=2])],dtype=int)
def alloc(x,method):
 freq=np.bincount(x)
 y=[]
 for i,v in enumerate(target):
  pool=np.where(freq>=v)[0]
  if not pool.size:return None
  k=pool[np.argmax(freq[pool]) if method=='largest' else np.argmin(freq[pool])]
  y.append(k)
  freq[k]-=v
 assert not freq.any()
 return np.array(y)
def repeat(x,y,seed,reps):
 rng=np.random.default_rng(seed)
 labels=np.repeat(np.arange(len(target)),target)
 parent=y[labels]
 ranks=np.argsort(parent,kind='stable')
 for i in range(reps):
  p=np.lexsort((rng.random(N),x))
  syn=np.empty_like(x)
  syn[p]=labels[ranks]
  assert np.array_equal(x,y[syn]) and np.array_equal(target,np.bincount(syn))
  yield stats(syn)
keys='types singletons repeated_pairs repeated_triples repeated_fours eligible_twice same_next both_pairs_recur triple_occurrences'.split()
def measures(x):return dict(zip(keys,map(int,x)))
if __name__=="__main__":
 records=[dict(text='Stars',start0=0,**measures(stats(t)))]
 print(records[0],flush=True) 
 summary=[]
 for i,f in enumerate(sorted(Path(sys.argv[2]).glob('*.txt'))):
  a=f.read_text().split()
  start=(len(a)-N)//2
  x=encode(a[start:start+N])
  counts=stats(x)
  records.append(dict(text=f.stem,start0=start,**measures(counts)))
  print(f.stem,counts,flush=True)
  for method in ('largest','tight'):
   y=alloc(x,method)
   if y is None:continue
   seed=715+i
   M=np.stack(list(repeat(x,y,seed,399)))
   bands=np.quantile(M,[.025,.5,.975],axis=0,method='inverted_cdf')
   for j,k in enumerate(keys):
    summary.append(dict(text=f.stem,allocation=method,seed=seed,draws=len(M),metric=k,mean=round(M[:,j].mean(),4),
            q025=int(bands[0,j]),median=int(bands[1,j]),q975=int(bands[2,j]),at_least_stars=sum(M[:,j]>=records[0][k]),at_most_stars=sum(M[:,j]<=records[0][k]),most_labels=int(np.bincount(y).max())))
   print(method,bands[:,2:7].tolist(),flush=True)
 save('Panel.csv',records)
 save('Split.csv',summary)
