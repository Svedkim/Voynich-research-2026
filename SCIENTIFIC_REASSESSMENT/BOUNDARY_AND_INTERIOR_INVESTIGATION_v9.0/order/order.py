"""Run python order.py project_sources [output_dir] [number_of_draws]."""
import csv, hashlib, json, sys
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations, pairwise, product, permutations
import numpy as np

src=Path(sys.argv[1])
dest=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent
dest.mkdir(parents=True,exist_ok=True)
B=int(sys.argv[3]) if len(sys.argv)>3 else 1999
path,=src.glob('01-*.jsonl')
assert hashlib.sha256(path.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
records=list(map(json.loads,path.read_text(encoding='utf-8-sig').splitlines()))

def write(name,data):
    with (dest/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=data[0],lineterminator='\n')
        w.writeheader()
        w.writerows(data)

def edit(x,y):
    d=list(range(len(y)+1))
    for a in x:
        c=[d[0]+1]
        for j,b in enumerate(y):
            c.append(min(d[j]+(a!=b),c[-1]+1,d[j+1]+1))
        d=c
    return d[-1]

def keys(x,y,i,n):
    # Directed character pairs, then exact bigram and a positional diagnostic.
    return [(a,b,x[-a] if len(x)>=a else '_',y[b-1] if len(y)>=b else '_')
            for a,b in product([1,2,3],repeat=2)]+[('words',x,y),('slot',i==0,i==1,i==n-2,x)]
rules=['grid','depth2','penult_second','inside_to_outer','outer_to_inside','whole','slot','one_edit','similar','facing']

def trial_set(qonly,condition=False):
    train=Counter()
    local=defaultdict(Counter)
    freq=Counter()
    bysheet=defaultdict(Counter)
    fixed=[]
    changing=[]
    pairs=[]
    permute=[]
    conditional=defaultdict(list)
    for r in records:
        if qonly and r['quire_code']!='T':continue
        sheet=r['physical_bifolio']
        tokens=r['tokens']
        freq.update(tokens)
        bysheet[sheet].update(tokens)
        bounds=[0]+sorted(d['token_index_after_boundary'] for d in r['drawing_boundaries'])+[len(tokens)]
        for lo,hi in pairwise(bounds):
            t=tokens[lo:hi]
            n=len(t)
            bins=defaultdict(list)
            for i in range(1,n-1):
                bins[len(t[i]),t[i][0],t[i][-1]].append(i)
            live=[v for v in bins.values() if len({t[i] for i in v})>1]
            options={i:v for v in live for i in v}
            shift=len(fixed)
            fixed.extend(t)
            for v in live:permute.append([i+shift for i in v])
            if condition and live:
                # Hold total adjacent edit distance fixed separately in each stretch.
                def cost(v):
                    return sum(edit(x,y) for x,y in pairwise(v))
                target=cost(t)
                positions=sum(live,[])
                allowed=[]
                for choices in product(*(permutations(v) for v in live)):
                    arrangement=list(sum(choices,()))
                    candidate=t.copy()
                    for i,j in zip(positions,arrangement):candidate[i]=t[j]
                    if cost(candidate)==target:allowed.append([shift+j for j in arrangement])
                conditional[len(positions),len(allowed)].append(([shift+j for j in positions],allowed))
            codes={}
            for k,(x,y) in enumerate(pairwise(t)):
                if k in options or k+1 in options:
                    codes[k]=len(changing)
                    changing.append((k+shift,sheet,k,n,[i+shift for i in options.get(k,[k])],
                                     [i+shift for i in options.get(k+1,[k+1])]))
                else:
                    v=keys(x,y,k,n)
                    train.update(v)
                    local[sheet].update(v)
            for v in live:
                for i,j in combinations(v,2):
                    cuts=sorted({i-1,i,j-1,j})
                    swap={i:j,j:i}
                    a=[codes[k] for k in cuts]
                    b=[(codes[k],shift+swap.get(k,k),shift+swap.get(k+1,k+1)) for k in cuts]
                    meta=dict(sheet=sheet,locus=r['locus_id'],Q20=int(r['quire_code']=='T'),language=r['currier_language'],
                              drawing=int(len(bounds)>2),start=lo+1,stop=hi,i=lo+i+1,j=lo+j+1,x=t[i],y=t[j],
                              deep=int(i>=2 and j<=n-3))
                    pairs.append((meta,a,b,shift+i,shift+j))

    # Number each possible edge occurrence, including those that can arise only
    # under a swap or a shuffle. Compact the feature tables to affected keys.
    lookup=np.zeros((len(changing),4,4),int)
    source=np.zeros(len(fixed),int)
    for group in permute: source[group]=np.arange(len(group))
    occurrences=[]
    ids={}
    fixed_counts=[]
    def index(s,k):
        if (s,k) not in ids:
            ids[s,k]=len(ids)
            fixed_counts.append((local[s] if s else train)[k])
        return ids[s,k]
    for e,(p,s,k,n,left,right) in enumerate(changing):
        for a,b in product(left,right):
            x,y=fixed[a],fixed[b]
            kk=keys(x,y,k,n)
            d=edit(x,y)
            lookup[e,source[a],source[b]]=len(occurrences)
            occurrences.append(([index(None,z) for z in kk],[index(s,z) for z in kk],int(d==1),-d))
    global_ids,local_ids,one,similar=map(np.array,zip(*occurrences))
    fixed_counts=np.array(fixed_counts)
    starts=np.array([z[0] for z in changing])
    observed=np.array([k for _,a,*_ in pairs for k in a])
    alt,ii,jj=map(np.array,zip(*(v for _,_,b,*_ in pairs for v in b)))
    assert np.array_equal(observed,alt)
    first=np.cumsum([0]+[len(z[1]) for z in pairs])[:-1]
    # Every feature is counted once per affected edge, before any comparison.
    def rate(P):
        edges=lookup[np.arange(len(changing)),P[starts],P[starts+1]]
        A=edges[observed]
        C=lookup[alt,P[ii],P[jj]]
        counts=fixed_counts+np.bincount(global_ids[edges].ravel(),minlength=len(ids))+np.bincount(local_ids[edges].ravel(),minlength=len(ids))
        fit=counts[global_ids]-counts[local_ids]
        ll=np.log1p(fit)
        M=np.add.reduceat(ll[A]-ll[C],first,axis=0)
        one_change=np.add.reduceat(one[A]-one[C],first)
        sim_change=np.add.reduceat(similar[A]-similar[C],first)
        D=np.column_stack((M[:,:9].sum(axis=1),M[:,[0,1,3,4]].sum(axis=1),M[:,4],
                           M[:,[3,6]].sum(axis=1),M[:,[1,2]].sum(axis=1),M[:,9],M[:,10],
                           one_change,sim_change,M[:,0]))
        assert (D[:,-1]==0).all()
        sign=np.sign(np.round(D,10)).astype(np.int8)
        known=np.maximum.reduceat(np.maximum(fit[A,9],fit[C,9]),first)>0
        return sign,known,D[:,0]

    rng=np.random.default_rng(373291)
    unseen=np.zeros(len(fixed),int)
    token=np.array(fixed)
    for p,s,_,_,left,right in changing:
        for i in left+right:unseen[i]=int(freq[fixed[i]]==bysheet[s][fixed[i]])
    out=np.empty((B+1,len(pairs),len(rules)),np.int8)
    seen=np.empty((B+1,len(pairs)),np.int8)
    live=np.empty((B+1,len(pairs)),bool)
    known=np.empty_like(live)
    I,J=map(np.array,zip(*[z[-2:] for z in pairs]))
    pos=np.arange(len(fixed))
    groups=[np.array([v for v in permute if len(v)==k]) for k in sorted(set(map(len,permute)))]
    plans=[tuple(map(np.array,zip(*values))) for values in conditional.values()]
    for draw in range(B+1):
        if draw:
            if condition:
                for positions,choices in plans:
                    pos[positions]=choices[np.arange(len(positions)),rng.integers(choices.shape[1],size=len(positions))]
            else:
                for group in groups:pos[group]=rng.permuted(group,axis=1)
        out[draw],known[draw],margin=rate(source[pos])
        if not draw:original=margin.copy()
        live[draw]=token[pos[I]]!=token[pos[J]]
        seen[draw]=unseen[pos[I]]+unseen[pos[J]]
    assert not out[~live].any()
    assert np.ptp(live.sum(axis=1))==0
    assert np.ptp((live&(seen>0)).sum(axis=1))==0
    assert live[0].sum()==(325 if qonly else 762)
    meta=[z[0] for z in pairs]
    return meta,out,live,seen,known,original

def pct(x,n):
    return round(50+50*float(x)/int(n),4) if n else ''
res=[];rows=[];sheets=[]
for qonly,condition in [(False,False),(True,False),(False,True)]:
    m,out,live,seen,known,original=trial_set(qonly,condition)
    train='Q20' if qonly else 'all'
    S=np.array([z['sheet'] for z in m])
    def mask(k):return np.array([bool(z[k]) for z in m])
    Q=mask('Q20')
    for i,meta in enumerate(m):
        if condition or not live[0,i]:continue
        rows.append(dict(train=train,**meta,unseen=seen[0,i],known_pair=int(known[0,i]),grid_margin=round(original[i],6),
                         **dict(zip(rules,out[0,i]))))
    for name,where in ([('Q20',Q)] if qonly else [('all',np.ones(len(S),bool)),('Q20',Q),('outside',~Q)]):
        for subset,which in [('all',True),('unseen_any',seen>0),('both_unseen',seen==2),('both_seen',seen==0),
                             ('no_known_pairs',~known),('deep',mask('deep')),('drawing_free',~mask('drawing')),
                             ('adjacent',np.array([z['i']+1==z['j'] for z in m]))]:
            if condition:
                if subset!='all':continue
                subset='same_edit_total_conditional'
                which=out[:,:,rules.index('similar')]==0
            ok=where&live&which
            n=ok.sum(axis=1)
            valid=ok[0]
            if not n[0]:continue
            ss=sorted(set(S[valid]))
            O=out[:,where]
            z=(O*ok[:,where,None]).sum(axis=1)
            counts=np.array([(valid&(S==s)).sum() for s in ss])
            nets=np.array([out[0,valid&(S==s)].sum(axis=0) for s in ss])
            if subset=='all':
                for s,num,ns in zip(ss,counts,nets):
                    wins=(out[0,valid&(S==s)]>0).sum(axis=0)
                    for h,rule in enumerate(rules):
                        sheets.append(dict(train=train,test=name,sheet=s,rule=rule,N=num,wins=wins[h],losses=wins[h]-ns[h],
                                           ties=num-2*wins[h]+ns[h],pct=pct(ns[h],num)))
            rng=np.random.default_rng(821)
            wt=rng.multinomial(len(ss),np.ones(len(ss))/len(ss),size=9999)
            boot=50+50*(wt@nets)/(wt@counts)[:,None]
            for h,rule in enumerate(rules):
                win=(out[0,valid,h]>0).sum()
                loss=win-z[0,h]
                loo=[pct(z[0,h]-a,n[0]-b) for a,b in zip(nets[:,h],counts) if n[0]>b]
                rates=50+50*z[1:,h]/np.maximum(n[1:],1)
                d=(n[1:]>0)
                low,high=np.quantile(rates[d],[.025,.975],method='inverted_cdf')
                ge=((z[1:,h]*n[0]>=z[0,h]*n[1:])&d).sum()
                res.append(dict(train=train,test=name,subset=subset,rule=rule,N=n[0],rows=len({a['locus'] for i,a in enumerate(m) if valid[i]}),
                    sheets=len(ss),wins=win,ties=n[0]-win-loss,losses=loss,pct=pct(z[0,h],n[0]),decided_pct=pct(z[0,h],win+loss),
                    sheet_mean=round(50+50*np.mean(nets[:,h]/counts),4),sheets_above=int(sum(nets[:,h]>0)),
                    sheets_below=int(sum(nets[:,h]<0)),omit_min=min(loo,default=''),omit_max=max(loo,default=''),
                    boot_lo=round(np.quantile(boot[:,h],.025),4),boot_hi=round(np.quantile(boot[:,h],.975),4),
                    null_lo=round(low,4),null_hi=round(high,4),ge=ge,draws=d.sum(),upper=round((1+ge)/(1+d.sum()),5)))
assert any(r['train']=='Q20' and r['subset']=='all' and r['rule']=='whole' and
           (r['wins'],r['ties'],r['losses'])==(78,187,60) for r in res)
write('Scores.csv',res)
write('Sheets.csv',sheets)
write('Exchanges.csv',rows)
