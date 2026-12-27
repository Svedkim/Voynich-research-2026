"""Selection check. Reassign whole successor groups and reclassify repeated pairs each time."""
from previous import *
def probe(src,mode,fix,rows,B=499):
    s,p,ll,z,o,a,b=zip(*rows);L=ids(t[-1] for t in a);T=ids(t[-2] if len(t)>1 else '#' for t in a)
    A=ids(a);D=ids(b);Y=ids(w[0] for w in b);X=ids(s);M=ids(map(len,a))
    n=len(X);v=n+1;K=32;assert max(Y)<K
    labels=ids(zip(L,M)) if fix else L
    nested=ids(zip(labels,T));fold=ids(zip(X,nested));den=counts(nested)-counts(fold)
    def enrich(ctx,alpha,prior):
        g=ids(zip(X,ctx))
        return (counts(ctx*K+Y)-counts(g*K+Y)+alpha*prior)/(counts(ctx)-counts(g)+alpha)
    prior=(counts(Y)-counts(X*K+Y)+0.5)/(n-counts(X)+16)
    base=enrich(L,16,prior)
    if fix:base=enrich(labels,2048,base)
    def score(ix):
        # Test outcomes are reclassified after every random assignment.
        pair=A*v+D[ix]
        sorted_ix=np.argsort(pair*v+X,kind='stable')
        uniq,start=np.unique(pair[sorted_ix],return_index=True)
        final=np.r_[start[1:]-1,n-1]
        multiple=X[sorted_ix[start]]!=X[sorted_ix[final]]
        seen=multiple[np.searchsorted(uniq,pair)]
        yy=Y[ix]
        probs=(counts(nested*K+yy)-counts(fold*K+yy)+512*base[ix])/(den+512)
        dl=np.log2(probs/base[ix])
        return dict(n_seen=int(seen.sum()),mean=dl.mean(),seen=dl[seen].mean(),novel=dl[~seen].mean(),gap=dl[seen].mean()-dl[~seen].mean())
    keys=defaultdict(list)
    for i in range(n):keys[(p[i],z[i],o[i],a[i][0],L[i],M[i] if fix else None)].append(i)
    live=[g for g in keys.values() if len({a[i] for i in g})>1 and len({b[i] for i in g})>1]
    batches=[np.array([g for g in live if len(g)==d]) for d in sorted(set(map(len,live)))]
    rng=np.random.default_rng(8722885)
    ix=np.arange(n);orig=score(ix)
    seen_ref=seen_words(rows)
    assert orig['n_seen']==sum(1 for u0,v0 in zip(a,b) if (u0,v0) in seen_ref)
    sims=[]
    for _ in range(B):
        for mat in batches:ix[mat]=rng.permuted(mat,axis=1)
        sims.append(score(ix))
    for k,y in orig.items():
        arr=np.array([r[k] for r in sims])
        outrows.append(dict(source=src,subset=mode,length_held=int(fix),n=n,eligible_rows=sum(map(len,live)),metric=k,observed=y,reference=arr.mean(),difference=y-arr.mean(),sd=arr.std(ddof=1),reps=B,ge=int((arr>=y-1e-12).sum())))
def seen_words(rows):
    d=defaultdict(set)
    for q,*_,a,b in rows:d[a,b].add(q)
    return {k for k,v in d.items() if len(v)>1}
outrows=[]
for src in ['ZL3b-n','IT2a-n']:
    for mode in ['raw','interior']:
        R=pairset(words(src),mode)
        for fix in [False,True]:probe(src,mode,fix,R)
save('repeats',outrows)
