"""Reconstruct Epilectrik Phase 825's manuscript statistic and diagnostic variants.
Use Python 3.10+, NumPy 2.3.5. Input is ZL3b-n.txt or the project corpus pack.
No generator, external software, remote fetch or text output. See README for attribution.
"""
from pathlib import Path
import re, sys, hashlib, csv
from collections import Counter, defaultdict, namedtuple
from statistics import mean
from math import log2
import numpy as np

Pair = namedtuple("Pair","sheet page start zone a b fit")
def zl(path):
    raw=Path(path).read_bytes()
    if b'===== BEGIN SOURCE: ZL3b-n.txt =====' in raw:
        raw=raw.split(b'===== BEGIN SOURCE: ZL3b-n.txt =====',1)[1].split(b'\n\n',1)[1][:411671]
    assert hashlib.sha256(raw).hexdigest()=='bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc'
    return raw.decode().splitlines()

def units(piece):
    # First form single atoms for unusual glyphs, then apply the Phase 823 segmentation.
    u=re.findall(r'\{[^}]*\}|@\d+;|[a-zA-Z]',piece)
    return tuple(re.findall(r'\{[^}]*\}|@\d+;|c[tkpf]h|[cs]h|i+[nrlm]|.', ''.join(u)))

def pairs(path,masked=True):
    sheets=defaultdict(lambda:defaultdict(list)); fields=None
    for line in zl(path):
        header=re.match(r'^<(f\w+)>\s*<!(.*)>',line)
        if header:
            fields=dict(re.findall(r'\$(\w)=(\w+)',header[2]))
            if tuple(fields.get(k) for k in 'LHI')!=('A','1','H'):fields=None
            continue
        if not fields:continue
        key=fields['Q']+fields['B']
        assert key[0]!='T' and key!='M1'
        entry=re.match(r'^<(f\w+)\.\d+\w*,(.)P.>\s*(.*)',line)
        if not entry:continue
        page,tag,text=entry.groups()
        start=tag in '@*' or '<%>' in text
        text=re.sub(r'<![^>]*>', '', text)
        text=re.sub(r'<[^>]*>', '|', text)
        text=re.sub(r'\[([^:\]]*):[^\]]*\]', r'\1', text)
        words=[];flags=[];boundary=set()
        for x in re.split(r'([.,|])',text):
            if not x:continue
            if x in ('.',',','|'):
                boundary.add(x)
            elif '?' in x or not (w:=units(x)):
                boundary.add('skip')
            else:
                flags.append(boundary=={'.'})
                words.append(w)
                boundary.clear()
        if words:sheets[key][page].append((start,words,flags))
    order=sorted(sheets)
    assert len(order)==24 and order[0]=='A1'
    out=[]
    for fit,ids in [(True,order[2::2]),(False,order[1::2])]:
        for s in ids:
            for page,lines in sheets[s].items():
                for start,ws,flags in lines:
                    for i in range(len(ws)-1):
                        if masked and not flags[i+1]:continue
                        zone=0 if not i else 2 if i==len(ws)-2 else 1
                        out.append(Pair(s,page,start,zone,ws[i],ws[i+1],fit))
    assert len(out)==(5487 if masked else 6482)
    return out

def code(xs):
    lookup={}
    return np.array([lookup.setdefault(v,len(lookup)) for v in xs],dtype=np.int64)
def stratum(r):
    return (r.page,r.start,r.zone,r.a[0],r.a[-1])
def triple_bits(T):
    # CMI as x log2 x contributions of counts. Every admissible permutation
    # preserves the three margins, so only the full table needs recalculation.
    def xlogx(t):
        return sum(v*log2(v) for v in Counter(t).values())
    return (xlogx((x.a[-1],x.a[-2] if len(x.a)>1 else None,x.b[0]) for x in T)
            -xlogx(x.a[-2:] for x in T)-xlogx((x.a[-1],x.b[0]) for x in T)
            +xlogx(x.a[-1] for x in T))/len(T)

