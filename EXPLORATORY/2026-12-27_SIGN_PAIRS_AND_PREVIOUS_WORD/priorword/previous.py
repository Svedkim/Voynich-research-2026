"""Exploratory previous-group prediction. Run with the local corpus pack as first argument."""
from pathlib import Path
import sys, re, csv, hashlib, math
from collections import Counter, defaultdict
import numpy as np
out=Path(__file__).resolve().parent
pack=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
targets=set("A1 A2 A3 B1 B2 B3 C1 C2 C3 D3 E3 G3".split())
def words(src):
    text=pack.decode().split('===== BEGIN SOURCE: '+src+'.txt =====')[1].split('===== END SOURCE:')[0]
    keep=False; pages=defaultdict(list);sheets={};hands=defaultdict(set)
    for r in text.splitlines():
        h=re.match(r'^<(f[^.>]+)>',r)
        if h:
            p=h[1];meta=dict(re.findall(r'\$(\w)=([^ >]+)',r))
            sh=meta.get('Q','?')+meta.get('B','?');hand=meta.get('H')
            keep=meta.get('I')=='H' and sh[0]!='T' and sh!='M1'
            continue
        if not keep:continue
        m=re.match(r'^<(f[^.>]+)\.\d+,.(..)>(.*)',r)
        if not m:continue
        t=m[3];ov=re.search(r'<@H=(.)>',t)
        if ov:hand=ov[1]
        if m[2]!='P0':continue
        hands[p].add(hand)
        if hand!='1':continue
        assert m[1]==p
        sheets[p]=sh
        opener='<%>' in t
        t=re.sub(r'<[-~]>','|',t)
        t=re.sub('<[^>]*>','',t)
        t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
        t=re.sub(r'@\d+;','*',t)
        w=[];sep=defaultdict(str)
        for z in re.split(r'([.,|])',t):
            if z in {'.',',','|'}:
                sep[len(w)]+=z
                continue
            a=tuple(re.findall('c[tkpf]h|ch|sh|[a-z*?]',re.sub(r"[{}'\s]","",z)))
            if a:w.append(a)
        if w:pages[p].append((opener,w,sep))
    pages={p:l for p,l in pages.items() if hands[p]=={'1'}}
    assert len(pages)==95
    return [(p,sheets[p],l) for p,l in pages.items()]
def normal(a):
    return a[1:] if a[:2]==('q','o') and len(a)>2 else a
def pairset(pages,mode):
    pairs=[]
    for p,s,L in pages:
        assert s[0]!='T' and s!='M1'
        for ln,(opener,w,sep) in enumerate(L):
            for i,(a,b) in enumerate(zip(w,w[1:])):
                if sep[i+1]!='.' or {'*','?'}.intersection(a+b):continue
                if mode in ('normalized','interior'):a,b=normal(a),normal(b)
                if mode=='interior' and (min(len(a),len(b))<3 or i==0 or i+2==len(w) or '|' in sep[i]+sep[i+2]):continue
                if mode=='long' and len(a)<3:continue
                zone=0 if i==0 else (2 if i+2==len(w) else 1)
                pairs.append((s,p,ln,zone,opener,a,b))
    return pairs
def ids(keys):
    d={}
    return np.array([d.setdefault(k,len(d)) for k in keys],dtype=np.int64)
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        for r in rows:w.writerow({k:round(float(v),10) if isinstance(v,(float,np.floating)) else v for k,v in r.items()})
def counts(key):
    return np.bincount(key)[key]
