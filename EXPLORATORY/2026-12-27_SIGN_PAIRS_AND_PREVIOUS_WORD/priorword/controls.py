"""Supplementary analyses chosen after inspecting the basic probe."""
from previous import *
def reference(R,src,subset,B=499):
    s,p,ll,z,o,a,b=zip(*R);L=ids(x[-1] for x in a);T=ids(x[-2] if len(x)>1 else '#' for x in a)
    Y=ids(x[0] for x in b);n=len(R)
    coarse=defaultdict(list)
    for i in range(n):coarse[p[i],z[i],o[i],a[i][0],L[i]].append(i)
    lt=ids(zip(L,T));constant=counts(L)/(counts(lt)*counts(L*32+Y))
    def score(ix):return np.log2(counts(lt*32+Y[ix])*constant[ix]).mean()
    base=score(np.arange(n));rng=np.random.default_rng(8451)
    groups=defaultdict(list)
    for g in coarse.values():
        if len(g)<2 or len(set(T[g]))==1 or len(set(Y[g]))==1:continue
        u=sorted(g,key=lambda i:len(a[i]))
        groups[tuple(Counter(len(a[i]) for i in u).values())].append(u)
    masks=[(np.array(rows),np.cumsum([0]+list(size))) for size,rows in groups.items()]
    scores=[];indices=np.arange(n)
    for kind in ['coarse','length','random_split']:
        vals=[];support=[]
        for _ in range(B):
            changed=0
            for mat,bounds in masks:
                if kind=='random_split':mat=rng.permuted(mat,axis=1)
                spans=[(0,mat.shape[1])] if kind=='coarse' else list(zip(bounds,bounds[1:]))
                for lo,hi in spans:
                    w=mat[:,lo:hi]
                    if hi-lo>=2:
                        indices[w]=rng.permuted(w,axis=1)
                        changed+=(hi-lo)*((np.ptp(T[w],axis=1)>0)&(np.ptp(Y[w],axis=1)>0)).sum()
                    else:indices[w]=w
            vals.append(score(indices));support.append(changed)
        vals=np.asarray(vals)
        scores.append(dict(source=src,subset=subset,reference=kind,n=n,eligible_mean=np.mean(support),
             cmi=base,expected=np.mean(vals),gain=base-np.mean(vals),replicates=B,ge=int((vals>=base-1e-12).sum())))
    return scores
def adaptive(R,src,subset):
    s,p,ll,z,o,a,b=zip(*R);L=ids(x[-1] for x in a);T=ids(x[-2] if len(x)>1 else '#' for x in a)
    Y=ids(x[0] for x in b);n=len(s);K=32
    X=ids(s);LT=ids(zip(L,T));M=ids(map(len,a));LM=ids(zip(L,M));LMT=ids(zip(L,M,T))
    # count all training cells on rows where at least the focal sheet is omitted
    def calculate(use):
        Xr=X[use];Yr=Y[use];Z=counts(Yr)-counts(Xr*K+Yr)
        u=(Z+.5)/(len(Xr)-counts(Xr)+.5*K)
        def fit(features):
            f=features[use];sq=ids(zip(Xr,f))
            return counts(f*K+Yr)-counts(sq*K+Yr),counts(f)-counts(sq)
        ct,dn=fit(L)
        base=(ct+16*u)/(dn+16)
        a2,b2=fit(LT);a3,b3=fit(LM);a4,b4=fit(LMT)
        grid=np.array([8,32,128,512,2048])[:,None]
        def aug(c,d,pred):
            ratio=np.log2((c+grid*pred)/((d+grid)*pred))
            return np.vstack((np.zeros(len(pred)),ratio))
        return base,aug(a2,b2,base),aug(a3,b3,base),a4,b4
    allr=calculate(np.ones(n,bool));outcomes=[];by=[]
    for q in sorted(set(s)):
        mask=np.array([h==q for h in s])
        tr=calculate(~mask)
        # Each inner prediction excludes its own sheet AND the entire outer test sheet.
        choose2=int(np.argmax(tr[1].sum(axis=1)));choose3=int(np.argmax(tr[2].sum(axis=1)))
        def fourth(group):
            base,_,length,a4,b4=group
            pred=base*2**length[choose3]
            grid=np.array([8,32,128,512,2048])[:,None]
            return np.vstack((np.zeros(len(pred)),np.log2((a4+grid*pred)/((b4+grid)*pred))))
        choose4=int(np.argmax(fourth(tr).sum(axis=1)))
        labels=['omit','8','32','128','512','2048']
        v=[allr[1][choose2,mask].mean(),allr[2][choose3,mask].mean(),fourth(allr)[choose4,mask].mean()]
        by.append(dict(source=src,subset=subset,sheet=q,n=mask.sum(),focal=int(q in targets),
                       pen_alpha=labels[choose2],len_alpha=labels[choose3],extra_alpha=labels[choose4],
                       pen_gain=v[0],len_gain=v[1],extra_gain=v[2]))
    for f in ['all','focal12','background']:
        sel=[z for z in by if f=='all' or z['focal']==int(f=='focal12')]
        for name in ('pen','len','extra'):
            n=sum(x['n'] for x in sel)
            arr=np.array([x[name+'_gain'] for x in sel])
            outcomes.append(dict(source=src,subset=subset,scope=f,metric=name,n=n,sheets=len(sel),positive=int((arr>1e-10).sum()),
                          omitted=sum(x[name+'_alpha']=='omit' for x in sel),
                          gain=sum(x['n']*x[name+'_gain'] for x in sel)/n))
    return by,outcomes
if __name__=='__main__':
    refs=[];folds=[];cv=[]
    for src in ['ZL3b-n','IT2a-n']:
        pages=words(src)
        for mode in ['raw','interior']:
            R=pairset(pages,mode)
            b0,c0=adaptive(R,src,mode);folds.extend(b0);cv.extend(c0)
            for flag in ['full','focal','x30']:
                cnt=Counter(w for *_,u,v in R for w in [u,v])
                top=set(sorted(cnt,key=lambda t:(-cnt[t],t))[:30])
                sub=R if flag=='full' else ([r for r in R if r[0] in targets] if flag=='focal' else [r for r in R if not top.intersection(r[-2:])])
                refs.extend(reference(sub,src,mode+'_'+flag))
    save('controls',refs);save('nested_folds',folds);save('nested',cv)
