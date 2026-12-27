"""Exact attribution of the Grey Mass exchange score. Python 3.10+, stdlib.
Usage: python joins.py /path/to/01-Step4A.jsonl [output_directory]
"""
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from pathlib import Path
from math import comb, prod
from hashlib import sha256
import csv, json, sys

src=Path(sys.argv[1])
dest=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent
dest.mkdir(parents=True,exist_ok=True)
assert sha256(src.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
def write(name,rows):
    with (dest/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def sign(a,b):return int(a>b)-int(a<b)
def pct(z,n):return round(50+50*z/n,4) if n else ''
def edge(x,y):return x[-1]+y[0]
tables=defaultdict(Counter)
trials=[]
for r in map(json.loads,src.read_text().splitlines()):
    sec='Q20' if r['quire_code']=='T' else r['illustration_code']
    sh=r['physical_bifolio']
    cuts=[0]+sorted(b['token_index_after_boundary'] for b in r['drawing_boundaries'])+[r['token_count']]
    assert sec!='Q20' or len(cuts)==2
    for start,stop in pairwise(cuts):
        t=r['tokens'][start:stop]
        for x,y in pairwise(t):
            for key in ('all',sh,sec if sec=='Q20' else 'rest'):
                tables[key][edge(x,y)]+=1
        for i,j in combinations(range(1,len(t)-1),2):
            if t[i]==t[j] or len(t[i])!=len(t[j]):continue
            alt=t.copy()
            alt[i],alt[j]=t[j],t[i]
            D=Counter()
            for k in {i-1,i,j-1,j}:
                D[edge(t[k],t[k+1])]+=1
                D[edge(alt[k],alt[k+1])]-=1
            trials.append((sec,sh,r['locus_id'],i+start+1,j+start+1,tuple(sorted((c,d) for c,d in D.items() if d))))
assert len(trials)==11979
class Model:
    def __init__(self,tab,gauge):
        self.tab=tab
        self.left,self.right=Counter(),Counter()
        self.n=sum(tab.values())
        self.gauge=gauge
        for (a,b),v in tab.items():
            self.left[a]+=v
            self.right[b]+=v
    def ratio(self,key):
        a,b=key
        m=26 if self.gauge=='primary' else 1
        return (self.tab[key]+1)*(self.n+m*m),(self.left[a]+m)*(self.right[b]+m)
    def pairs(self,D):
        for c,d in D:
            x,y=self.ratio(c)
            if d<0:x,y=y,x
            yield x**abs(d),y**abs(d)
def score(pairs):
    a=b=1
    for x,y in pairs:a*=x;b*=y
    return sign(a,b)
# Shapley weights for k <= 8 are multiples of 1/840.
def decompose(pairs):
    masks=[(1,1)]
    for x,y in pairs:
        masks+=[(a*x,b*y) for a,b in masks]
    z=[sign(a,b) for a,b in masks]
    k=len(pairs)
    weights=[840//(k*comb(k-1,s)) for s in range(k)]
    parts=[]
    for i in range(k):
        bit=1<<i
        phi=sum((z[m+bit]-v)*weights[m.bit_count()] for m,v in enumerate(z) if not m&bit)
        parts.append((phi,z[-1]-z[-1-bit],z[bit]))
    assert sum(x[0] for x in parts)==840*z[-1]
    return z[-1],parts
stats=defaultdict(lambda:defaultdict(Counter))
totals=defaultdict(Counter)
models={}
def model(mode,sec,sh):
    train,omit=('all',sh) if mode=='map' else (('Q20',sh) if mode in ('Q20','sensitivity') else ('rest' if sec=='Q20' else 'Q20',None))
    gauge='secondary' if mode=='sensitivity' else 'primary'
    key=train,omit,gauge
    if key not in models:models[key]=Model(tables[train]-tables[omit],gauge)
    return models[key]
def units(mode,sec,sh):
    if mode in ('Q20','sensitivity'):return ['Q20',sh]
    if mode=='map':return ['all',sec]
    return [sec,'rest'] if sec!='Q20' else [sec]
qlog=[]
for sec,sh,locus,i,j,D in trials:
    for mode in (['Q20','sensitivity'] if sec=='Q20' else [])+['map','transfer']:
        M=model(mode,sec,sh)
        pairs=list(M.pairs(D))
        z,parts=decompose(pairs)
        assert z==score(((M.tab[c]+1)**max(d,0),(M.tab[c]+1)**max(-d,0)) for c,d in D)
        if mode=='Q20':
            qlog.append(dict(sheet=sh,locus=locus,i=i,j=j,sign=z,net_joins=' '.join(f'{c}:{d}' for c,d in D),credits_x840=' '.join(f'{c}:{p[0]}' for (c,d),p in zip(D,parts))))
        for unit in units(mode,sec,sh):
            totals[mode,unit][z]+=1
            S=stats[mode,unit]
            for (c,d),(v,drop,alone) in zip(D,parts):
                t=S[c]
                t['obs' if d>0 else 'alt']+=1
                t['phi']+=v
                t['drop']+=drop
                t['alone']+=alone
                t['changed']+=int(drop!=0)
                t['fav']+=int(M.ratio(c)[0]>M.ratio(c)[1])
                t['opp']+=int(M.ratio(c)[0]<M.ratio(c)[1])
assert totals['Q20','Q20']==Counter({1:3015,0:1016,-1:870})
assert totals['map','all']==Counter({1:7024,0:2660,-1:2295})
write('ExchangeLedger',qlog)
def exposure(t):return t['obs']+t['alt']
def rank(S,fun):return sorted(S,key=lambda c:(-fun(S[c]),c))
summary=[]
cells=[]
for (mode,unit),S in stats.items():
    T=totals[mode,unit]
    n=sum(T.values())
    net=T[1]-T[-1]
    assert sum(t['phi'] for t in S.values())==840*net
    summary.append(dict(mode=mode,unit=unit,swaps=n,wins=T[1],ties=T[0],losses=T[-1],pct=pct(net,n),active_cells=len(S)))
    for idx,c in enumerate(rank(S,lambda t:t['phi']),1):
        t=S[c]
        m=exposure(t)
        v=t['phi']/840
        cells.append(dict(mode=mode,unit=unit,rank=idx,end=c[0],start=c[1],obs=t['obs'],alt=t['alt'],exposure=m,
            favored=t['fav'],disfavored=t['opp'],credit_x840=t['phi'],net_credit=round(v,5),
            pp=round(v*50/n,5),pp_exposed=round(v*50/m,5),alone_pct_exposed=pct(t['alone'],m),
            changes_if_removed=t['changed'],drop_pp=round(50*t['drop']/n,5)))
write('Cells',cells)
write('Totals',summary)
S=stats['Q20','Q20']
checks=defaultdict(Counter)
for ranking,ordering in [('credit',rank(S,lambda t:t['phi'])),('exposure',rank(S,exposure))]:
    for k in (1,5,10,20):
        keep=set(ordering[:k])
        for sec,sh,locus,i,j,D in trials:
            for mode in (['Q20','transfer'] if sec=='Q20' else ['transfer']):
                pairs=list(model(mode,sec,sh).pairs(D))
                yes=[p for (c,d),p in zip(D,pairs) if c in keep]
                no=[p for (c,d),p in zip(D,pairs) if c not in keep]
                for unit in units(mode,sec,sh):
                    t=checks[ranking,k,' '.join(ordering[:k]),mode,unit]
                    t['n']+=1
                    t['only']+=score(yes)
                    t['only_ties']+=int(score(yes)==0)
                    t['without']+=score(no)
                    t['without_ties']+=int(score(no)==0)
                    if not yes:
                        t['untouched']+=1
                        t['residual']+=score(no)
rows=[]
for (ranking,k,keys,mode,unit),t in checks.items():
    n=t['n']
    phi=sum(stats[mode,unit].get(c,Counter())['phi'] for c in keys.split())/840
    rows.append(dict(rank_by=ranking,k=k,joins=keys,mode=mode,unit=unit,n=n,pp_credit=round(phi*50/n,5),
        only_pct=pct(t['only'],n),only_ties=t['only_ties'],without_pct=pct(t['without'],n),without_ties=t['without_ties'],
        untouched_n=t['untouched'],untouched_pct=pct(t['residual'],t['untouched'])))
write('Concentration',rows)

# Exploratory checks after the primary accounting. Select joins without
# seeing any trial, token or count from the outer test bifolio.
q=[t for t in trials if t[0]=='Q20']
nested=[]
for outer in sorted(set(t[1] for t in q)):
    inner={sh:Model(tables['Q20']-tables[outer]-tables[sh],'primary') for sh in set(t[1] for t in q) if sh!=outer}
    local=defaultdict(Counter)
    for _,sh,_,_,_,D in q:
        if sh==outer:continue
        _,allocation=decompose(list(inner[sh].pairs(D)))
        for (c,d),part in zip(D,allocation):
            local[c]['phi']+=part[0]
            local[c]['exposure']+=1
    outerM=model('Q20','Q20',outer)
    for ranking in ('phi','exposure'):
        order=rank(local,lambda t:t[ranking])
        for k in (1,5,10,20):
            keep=set(order[:k])
            scored=Counter()
            for _,sh,_,_,_,D in q:
                if sh==outer:
                    scored[score(outerM.pairs([(c,d) for c,d in D if c in keep]))]+=1
            n=sum(scored.values())
            nested.append(dict(sheet=outer,rank_by=ranking,k=k,joins=' '.join(order[:k]),n=n,wins=scored[1],ties=scored[0],losses=scored[-1],pct=pct(scored[1]-scored[-1],n)))
for ranking in ('phi','exposure'):
    for k in (1,5,10,20):
        sub=[r for r in nested if r['rank_by']==ranking and r['k']==k]
        n,w,t,l=(sum(r[key] for r in sub) for key in ('n','wins','ties','losses'))
        assert n==4901
        nested.append(dict(sheet='all',rank_by=ranking,k=k,joins='',n=n,wins=w,ties=t,losses=l,pct=pct(w-l,n)))
write('Nested',nested)

# Simple four-cell contrasts. Count the pairing actually written and
# frozen-model success, with no dependence on the neutral reference.
rect=defaultdict(Counter)
lines=defaultdict(set)
for sec,sh,locus,i,j,D in trials:
    if len(D)!=4:continue
    a,b,c,d=[pair for pair,m in D]
    assert a[0]==b[0] and c[0]==d[0] and a[1]==c[1] and b[1]==d[1]
    diagonal=D[0][1]>0
    m=model('Q20' if sec=='Q20' else 'transfer',sec,sh)
    z=score(m.pairs(D))
    for unit in (['Q20'] if sec=='Q20' else ['rest',sec]):
        key=(unit,a+' '+d,b+' '+c)
        rect[key][int(z)]+=1
        rect[key]['diag']+=int(diagonal)
        lines[key].add(locus)
out=[]
for key,t in rect.items():
    unit,diag,other=key
    n=t[1]+t[0]+t[-1]
    out.append(dict(unit=unit,pairing1=diag,pairing2=other,lines=len(lines[key]),n=n,recorded1=t['diag'],recorded2=n-t['diag'],wins=t[1],ties=t[0],losses=t[-1],pct=pct(t[1]-t[-1],n)))
write('Contrasts',sorted(out,key=lambda r:(r['unit'],-r['n'],r['pairing1'])))
