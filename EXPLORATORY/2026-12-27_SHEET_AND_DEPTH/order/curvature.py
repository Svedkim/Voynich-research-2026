"""Reciprocal inventory residuals after a separate linear trend within each matched block.
Run: python curvature.py /path/to/EXPLORATORY/2026-12-26_SHEET_COMPOSITION
Writes the tables next to this script. Standard library, Python >= 3.10.
"""
from pathlib import Path
from collections import defaultdict
from statistics import mean
from itertools import product, permutations
from bisect import bisect_left, bisect_right
import csv, sys, hashlib, math
root=Path(sys.argv[1])
out=Path(__file__).resolve().parent
files={'pair_scores.csv':'1a73405128c6793541060487952bc2c58115069e8714158ba9a3b043381f9094',
       'four_pairs.csv':'dd09155ffbb1f00b046de21e4ae9ec547e6e964388e9f711121e9157d50879e7'}
data=defaultdict(lambda:defaultdict(dict))
for f,sha in files.items():
    assert hashlib.sha256((root/f).read_bytes()).hexdigest()==sha
    with (root/f).open() as h:
        for row in csv.DictReader(h):
            targets=['overall','inside','outside','cross','both_faces','same_face_less_cross','outside_less_inside'] if f=='pair_scores.csv' else list(row)[3:]
            for target in targets:
                key=(row.get('mode','four'),target)
                data[key][row['block']][int(row['left'].split('-')[1]),int(row['right'].split('-')[1])]=float(row[target])
def analyze(block,S):
    d=sorted(set(i for i,j in S))
    n=len(d)
    assert len(S)==n*n and n in (2,3,4)
    c={i:i-mean(d) for i in d}
    l2=sum(x*x for x in c.values())
    a=sum(S[i,i] for i in d)/n - mean(s for (i,j),s in S.items() if i!=j)
    b=sum(c[i]*c[j]*s/l2 for (i,j),s in S.items())
    p={(i,j):float(i==j)-1/n-c[i]*c[j]/l2 for i,j in S}
    r=sum(p[i,j]*s for (i,j),s in S.items())
    assert abs(a-(b+r)/(n-1))<1e-9
    if n==2: assert abs(r)<1e-9
    if n==3:
        v=dict(zip(d,[d[2]-d[1],d[0]-d[2],d[1]-d[0]]))
        assert abs(sum(v[i]*v[j]*s for (i,j),s in S.items())/sum(z*z for z in v.values())-r)<1e-9
    # Adjacent increment products. Negative means one half's change tends
    # to oppose the next change on the other half, which is incompatible
    # in expectation with noiseless common per-type monotone change.
    def diff(i,j,k,l):
        return S[j,l]-S[j,k]-S[i,l]+S[i,k]
    reversal=mean(-(diff(i,j,j,k)+diff(j,k,i,j))/2 for i,j,k in zip(d,d[1:],d[2:])) if n>2 else None
    cubic=None
    if n==4:
        v=dict(zip(d,[-1,3,-3,1]))
        cubic=sum(v[i]*v[j]*s for (i,j),s in S.items())/20
    return dict(block=block,depths=''.join(map(str,d)),n=n,gain=a,trend_score=b,
                trend_component=b/(n-1),residual_component=r/(n-1),residual_score=r/(n-2) if n>2 else None,
                reversal=reversal,cubic=cubic)
def rank(groups,rows):
    # Simultaneously permute sheet labels in the two halves. Every real
    # pair and every possible alternative remains the same. Only the
    # relationship between sheets and positions changes.
    n=sum(r['n'] for r in rows)
    arrays=[]
    for row in rows:
        S=groups[row['block']]
        d=sorted(set(i for i,j in S))
        k=len(d)
        head=mean(d)
        w=k/(k-1)/n/sum((x-head)**2 for x in d)
        values=[]
        for assignment in permutations(d) if k>2 else [d]:
            c={i:x-head for i,x in zip(d,assignment)}
            z=w*sum(c[i]*c[j]*s for (i,j),s in S.items())
            values.append(z)
        assert abs(mean(values)-k/n*row['gain']/(k-1)) <1e-9
        arrays.append(values)
    obs=sum(v[0] for v in arrays)
    m=len(arrays)//2
    L=[sum(p) for p in product(*arrays[:m])]
    R=sorted(sum(p) for p in product(*arrays[m:]))
    N=len(L)*len(R)
    ge=sum(len(R)-bisect_left(R,obs-x-1e-10) for x in L)
    gt=sum(len(R)-bisect_right(R,obs-x+1e-10) for x in L)
    return dict(ordering_mean=sum(mean(v) for v in arrays),
             flat_sheet_fraction=sum(r['n']/(r['n']-1) for r in rows)/n,
             orderings=N,ge=ge,ties=ge-gt,upper_fraction=ge/N)
def summarize(rows,name):
    n=sum(r['n'] for r in rows)
    def wt(key):
        return sum(r['n']*r[key] for r in rows)/n
    score=[r['residual_score'] for r in rows if r['n']>2]
    contrasts=sum(r['n']-2 for r in rows)
    reversals=[r['reversal'] for r in rows if r['n']>2]
    loo=[mean(score[:i]+score[i+1:]) for i in range(len(score))]
    return dict(subset=name,n=n,gain=wt('gain'),trend_component=wt('trend_component'),
                residual_component=wt('residual_component'),blocks_with_curvature=len(score),contrasts=contrasts,
                block_mean_residual=mean(score),positive=sum(x>1e-10 for x in score),nontied=sum(abs(x)>1e-10 for x in score),
                omit_one_min=min(loo),omit_one_max=max(loo),
                mean_reversal=mean(reversals),reversal_positive=sum(x>1e-10 for x in reversals),reversal_nontied=sum(abs(x)>1e-10 for x in reversals))
def write(name,rows):
    with (out/name).open('w',newline='') as h:
        w=csv.DictWriter(h,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        for r in rows: w.writerow({k:round(v,10) if isinstance(v,float) else v for k,v in r.items()})
blocks=[]; summary=[]
for (mode,target),groups in data.items():
    rows=[analyze(name,S) for name,S in sorted(groups.items())]
    for r in rows: blocks.append(dict(mode=mode,measure=target,**r))
    for subset,srows in [('all',rows),('herbal',[r for r in rows if not r['block'].startswith('M')]),
                         ('hand1',[r for r in rows if r['block'].endswith('1')]),('curvature_available',[r for r in rows if r['n']>2])]:
        summary.append(dict(mode=mode,measure=target,**summarize(srows,subset),**rank(groups,srows)))
write('by_group.csv',blocks)
write('summary.csv',summary)
