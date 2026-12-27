"""Exchange scores and conditional controls. Python 3.12, standard library."""
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from math import prod
from fractions import Fraction
from random import Random
from pathlib import Path
from hashlib import sha256
from statistics import mean
import json, sys, csv

source, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(exist_ok=True, parents=True)
assert sha256(source.read_bytes()).hexdigest() == '336df8d196b2368644fed3ad1517ddc18527975fd7387e6275ca964ba4816b7e'
def save(name, data):
    with (out/(name+'.csv')).open('w', newline='', encoding='utf8') as fp:
        w = csv.DictWriter(fp, fieldnames=list(data[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(data)

def sign(x):
    return int(x > 1) - int(x < 1)

def family(c):
    return c[0]=='y' or c[1]=='q'

def edges(t):
    return [x[-1]+y[0] for x,y in pairwise(t)]

# Each coded group records only its length, two edge signs and a local
# equality tag. Tuples use the same edge indexing as the original strings.
def read():
    import re
    for raw in source.read_text().splitlines():
        sh,sec,line,start,codes=json.loads(raw)
        assert not sh.startswith('T-') and sh!='M-1'
        words=[]
        for code in codes:
            n,first,last,tag=re.fullmatch(r'([0-9]+)([a-z])([a-z])([0-9]+)',code).groups()
            words.append((first,int(n),tag,last))
        yield sh,sec,line,start,words

data=list(read())
counts=defaultdict(Counter)
for sh,section,line,start,t in data:
    counts[sh].update(edges(t))
sheets=sorted(counts)
total=sum(counts.values(),Counter())
print('Lines, sheets, joins:',len(set(x[2] for x in data)),len(sheets),sum(total.values()))
models={}
folds=[]
for sh in sheets:
    tab=total-counts[sh]
    a=tab['yq']+1
    y=sum(v for c,v in tab.items() if c[0]=='y')+26
    q=sum(v for c,v in tab.items() if c[1]=='q')+26
    n=sum(tab.values())+676
    b,c,d=y-a,q-a,n-y-q+a
    odds=Fraction(a*d,b*c)
    lift=Fraction(a*n,y*q)
    assert odds>lift>1
    models[sh]=tab,odds,lift
    folds.append(dict(sheet=sh,training_joins=n-676,y_q=a,y_other=b,other_q=c,other_other=d,
                      odds=float(odds),lift=float(lift)))
save('training',folds)
ledger=[]
for sh,sec,line,start,t in data:
    tab,odds,lift=models[sh]
    e=edges(t)
    for i,j in combinations(range(1,len(t)-1),2):
        if t[i][1]!=t[j][1] or t[i]==t[j]: continue
        v=t.copy()
        v[i],v[j]=v[j],v[i]
        h=edges(v)
        keys=sorted({i-1,i,j-1,j})
        x,z=[tuple(arr[k] for k in keys) for arr in (e,h)]
        F=Fraction(prod(tab[c]+1 for c in x),prod(tab[c]+1 for c in z))
        dy=x.count('yq')-z.count('yq')
        binary=odds**dy
        delete=lift**dy
        assert sign(binary)==sign(binary/delete)
        stable=Counter(filter(family,x))==Counter(filter(family,z))
        strict=not any(map(family,x+z))
        assert not strict or stable
        assert not stable or not dy
        ledger.append(dict(sheet=sh,section=sec,locus=line,i=i+start+1,j=j+start+1,
                           delta=dy,stable=int(stable),strict=int(strict),invariant=int(sorted(x)==sorted(z)),
                           full=sign(F),binary=sign(binary),one_cell_off=sign(F/delete),
                           binary_cell_off=sign(binary/delete),residual=sign(F/binary),
                           numerator=F.numerator,denominator=F.denominator))
save('exchanges',ledger)
def pick(r):
    return ['all']+(['changed'] if r['delta'] else ['unchanged'])+(['stable'] if r['stable'] else [])+(['strict'] if r['strict'] else [])
groups=defaultdict(list)
for r in ledger:
    for subset in pick(r):
        for scale,unit in [('pooled','all'),('sheet',r['sheet']),('section',r['section'])]:
            groups[subset,scale,unit].append(r)
summary=[]
for (subset,scale,unit),rows in sorted(groups.items()):
    for rule in ['full','binary','one_cell_off','binary_cell_off','residual']:
        w,t,l=[sum(r[rule]==x for r in rows) for x in [1,0,-1]]
        summary.append(dict(subset=subset,scale=scale,unit=unit,rule=rule,n=len(rows),
                            lines=len(set(r['locus'] for r in rows)),sheets=len(set(r['sheet'] for r in rows)),
                            wins=w,ties=t,losses=l,invariant=sum(r['invariant'] for r in rows),
                            pct=round(50+50*(w-l)/len(rows),5)))
save('scores',summary)
for r in summary:
    if r['scale']=='pooled' or (r['subset']=='strict' and r['scale']=='section' and r['rule']=='full'):
        print(*r.values())
# Conditional discrimination. Orient each decision toward more yq, then ask
# whether the full score separates cases in which more yq actually wins.
def auc(rows):
    bins=defaultdict(Counter)
    for r in rows:
        value=Fraction(r['numerator'],r['denominator'])
        bins[value if r['delta']>0 else 1/value][r['delta']>0]+=1
    better=ties=pos=neg=0
    for key in sorted(bins):
        p,m=bins[key][True],bins[key][False]
        better+=p*neg
        ties+=p*m
        pos+=p
        neg+=m
    return pos,neg,better,ties,pos*neg

comparison=[]
for mag in sorted({abs(r['delta']) for r in ledger if r['delta']}):
    exposed=[r for r in ledger if abs(r['delta'])==mag]
    print('delta size',mag,'binary vs full',Counter((r['binary'],r['full']) for r in exposed),
          'binary vs residual',Counter((r['binary'],r['residual']) for r in exposed))
    for scope in ('sheet','section'):
        for unit in sorted({r[scope] for r in exposed}):
            rows=[r for r in exposed if r[scope]==unit]
            p,m,better,ties,n=auc(rows)
            comparison.append(dict(magnitude=mag,scope=scope,unit=unit,positive=p,negative=m,
                                   concordant=better,tied=ties,pairs=n,auc=(better+ties/2)/n if n else ''))
save('conditional',comparison)
for scope in ('sheet','section'):
    z=[r for r in comparison if r['scope']==scope and r['pairs']]
    print(scope,len(z),sum(r['auc']>.5 for r in z),mean(r['auc'] for r in z),
          sum(r['concordant']+r['tied']/2 for r in z)/sum(r['pairs'] for r in z))
for subset in ['changed','strict','stable']:
    z=[r for r in summary if r['subset']==subset and r['scale']=='sheet' and r['rule']=='full']
    print(subset,'sheets',len(z),'above,at,below',Counter(sign(r['pct']/50) for r in z),mean(r['pct'] for r in z))

# Strict null. Move only equal-length groups with no incident y-ending or
# q-initial join. Positions remain eligible on every permutation. Refit.
movable=[]
base={sh:tab.copy() for sh,tab in counts.items()}
for sh,sec,line,start,t in data:
    e=edges(t)
    pool=defaultdict(list)
    for i in range(1,len(t)-1):
        if not family(e[i-1]) and not family(e[i]):
            pool[t[i][1]].append(i)
    blocks=[ii for ii in pool.values() if len({t[k] for k in ii})>1]
    if not blocks: continue
    locs=sorted({k for ii in blocks for i in ii for k in (i-1,i)})
    assert all(not family(e[k]) for k in locs)
    base[sh].subtract(e[k] for k in locs)
    movable.append((sh,t,blocks,locs))
base_total=sum(base.values(),Counter())
rand=Random(26122026)
def simulate(shuffle):
    changes=defaultdict(Counter)
    trials=[]
    for sh,orig,blocks,locs in movable:
        t=orig.copy()
        if shuffle:
            for ii in blocks:
                vals=[orig[i] for i in ii]
                rand.shuffle(vals)
                for i,w in zip(ii,vals): t[i]=w
        cells=edges(t)
        for k in locs:
            assert not family(cells[k])
            changes[sh][cells[k]]+=1
        for ii in blocks:
            for i,j in combinations(ii,2):
                if t[i]==t[j]: continue
                keys={i-1,i,j-1,j}
                x=[cells[k] for k in keys]
                t[i],t[j]=t[j],t[i]
                z=[t[k][-1]+t[k+1][0] for k in keys]
                t[i],t[j]=t[j],t[i]
                trials.append((sh,x,z))
    pooled=base_total.copy()
    for extra in changes.values(): pooled.update(extra)
    assert all(total[c]==pooled[c] for c in total if family(c))
    assert sum(pooled.values())==sum(total.values()) and len(trials)==909
    w=tie=0
    for sh,x,z in trials:
        train=lambda c: pooled[c]-base[sh][c]-changes[sh][c]+1
        left=prod(map(train,x))
        right=prod(map(train,z))
        w+=left>right
        tie+=left==right
    return w,tie,len(trials)-w-tie

assert simulate(False)==(475,212,222)
draws=[]
for i in range(999):
    w,t,l=simulate(True)
    draws.append(dict(draw=i+1,wins=w,ties=t,losses=l,pct=round(100*(w+t/2)/909,6)))
save('shuffles',draws)
a=sorted(r['pct'] for r in draws)
print('Strict controls, mean, min, ranks 25/975, max:',mean(a),a[0],a[24],a[974],a[-1])

# Second diagnostic. Preserve the exact flags and therefore every binary
# score. Reassign only whole groups. Count the gain on the same 1,491 swaps.
flagged=[]
for sh,sec,line,start,t in data:
    block=defaultdict(list)
    for i in range(1,len(t)-1):
        block[t[i][1],t[i][-1]=='y',t[i][0]=='q'].append(i)
    blocks=[ii for ii in block.values() if len({t[k] for k in ii})>1]
    tests=[]
    e=edges(t)
    for i,j in combinations(range(1,len(t)-1),2):
        if t[i][1]!=t[j][1]:continue
        keys=sorted({i-1,i,j-1,j})
        v=t.copy()
        v[i],v[j]=v[j],v[i]
        dy=sum((e[k]=='yq')-(v[k][-1]+v[k+1][0]=='yq') for k in keys)
        if dy:tests.append((i,j,keys,dy))
    flagged.append((sh,t,blocks,tests))

rng=Random(26122027)
def binary_control(shuffle):
    bysheet=defaultdict(Counter)
    trials=[]
    for sh,orig,blocks,tests in flagged:
        t=orig.copy()
        if shuffle:
            for ii in blocks:
                vals=[orig[i] for i in ii]
                rng.shuffle(vals)
                for i,v in zip(ii,vals):t[i]=v
        cells=edges(t)
        bysheet[sh].update(cells)
        for i,j,keys,dy in tests:
            x=[cells[k] for k in keys]
            t[i],t[j]=t[j],t[i]
            z=[t[k][-1]+t[k+1][0] for k in keys]
            t[i],t[j]=t[j],t[i]
            assert x.count('yq')-z.count('yq')==dy
            trials.append((sh,x,z,dy))
    pooled=Counter()
    for sh,tab in bysheet.items():
        assert tab['yq']==counts[sh]['yq']
        pooled.update(tab)
    assert len(trials)==1491
    rescued=harmed=0
    for sh,x,z,dy in trials:
        train=lambda c: pooled[c]-bysheet[sh][c]+1
        a=prod(map(train,x))
        b=prod(map(train,z))
        if dy>0:harmed+=(a<b)+0.5*(a==b)
        else:rescued+=(a>b)+0.5*(a==b)
    return rescued,harmed

assert binary_control(False)==(52,18)
flag_runs=[]
for i in range(999):
    plus,minus=binary_control(True)
    flag_runs.append(dict(draw=i+1,rescued=plus,harmed=minus,net=plus-minus))
save('flags',flag_runs)
a=sorted(r['net'] for r in flag_runs)
print('Flag controls, mean, min, ranks 25/975, max, >=34:',mean(a),a[0],a[24],a[974],a[-1],sum(x>=34 for x in a))
