"""Separate check on the matched / unmatched word arithmetic. Reuse the parsed pages,
then count pairs indexed by their sign pair AND spelling. Compute different-spelling
matches directly, from individual counters, rather than subtracting two ratios.
Arguments are the corpus pack and the Study 180 RESULTAT.json file."""
import sys,math,csv,json
from pathlib import Path
from itertools import product
from collections import Counter,defaultdict
base=Path(__file__).resolve().parent
from hand1 import read
f=json.loads(Path(sys.argv[2]).read_text())
rows=list(csv.DictReader((base/'decomposition.csv').open()))
for name in ('ZL3b-n','IT2a-n'):
    P,S=read(name)
    assert len(P)==95
    totals=Counter();bytype=defaultdict(Counter);byrole=defaultdict(Counter)
    page_mass=defaultdict(Counter);leaf=defaultdict(list)
    for p,lines in P.items():
        if p[-1] in 'rv' and p[1:-1].isdigit():leaf[int(p[1:-1])].append(p)
        for j,(first,words) in enumerate(lines):
            pos=0 if first else 2 if j==len(lines)-1 or lines[j+1][0] else 1
            for w in words:
                for pair in zip(('^',)+w,w+('$',)):
                    totals[pair]+=1
                    bytype[p][pair,w]+=1;byrole[p,pos][pair,w]+=1;page_mass[p][pos]+=1
    def hit(a,b):
        mass=Counter()
        for (pair,w),n in b.items():mass[pair]+=n
        same=diff=0.
        for (pair,w),n in a.items():
            unit=n/math.sqrt(totals[pair])
            same+=unit*b[pair,w];diff+=unit*(mass[pair]-b[pair,w])
        return same,diff
    from functools import cache
    @cache
    def ref(ss,pos):
        c=Counter()
        for p in P:
            if S[p] not in ss:c.update(byrole[p,pos])
        return c
    def both(p,q):
        u,v=hit(bytype[p],bytype[q]);x=y=0
        for k,n in page_mass[q].items():
            c=ref(frozenset([S[p],S[q]]),k);i,j=hit(bytype[p],c);x+=n*i/sum(c.values());y+=n*j/sum(c.values())
        return u,v,x,y,sum(page_mass[q].values())
    a=[[0.]*4 for _ in range(3)]
    key={i:S[z[0]] for i,z in leaf.items()}
    nn=0
    for i,s in key.items():
        others=[j for j,t in key.items() if t==s and j!=i]
        ns=[j for j,t in key.items() if s[0]==t[0] and abs(i-j)==1 and t!=s]
        if not others or not ns or abs(i-others[0])==1:continue
        nn+=1
        vals=[]
        for group in [others,ns,[i]]:
            vals.append(list(map(sum,zip(*(both(p,q) for j in group for p,q in product(leaf[i],leaf[j]) if p!=q)))))
        h=1/(1/vals[0][-1]+1/vals[1][-1])
        for ix,v in enumerate(vals):
            if not v:continue
            for k in range(4):a[ix][k]+=v[k]/v[-1]*h
    assert nn==24
    ratios=[(s+d)/(e+f) for s,d,e,f in a];x,y,z=ratios
    r=x/y;contrast=x-1-.5*(z-1)
    truth=f[name[:2]]['scribe 1']
    for k,v in zip(['autre moitié','voisins','autre face','rapport','pli'],[x,y,z,r,contrast]):
        assert round(v,4)==truth[k][0]
    refrow=next(x for x in rows if x['source']==name and x['sample']=='published' and not x['omit'])
    (s,d,e,l),(u,j,m,n)=a[:2]
    check={'different_only_R':d/l/(j/n),'same_only_R':s/e/(u/m),'other_component':((d-l)/(e+l)-(j-n)/(m+n))/y,'R':r}
    for k,v in check.items():assert abs(v-float(refrow[k]))<1e-9
    print(name,'matched 5 published points and independent decomposition',check)
