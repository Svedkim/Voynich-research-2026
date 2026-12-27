"""Run python order.py project_sources output_folder. Python 3.12 and numpy 2.3.5.
Exploratory sensitivity of the same eight interior permutations as neighbors.py.
Row-specific uniform permutations, independently across rows. Lag 1 and 2 share draws.
"""
import csv, json, sys, hashlib
from pathlib import Path
import numpy as np
from collections import defaultdict
source=Path(sys.argv[1])/'01-voynich_step4a_line_records_v0.6.jsonl'
out=Path(sys.argv[2])
assert hashlib.sha256(source.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
rows=[r for r in map(json.loads,source.open()) if not r['drawing_boundary_count'] and len(r['tokens'])>=6]
def one(a,b):
    # independent check by trying every single deletion
    if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b):a,b=b,a
    return len(b)==len(a)+1 and any(a==b[:j]+b[j+1:] for j in range(len(b)))
def features(a,b):
    d=one(a,b)
    return (a==b,d,a[0]==b[0],a[-1]==b[-1],d and a[0]==b[0],d and a[0]!=b[0],d and len(a)!=len(b),d and len(a)==len(b))
names='exact one same_first same_last one_same_first one_diff_first indel sub'.split()
N=4999
random=np.random.default_rng(12162026)
summary=[]
examples=[]
for rule,fun in [('length_first',lambda t:(len(t),t[0])),('length',len),('length_last',lambda t:(len(t),t[-1])),('row',lambda t:0),('length_both',lambda t:(len(t),t[0],t[-1]))]:
    ans=np.zeros((2,N+1,len(names)),dtype=np.int32)
    means=np.zeros((2,len(names)))
    for r in rows:
        ts=r['tokens'][1:-1]
        n=len(ts)
        bins=defaultdict(list)
        for i,t in enumerate(ts):bins[fun(t)].append(i)
        masks=[bins[fun(t)] for t in ts]
        F=np.array([[features(x,y) for y in ts] for x in ts],dtype=np.int16)
        base=np.arange(n,dtype=np.int16)
        # Column zero is the observed order.
        P=np.broadcast_to(base[:,None],(n,N+1)).copy()
        for ix in bins.values():
            if len(ix)>1:
                P[ix,1:]=random.permuted(P[ix,1:],axis=0)
        for h in (1,2):
            for i in range(n-h):
                j=i+h
                scores=np.array([F[a,b] for a in masks[i] for b in masks[j] if a!=b])
                mu=scores.mean(axis=0)
                means[h-1]+=mu
                if (scores==scores[0]).all():ans[h-1]+=scores[0]
                else:ans[h-1]+=F[P[i],P[j]]
                if rule in ("length_first","length_both") and len(set(scores[:,1]))>1:
                    examples.append([rule,r['locus_id'],r['physical_bifolio'],r['currier_language'],h,i+2,j+2,ts[i],ts[j],F[i,j,1],round(mu[1],6),' '.join(ts[k] for k in masks[i]),' '.join(ts[k] for k in masks[j])])
    print(rule,ans[:,0,1],means[:,1],flush=True)
    for ix,m in enumerate(names):
        for lag,val,mu in [(1,ans[0,:,ix],means[0,ix]),(2,ans[1,:,ix],means[1,ix]),('1-2',ans[0,:,ix]-ans[1,:,ix],means[0,ix]-means[1,ix])]:
            sims=val[1:]
            assert abs(sims.mean()-mu)<max(1e-6,6*sims.std()/np.sqrt(N))
            q=np.quantile(sims,[.025,.975],method='inverted_cdf')
            summary.append([rule,lag,m,val[0],round(mu,6),round(sims.std(),4),*q,N,int(sum(sims>=val[0])),int(sum(sims<=val[0]))])
for name,header,data in [('Order.csv','rule lag feature observed mean sd q025 q975 draws at_least at_most',summary),
                        ('Variable.csv','rule locus sheet currier lag left_no right_no left right one expected left_pool right_pool',examples)]:
    with (out/name).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(data)
