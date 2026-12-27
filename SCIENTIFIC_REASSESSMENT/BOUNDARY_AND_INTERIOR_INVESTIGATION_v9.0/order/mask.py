"""Audit the observed grid using integer products. Run after order.py, same arguments."""
import csv,hashlib,sys,json
import numpy as np
from itertools import pairwise,product
from pathlib import Path
from math import prod

src=Path(sys.argv[1])
dest=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent
path,=src.glob('01-*.jsonl')
assert hashlib.sha256(path.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
data={r['locus_id']:r for r in map(json.loads,path.read_text(encoding='utf-8-sig').splitlines())}
sheets=sorted({r['physical_bifolio'] for r in data.values()})
words=sorted({w for r in data.values() for w in r['tokens']})
idx={w:i for i,w in enumerate(words)}
left=np.array([[ord(c)-96 if c!='_' else 0 for c in w[::-1][:3].ljust(3,'_')] for w in words])
right=np.array([[ord(c)-96 if c!='_' else 0 for c in w[:3].ljust(3,'_')] for w in words])
def code(a,b):
    return np.arange(9)*27*27+27*np.repeat(left[a],3,axis=1)+np.tile(right[b],(1,3))
edges=[]
for r in data.values():
    blocked={b['token_index_after_boundary'] for b in r['drawing_boundaries']}
    for i,(x,y) in enumerate(pairwise(r['tokens']),1):
        if i not in blocked:
            edges.append([sheets.index(r['physical_bifolio']),idx[x],idx[y],int(r['quire_code']=='T')])
S,A,B,Q=np.array(edges).T
features=code(A,B)
def table(ok):
    return np.bincount(features[ok].ravel(),minlength=9*27*27)
cache={}
out=[]
with (dest/'Exchanges.csv').open() as f:
    for z in csv.DictReader(f):
        if z['train']!='all':continue
        s=sheets.index(z['sheet'])
        q=int(z['Q20'])
        x,y=idx[z['x']],idx[z['y']]
        i,j=int(z['i'])-1,int(z['j'])-1
        t=np.array([idx[w] for w in data[z['locus']]['tokens']])
        assert (t[i],t[j])==(x,y)
        cuts=np.array(sorted({i-1,i,j-1,j}))
        def choice(t):return code(t[cuts],t[cuts+1]).ravel()
        obs=choice(t)
        t[i],t[j]=y,x
        alt=choice(t)
        def sign(C):
            p=prod(map(int,1+C[obs]))
            v=prod(map(int,1+C[alt]))
            return (p>v)-(p<v)
        if s not in cache:cache[s]=table(S!=s),table((S!=s)&(Q!=q))
        full,cross=cache[s]
        assert sign(full)==int(z['grid'])
        remove=(S!=s)&((A==x)|(A==y)|(B==x)|(B==y))
        masked=full-table(remove)
        assert (masked>=0).all()
        if z['unseen']=='2':assert not remove.any()
        out.append(dict(sheet=z['sheet'],locus=z['locus'],i=i+1,j=j+1,Q20=q,grid=sign(full),
                        removed=remove.sum(),masked=sign(masked),cross_region=sign(cross)))
with (dest/'Mask.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
    w.writeheader()
    w.writerows(out)
for sel in [None,1,0]:
    results=[r for r in out if sel is None or r['Q20']==sel]
    for rule in ['grid','masked','cross_region']:
        v=[r[rule] for r in results]
        print(sel,rule,v.count(1),v.count(0),v.count(-1),round(50+50*sum(v)/len(v),4))
# Paired descriptive uncertainty on the same physical-sheet resamples.
groups=[]
with (dest/'Exchanges.csv').open() as f:
    original=[z for z in csv.DictReader(f) if z['train']=='all']
assert all((a['sheet'],a['locus'])==(b['sheet'],b['locus']) for a,b in zip(original,out,strict=True))
for region,q in [('all',None),('Q20',1),('outside',0)]:
    values=[{**a,**b} for a,b in zip(original,out) if q is None or b['Q20']==q]
    ss=sorted({r['sheet'] for r in values})
    counts=np.array([sum(z['sheet']==s for z in values) for s in ss])
    rng=np.random.default_rng(821)
    wt=rng.multinomial(len(ss),np.ones(len(ss))/len(ss),size=9999)
    def boot(d):
        sums=np.array([sum(x for x,z in zip(d,values) if z['sheet']==s) for s in ss])
        return 50*(wt@sums)/(wt@counts)
    base=np.array([int(z['grid']) for z in values])
    for rule in ['grid','masked','cross_region','whole','similar']:
        d=np.array([int(z[rule]) for z in values])
        lo,hi=np.quantile(50+boot(d),[.025,.975])
        dl,dh=np.quantile(boot(base-d),[.025,.975])
        groups.append(dict(test=region,rule=rule,N=len(values),wins=(d>0).sum(),ties=(d==0).sum(),losses=(d<0).sum(),
                           pct=round(50+50*d.mean(),4),boot_lo=round(lo,4),boot_hi=round(hi,4),
                           changed_from_grid=(base!=d).sum(),grid_minus_rule_pp=round(50*(base-d).mean(),4),
                           diff_boot_lo=round(dl,4),diff_boot_hi=round(dh,4)))
with (dest/'Paired.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=groups[0],lineterminator='\n')
    w.writeheader()
    w.writerows(groups)