def calc(T,seed,control='basic',K=1000):
    n=len(T)
    start=code(stratum(r) for r in T)
    pair=code(r.a[-2:] for r in T)
    nextunit=code(r.b[0] for r in T)
    length=np.array([len(r.a) for r in T])
    if control=='length':st=code(zip(start,length))
    else:st=start
    rng=np.random.default_rng([825100000,seed,10000000])
    stride=nextunit.max()+1
    def f(a):
        counts=np.bincount(a)
        return lut[counts].sum()/n
    lut=np.zeros(n+1)
    lut[1:]=np.arange(1,n+1)*np.log2(np.arange(1,n+1))
    base=pair*stride
    raw=f(base+nextunit)
    null=np.empty(K)
    order=np.argsort(st,kind='stable')
    for i in range(K):
        ix=np.argsort(st+rng.random(n))
        null[i]=f(base[order]+nextunit[ix])
    groups=defaultdict(list)
    for i,g in enumerate(st):groups[g].append(i)
    informative=sum(len(idx) for idx in groups.values() if len(set(pair[idx]))>1 and len(set(nextunit[idx]))>1)
    cmi=triple_bits(T)
    return dict(pairs=n,observed_bits=cmi,reference_bits=cmi+null.mean()-raw,excess_bits=raw-null.mean(),
                upper=(1+int((null>=raw-1e-12).sum()))/(K+1),singleton_slots=sum(len(v)==1 for v in groups.values()),
                exchangeable_slots_varying_both=informative)

def occupancy(T,draws=499,K=400):
    """Assign dummy length labels within each original group, preserving all subcell sizes.
    Descriptive diagnostic only. Reuse the same permutations in subcell order.
    Groups invariant under the original permutations have zero contribution by construction.
    """
    st=code(stratum(r) for r in T)
    x=code(r.a[-2:] for r in T); y=code(r.b[0] for r in T)
    gr=defaultdict(list)
    for i,s in enumerate(st):gr[s].append(i)
    good=[i for idx in gr.values() if len(set(x[idx]))>1 and len(set(y[idx]))>1 for i in idx]
    good=np.array(sorted(good,key=lambda i:(st[i],len(T[i].a))))
    st=st[good]; n=len(good)
    fine=code((g,len(T[i].a)) for i,g in zip(good,st))
    rng=np.random.default_rng(827991)
    mix=np.argsort(fine[None,:]+rng.random((K,n)), axis=1)
    assert (fine[mix]==fine[None,:]).all()
    base=x*(y.max()+1)
    fixed=np.bincount(base+y)-np.bincount(base[good]+y[good],minlength=max(base+y)+1)
    lut=np.zeros(len(T)+1)
    lut[1:]=np.arange(1,len(T)+1)*np.log2(np.arange(1,len(T)+1))
    truth=lut[np.bincount(base+y)].sum()
    changes=[]
    for k in range(draws+1):
        perm=good if not k else good[np.argsort(st+rng.random(n))]
        values=base[perm][None,:]+y[perm][mix]
        null=mean(lut[fixed+np.bincount(v,minlength=len(fixed))].sum() for v in values)
        changes.append((truth-null)/len(T))
    x0=changes[0];z=np.array(changes[1:])
    return dict(draws=draws,permutations=K,real_length=x0,dummy_mean=z.mean(),q025=np.quantile(z,.025),
                q975=np.quantile(z,.975),dummy_at_most_observed=int((z<=x0+1e-12).sum()))

def write(filename,rows):
    with Path(__file__).with_name(filename).open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:(round(float(v),10) if isinstance(v,(float,np.floating)) else v) for k,v in row.items()})

def run(path):
    T=pairs(path)
    freq=Counter(r.a for r in T)+Counter(r.b for r in T)
    top={t for t,n in freq.most_common(30)}
    shared=set('A2 A3 B1 B2 B3 C1 C2 C3 D3 E3 G3'.split())
    specs=[
      ('primary',1,T,.010368243094169588),
      ('x30',3,[r for r in T if r.a not in top and r.b not in top],.007887042963998003),
      ('len3',4,[r for r in T if len(r.a)>=3],.009972571145254933),
      ('all_boundaries',6,pairs(path,False),.013403326829615175),
      ('test',10,[r for r in T if not r.fit],.00943719438523738),
      ('fit',11,[r for r in T if r.fit],.010070623324629241),
      ('sheet_study_20',21,[r for r in T if r.sheet[0] in 'ABCDEFG' and r.sheet!='B4'],None),
      ('common_11',22,[r for r in T if r.sheet in shared],None),
      ('minus_common_11',23,[r for r in T if r.sheet not in shared],None)]
    rows=[]
    for name,seed,U,pub in specs:
        for control in ('basic','length'):
            z=calc(U,seed if control=='basic' else seed+100,control)
            if control=='basic' and pub is not None:
                assert abs(z['excess_bits']-pub)<1e-10,(name,z['excess_bits'],pub)
            rows.append(dict(sample=name,control=control,sheets=len(set(r.sheet for r in U)),**z))
    write('residual.csv',rows)
    write('occupancy.csv',[occupancy(T)])
    print('Six manuscript residuals match the source within 1e-10 bits.')

if __name__=='__main__':
    run(sys.argv[1])
