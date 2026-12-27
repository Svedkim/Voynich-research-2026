"""Exact conditional counts for post hoc -ey/-dy to k- lead. Python 3.10+ and NumPy.
The two comparisons in the main table include all eligible -y endings as controls.
The direct comparison uses only -ey and -dy. No extrapolation across empty cells.
"""
import sys,csv,math
from collections import defaultdict, Counter
from pathlib import Path
from epi_review.rebuild import pairs,Pair,stratum
from priorword.previous import words,pairset
from math import comb
out=Path(__file__).resolve().parent
res=[]
def score(T,label,key,length,grouped=False):
    grp=defaultdict(list)
    for r in T:
        if r.a[-1]!='y':continue
        if grouped and r.a[-2:] not in [('d','y'),('e','y')]:continue
        grp[stratum(r)+(len(r.a) if length else None,)].append(r)
    for pen in ('d','e'):
        dist={0:1.};obs=0;n_total=0;inform=0;g=set();fixed=0
        for G in grp.values():
            n=len(G);k=sum(t.b[0]=='k' for t in G)
            A=[r for r in G if r.a[-2:]==(pen,'y')];m=len(A);n_total+=m
            o=sum(t.b[0]=='k' for t in A);obs+=o
            if m in (0,n) or k in (0,n):
                fixed+=o;continue
            inform+=m;g.add(G[0].sheet)
            new=defaultdict(float)
            for i in range(max(0,m+k-n),min(k,m)+1):
                p=comb(k,i)*comb(n-k,m-i)/comb(n,m)
                for j,t in dist.items():new[i+j]+=p*t
            dist=new
        null=sum(i*p for i,p in dist.items())+fixed
        assert abs(sum(dist.values())-1)<1e-10
        res.append(dict(reading=label,subset=key,match_length=int(length),contrast='head_to_head' if grouped else 'all_y',tail=pen+'y',preceding=n_total,next_k=obs,expected=null,difference=obs-null,movable_preceding=inform,informative_sheets=len(g),fixed_hits=fixed,lower=sum(p for i,p in dist.items() if i+fixed<=obs),upper=sum(p for i,p in dist.items() if i+fixed>=obs)))
def explore(T,label):
    counts=Counter(t.a for t in T)+Counter(t.b for t in T)
    skip=set(t for t,_ in counts.most_common(30))
    for key,L in [('all',T),('no30',[r for r in T if r.a not in skip and r.b not in skip]),('common11',[r for r in T if r.sheet in 'A2 A3 B1 B2 B3 C1 C2 C3 D3 E3 G3'.split()])]+[('minus_'+q,[r for r in T if r.sheet[0]!=q]) for q in sorted(set(t.sheet[0] for t in T))]:
        for length in [False,True]:
            for grouped in (False,True):score(L,label,key,length,grouped)
explore(pairs(sys.argv[1]),'Phase825_ZL')
for source in ['ZL3b-n','IT2a-n']:
    for mode in ['raw','interior']:
        T=[Pair(s,p,o,z,a,b,False) for s,p,ln,z,o,a,b in pairset(words(source),mode)]
        explore(T,mode+'_'+source)
with (out/'tails.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(res[0]),lineterminator='\n');w.writeheader()
    for r in res:w.writerow({k:round(x,10) if isinstance(x,float) else x for k,x in r.items()})
