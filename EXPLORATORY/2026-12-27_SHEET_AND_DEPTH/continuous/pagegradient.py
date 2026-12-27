"""Does an inward page-by-page change predict its cross-half partner?
Run python pagegradient.py <path to sheet study>. Exploratory, same PR37 data.

For each half arrange pages from outer toward inner, using depth positions
d-.25 and d+.25 on a leaf d. D is the change of leaf means per depth
interval. W averages the within-leaf rates of change at the two depths.
Any noiseless quadratic vector profile in page position gives D=W because
the derivative is linear. This assumption is stricter than a profile that
varies only across leaves. Compare the first half with the second using
the precomputed page-vector inner products. DD, WD, DW, WW denote the
four cross-half products. Alignment averages WD and DW. Residual is
(D-W) on one half dotted with (D-W) on the other.

Every eligible depth pair gets one vote within its gathering. Average over
gatherings with equal weights. Low and high omit one gathering. Pairs
overlap. This is a description, not a historical randomisation test.
A systematic recto/verso contrast contributes to W with opposite signs on
the two halves. Thus even a negative WW need not imply a reverse gradient.
No claim of individual-page continuity follows.
"""
import csv, itertools, sys, hashlib
from statistics import mean
from pathlib import Path
from collections import defaultdict
path=Path(sys.argv[1])/'pair_scores.csv'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='1a73405128c6793541060487952bc2c58115069e8714158ba9a3b043381f9094'
blocks=defaultdict(lambda: defaultdict(dict))
for r in csv.DictReader(path.open()):
    i=int(r['left'].split('-')[1])
    j=int(r['right'].split('-')[1])
    # external-facing page, internal-facing page, in that order, from each half
    blocks[r['mode']][r['block']][i,j]=[[float(r['outside']),float(r['RR'])],[float(r['VV']),float(r['inside'])]]
def evaluate(M,i,j):
    h=j-i
    D=[-1/(2*h),-1/(2*h),1/(2*h),1/(2*h)]
    W=[-1,1,-1,1]
    def dot(a,b,m=M):
        return sum(x*y*m[(i,j)[k//2],(i,j)[l//2]][k%2][l%2] for k,x in enumerate(a) for l,y in enumerate(b))
    dd=dot(D,D)
    wd=dot(W,D)
    dw=dot(D,W)
    ww=dot(W,W)
    C=[a-b for a,b in zip(D,W)]
    assert abs(dot(C,C)-(dd-wd-dw+ww))<1e-10
    return dict(dd=dd,wd=wd,dw=dw,alignment=(wd+dw)/2,ww=ww,residual=dot(C,C))
for h in (1,2,3):
    xs=[h1+delta for h1 in (0,h) for delta in (-.25,.25)]
    for p,q in itertools.product(range(3),repeat=2):
        M={(i,j):[[(xs[2*(i//h)+k]**p)*(xs[2*(j//h)+l]**q) for l in range(2)] for k in range(2)] for i,j in itertools.product((0,h),repeat=2)}
        z=evaluate(M,0,h)
        assert max(z[k] for k in ('dd','wd','dw','ww'))-min(z[k] for k in ('dd','wd','dw','ww')) < 1e-9
        assert abs(z['residual'])<1e-9
rows=[]
for mode,ms in blocks.items():
    for block,m in ms.items():
        for i,j in sorted(m):
            if j>i: rows.append(dict(mode=mode,block=block,depth1=i,depth2=j,**evaluate(m,i,j)))
def writer(filename,rs):
    with Path(__file__).with_name(filename).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0])); w.writeheader();w.writerows(rs)
writer('page_pairs.csv',rows)
sums=[]
for mode in blocks:
    for tag,cond in [('all',lambda r:True),('Hand1',lambda r:r['block'].endswith('A1')),('Herbal',lambda r:r['block'][0]!='M'),('adjacent',lambda r:r['depth2']==r['depth1']+1),('skip',lambda r:r['depth2']>r['depth1']+1)]:
        gs=defaultdict(list)
        for r in rows:
            if r['mode']==mode and cond(r): gs[r['block'][0]].append(r)
        for key in ['dd','wd','dw','alignment','ww','residual']:
            vs=[mean(rr[key] for rr in rrset) for rrset in gs.values()]
            loo=[mean(vs[:i]+vs[i+1:]) for i in range(len(vs))]
            sums.append(dict(mode=mode,subset=tag,key=key,gatherings=len(vs),pairs=sum(map(len,gs.values())),positive=sum(x>0 for x in vs),average=mean(vs),low=min(loo),high=max(loo)))
writer('page_summary.csv',sums)