def logloss(rows,source,mode,reps=499):
    # Every cell excludes all pages of the focal sheet. No strings or pair identities exported.
    s,p,ll,z,o,a,b=zip(*rows)
    X=ids(s);L=ids(w[-1] for w in a);T=ids(w[-2] if len(w)>1 else '#' for w in a)
    M=ids(map(len,a));Y=ids(w[0] for w in b);n=len(Y);K=32
    assert max(Y)<K
    LT=ids(zip(L,T));LM=ids(zip(L,M));LMT=ids(zip(L,M,T))
    by_sheet={q:np.array([h==q for h in s]) for q in sorted(set(s))}
    # Hold initial alphabet at 32 possible output classes, including unseen classes.
    marked=np.array([q in targets for q in s]);seen=Counter(zip(a,b));seen_local=Counter(zip(s,a,b))
    novel=np.array([seen[u,v]==seen_local[q,u,v] for q,u,v in zip(s,a,b)])
    # Fold-specific exclusion of the 30 most frequent types in either role during training.
    common={}
    for q in by_sheet:
        cnt=Counter(w for h,u,v in zip(s,a,b) if h!=q for w in [u,v])
        common[q]=set(sorted(cnt,key=lambda t:(-cnt[t],t))[:30])
    unusual=np.array([u not in common[q] and v not in common[q] for q,u,v in zip(s,a,b)])
    def setscore(labels):
        def inside(c):
            g=ids(zip(X,c))
            return counts(c*K+labels)-counts(g*K+labels),counts(c)-counts(g)
        u=(counts(labels)-counts(X*K+labels)+.5)/(n-counts(X)+.5*K)
        a1,d1=inside(L);a2,d2=inside(LT);a3,d3=inside(LM);a4,d4=inside(LMT)
        def add(ct,den,prior,alpha):return (ct+alpha*prior)/(den+alpha)
        f=add(a1,d1,u,16);k=add(a3,d3,f,32)
        return dict(last=np.log2(f),plus_length=np.log2(k/f),
                    penultimate=np.log2(add(a2,d2,f,32)/f),
                    penultimate_loose=np.log2(add(a2,d2,f,8)/f),
                    penultimate_strong=np.log2(add(a2,d2,f,128)/f),
                    penultimate_after_length=np.log2(add(a4,d4,k,32)/k))
    truth=setscore(Y)
    for subset,msk in [('all',np.ones(n,dtype=bool)),('focal12',marked),('background',~marked),('novel_pair',novel),('seen_pair',~novel),('outside_top30',unusual),('interior_zone',np.array(z)==1)]:
        if not msk.any():continue
        for what,score in truth.items():
            qs=[(q,score[msk&g]) for q,g in by_sheet.items() if (msk&g).any()]
            score_rows.append(dict(source=source,variant=mode,subset=subset,metric=what,n=int(msk.sum()),average=score[msk].mean(),sheets=len(qs),positive=sum(float(np.mean(arr))>0 for _,arr in qs),
               minimum_omit_score=min(score[msk&~by_sheet[q]].mean() for q,_ in qs),maximum_omit_score=max(score[msk&~by_sheet[q]].mean() for q,_ in qs)))
    for q,g in by_sheet.items():
        by_rows.append(dict(source=source,variant=mode,sheet=q,focal=int(q in targets),n=int(g.sum()),**{k:v[g].mean() for k,v in truth.items()}))
    for fix in (False,True):
        # Exact conditioning of reassignment, including previous first sign and page.
        keys=defaultdict(list)
        for i in range(n):keys[(p[i],z[i],o[i],a[i][0],L[i],M[i] if fix else None)].append(i)
        # Groups where either penultimate or outcome never varies cannot affect these scores.
        live=[g for g in keys.values() if len(set(T[g]))>1 and len(set(Y[g]))>1]
        batches=[np.array([g for g in live if len(g)==d]) for d in sorted(set(map(len,live)))]
        rng=np.random.default_rng(7729+int(fix))
        ll1=ids(zip(X,LT));ll2=ids(zip(X,LMT))
        cL=counts(L);cLT=counts(LT);cLTt=cLT-counts(ll1);cLMTt=counts(LMT)-counts(ll2)
        bg=(counts(Y)-counts(X*K+Y)+.5)/(n-counts(X)+.5*K)
        lfreq=counts(L*K+Y)
        pred=(lfreq-counts(ids(zip(X,L))*K+Y)+16*bg)/(cL-counts(ids(zip(X,L)))+16)
        lenpred=pred*2**truth["plus_length"]
        def metric(ix):
            # The reassignment only exchanges labels within a sheet and last-sign stratum.
            # Thus the original baseline probabilities travel with the reassigned outcome.
            y=Y[ix];t=counts(LT*K+y)
            cmi=np.log2(t*cL/(cLT*lfreq[ix])).mean()
            pred2=(t-counts(ll1*K+y)+32*pred[ix])/(cLTt+32)
            loss=np.log2(pred2/pred[ix])
            scores={'cmi':cmi,'penultimate':loss.mean(),'focal_penultimate':loss[marked].mean()}
            if fix:
                pred4=(counts(LMT*K+y)-counts(ll2*K+y)+32*lenpred[ix])/(cLMTt+32)
                scores['penultimate_after_length']=np.log2(pred4/lenpred[ix]).mean()
            return scores
        ix=np.arange(n);real=metric(ix)
        for key in ('penultimate','penultimate_after_length'):
            if key in real:assert abs(real[key]-truth[key].mean())<1e-12
        sims=[]
        for j in range(reps):
            for mat in batches:
                ix[mat]=rng.permuted(mat,axis=1)
            if j==0:
                baseline=setscore(Y[ix])
                for key in ('penultimate','penultimate_after_length'):
                    if key in real:assert abs(metric(ix)[key]-baseline[key].mean())<1e-12
            sims.append(metric(ix))
        for k,v in real.items():
            sample=np.array([d[k] for d in sims])
            null_rows.append(dict(source=source,variant=mode,length_held=int(fix),metric=k,n=n,groups=len(keys),eligible_rows=sum(map(len,live)),
               focal_eligible_rows=sum(int(marked[g].sum()) for g in live),observed=v,reference=sample.mean(),difference=v-sample.mean(),sd=sample.std(ddof=1),
               replicates=reps,at_least=int((sample>=v-1e-12).sum()),upper_fraction=(1+(sample>=v-1e-12).sum())/(reps+1)))
if __name__=='__main__':
    score_rows=[];by_rows=[];null_rows=[]
    for source in ('ZL3b-n','IT2a-n'):
        P=words(source)
        assert {q for _,q,_ in P}>=targets
        for mode in ('raw','normalized','interior','long'):
            rows=pairset(P,mode)
            logloss(rows,source,mode)
    save('prediction',score_rows);save('sheets',by_rows);save('reference',null_rows)
