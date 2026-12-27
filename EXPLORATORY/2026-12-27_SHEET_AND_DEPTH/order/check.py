"""Cross-check the ordering ranks directly from page inventories, with 
whole-sheet pairwise swap losses and exhaustive enumeration. Exploratory 
addition: outside-minus-inside ordering rank and leave-one-group-out checks.
"""
import csv, hashlib, sys
from collections import defaultdict
from itertools import combinations, permutations, product
from statistics import mean
from pathlib import Path
from math import sqrt
root=Path(sys.argv[1])
out=Path(__file__).resolve().parent
f=root/'inventories.csv'
assert hashlib.sha256(f.read_bytes()).hexdigest()=='ab892bb5a30bc402f995c3cd11fff85b8dab2c670c2e3acd291d378209bcdccb'
data=defaultdict(lambda:defaultdict(dict))
with f.open() as h:
    for r in csv.DictReader(h):
        data[r['block']][int(r['sheet'][-1])][int(r['position'])]={int(x.split(':')[0]) for x in r['counts'].split()}
with (out/'summary.csv').open() as h:
    table={r['measure']:r for r in csv.DictReader(h) if r['subset']=='all' and r['mode'] in ('all','four')}
def scores(a,b):
    def cos(x,y):return len(x&y)/sqrt(len(x)*len(y))
    inside=cos(a[2],b[3])
    outside=cos(a[1],b[4])
    cross=(cos(a[1],b[3])+cos(a[2],b[4]))/2
    return dict(whole_leaves=len(a[1]&a[2]&b[3]&b[4]),inside=inside,outside=outside,cross=cross,
                overall=(inside+outside+2*cross)/4,outside_less_inside=outside-inside)
measures=tuple(scores(*[next(iter(next(iter(data.values())).values()))]*2))
rows=[]
for key in measures:
    arr={}
    gain={}
    for g,block in data.items():
        d=sorted(block)
        k=len(d)
        loss={}
        for i,j in combinations(d,2):
            loss[i,j]=sum(sign*scores(block[x],block[y])[key] for sign,x,y in [(1,i,i),(1,j,j),(-1,i,j),(-1,j,i)])
        gain[g]=mean(loss.values())/2
        arr[g]=[]
        for p in permutations(d) if k>2 else [d]:
            z={i:k*x-sum(p) for i,x in zip(d,p)}
            slope=-sum(z[i]*z[j]*w for (i,j),w in loss.items())/sum(x*x for x in z.values())
            arr[g].append(k*slope/(k-1))
    for left in ['none']+[g for g in data if len(data[g])>2]:
        sel=[g for g in data if g!=left]
        n=sum(len(data[g]) for g in sel)
        raw=sum(len(data[g])*gain[g] for g in sel)/n
        obs=sum(arr[g][0] for g in sel)/n
        dist=[sum(v)/n for v in product(*(arr[g] for g in sel))]
        ge=sum(x>=obs-1e-10 for x in dist)
        center=sum(sum(arr[g])/len(arr[g]) for g in sel)/n
        absolute=sum(abs(x-center)>=abs(obs-center)-1e-10 for x in dist)
        if left=='none' and key in table:
            r=table[key]
            assert abs(raw-float(r['gain']))<1e-9
            assert abs(obs-float(r['trend_component']))<1e-9
            assert ge==int(r['ge'])
        rows.append(dict(measure=key,omitted=left,n=n,gain=raw,trend_component=obs,
                             mean_component=mean(dist),ge=ge,orderings=len(dist),upper_fraction=ge/len(dist),abs_extreme=absolute,abs_fraction=absolute/len(dist)))
with (out/'check.csv').open('w',newline='') as h:
    w=csv.DictWriter(h,fieldnames=rows[0],lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
