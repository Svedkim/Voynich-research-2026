"""Localize the excess cross-space association, with the original pooled ZL permutations.
Run python3 -B link.py PACK. The program emits aggregates, no line sequences.
"""
from pathlib import Path
from collections import defaultdict,Counter
import csv,sys
import numpy as np
from epi_review.rebuild import pairs,stratum,code,triple_bits
base=Path(__file__).resolve().parent
T=pairs(sys.argv[1])
shared=set('A2 A3 B1 B2 B3 C1 C2 C3 D3 E3 G3'.split())
out=[]
def analyze(t,subset,length,seed,detail):
    # Rows are (penultimate, final), columns next initial, with joint counts indexed by this pair.
    n=len(t);A=list(dict.fromkeys(r.a[-2:] for r in t));B=list(dict.fromkeys(r.b[0] for r in t))
    st=code((stratum(r),len(r.a) if length else 0) for r in t)
    x=code(r.a[-2:] for r in t);y=code(r.b[0] for r in t)
    X,Y=len(A),len(B)
    L=code(a[-1] for a in A)
    size=np.bincount(L[x]);r=np.bincount(x)
    c=np.bincount(L[x]*Y+y,minlength=len(size)*Y).reshape(-1,Y)
    # Expected counts if Y were independent of penultimate given final, fixed throughout.
    exp=r[:,None]*c[L]/size[L,None]
    logE=np.log2(exp,where=exp>0,out=np.zeros_like(exp))
    lut=np.zeros(n+1);lut[1:]=np.arange(1,n+1)*np.log2(np.arange(1,n+1))
    order=np.argsort(st,kind='stable');rng=np.random.default_rng([825100000,seed,10000000])
    groups=defaultdict(list)
    for j,k in enumerate(st):groups[k].append(j)
    varied=np.zeros(n,dtype=bool)
    for g in groups.values():
        if len(set(x[g]))>1 and len(set(y[g]))>1:varied[g]=True
    def mat(u):
        m=np.bincount(u,minlength=X*Y).reshape(X,Y)
        return (lut[m]-m*logE)/n
    def trials():
        yield mat(x*Y+y)
        for _ in range(1000):yield mat(x[order]*Y+y[np.argsort(st+rng.random(n))])
    rows=np.empty((1001,X));cols=np.empty((1001,Y))
    for j,m in enumerate(trials()):rows[j]=m.sum(axis=1);cols[j]=m.sum(axis=0)
    raw=rows.sum(axis=1)
    assert abs(raw[0]-triple_bits(t))<1e-10 and np.allclose(raw,cols.sum(axis=1))
    if subset=='all' and not length:assert abs(raw[0]-raw[1:].mean()-.010368243094169588)<1e-10
    def rec(tag,key,axis,mask):
        a,idx=(rows,x) if axis=='previous' else (cols,y)
        v=a[:,mask].sum(axis=1);nn=mask[idx]
        delta=v[0]-v[1:].mean()
        out.append(dict(subset=subset,match_length=int(length),axis=axis,group=tag,label=key,pairs=n,selected=int(nn.sum()),in_variable_cells=int((nn&varied).sum()),observed=v[0],null=v[1:].mean(),difference=delta,fraction=delta/(raw[0]-raw[1:].mean()),upper=(1+int((v[1:]>=v[0]-1e-12).sum()))/1001))
    rec('total','all','previous',np.ones(X,bool))
    for tag,W,e in [('ending',A,'previous'),('initial',B,'following')]:
        for u in sorted(set(z[-1] if e=='previous' else z for z in W)):
            if detail or u in ('m','d','ch','r','l','y'):
                rec(tag,u,e,np.array([(z[-1] if e=='previous' else z)==u for z in W]))
    rec('initial_set','d+ch','following',np.array([z in ('d','ch') for z in B]))
    for w in A:
        if detail or w in [('a','m'),('ch','e'),('e','y'),('o','d')]:
            rec('tail','·'.join(w) if len(w)>1 else '∅·'+w[0],'previous',np.array([z==w for z in A]))
for sub,subT,k in [('all',T,1),('common_11',[z for z in T if z.sheet in shared],22),('omit_A3',[z for z in T if z.sheet!='A3'],34),('omit_m',[z for z in T if z.a[-1]!='m'],35),('omit_y',[z for z in T if z.a[-1]!='y'],37),('omit_ey_dy',[z for z in T if z.a[-2:] not in [('e','y'),('d','y')]],38),('omit_next_k',[z for z in T if z.b[0]!='k'],39),('omit_m_d_ch',[z for z in T if z.a[-1]!='m' and z.b[0] not in ('d','ch')],36)]:
 for length in (False,True):analyze(subT,sub,length,k+100*length,sub=='all')
with (base/'link.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader()
 for a in out:w.writerow({k:round(float(v),11) if isinstance(v,(np.floating,float)) else v for k,v in a.items()})
