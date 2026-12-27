"""python compare.py STEP4A.jsonl /path/to/2026-12-26_SHEET_COMPOSITION
Computed outputs contain no text. Use exact Step 4A strings, never match local numeric IDs across blocks.
"""
from pathlib import Path
from itertools import combinations, permutations, product
from collections import defaultdict
from statistics import mean
from math import sqrt,prod
from functools import cache
import sys,csv,json,hashlib
src,repo=map(Path,sys.argv[1:]); out=Path(__file__).resolve().parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
def read(name):
    with (repo/name).open(encoding='utf8') as f:return list(csv.DictReader(f))
def write(name,rows):
    with (out/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader()
        for row in rows:w.writerow({k:round(v,10) if type(v)==float else v for k,v in row.items()})
meta={x['sheet']:x for x in read('eligibility.csv') if x['decision']=='used'}
assert sorted(meta)==[q+'-'+i for q,ds in zip('ABCDEFGM',['234','123','1234','134','1234','24','134','345']) for i in ds]
B=defaultdict(list); fol={}; I=defaultdict(set); N=0
for s,m in meta.items():
    B[m['block']].append(int(s[-1]))
    for h in range(2):fol[int(m[['early','late'][h]])]=(s,h)
for r in map(json.loads,src.read_text(encoding='utf8').splitlines()):
    s=r['physical_bifolio']
    if s not in meta:continue
    p=r['page_id'];assert p in meta[s]['pages'].split()
    N+=len(r['tokens'])
    for mode,t in [('full',r['tokens']),('inner',r['tokens'][1:-1])]:I[mode,p].update(t)
assert N==10637 and len(I)==200
def cos(a,b):return len(a&b)/sqrt(len(a)*len(b)) if a and b else 0.
def bundle(s,h,mode):return [I[mode,p] for p in meta[s]['pages'].split()[2*h:2*h+2]]
@cache
def score(x,h,y,k,metric):
    mode='inner' if metric.startswith('inner') else 'full'
    (a,b),(c,d)=bundle(x,h,mode),bundle(y,k,mode)
    if metric.endswith('four'):return len(a&b&c&d)
    if metric=='repeated_cos':return cos(a&b,c&d)
    if metric=='role':return (cos(a,d)+cos(b,c)-cos(a,c)-cos(b,d))/2
    if metric=='length':return ((len(a)+len(b))*(len(c)+len(d)))/4
    return (cos(a,c)+cos(a,d)+cos(b,c)+cos(b,d))/4
metrics=['cos','four','inner_cos','inner_four','repeated_cos','role']
for x in read('four_pairs.csv'):
    for m,f in [('four','whole_leaves'),('inner_four','no_edges'),('repeated_cos','cosine_repeated_sets')]:
        assert abs(score(x['left'],0,x['right'],1,m)-float(x[f]))<1e-8
for x in read('pair_scores.csv'):
    if x['mode'] not in ('all','no_edges'):continue
    for m,f in ([('cos','overall'),('role','same_face_less_cross')] if x['mode']=='all' else [('inner_cos','overall')]):
        assert abs(score(x['left'],0,x['right'],1,m)-float(x[f]))<1e-8
H={b[0]:tuple(sorted(d)) for b,d in B.items() if b.endswith('HA1')}
def contrast(q,r,i,j,u,v,m,h=0,k=1):
    def V(a,b):
        if m=='common':return a*b
        if m=='local':return int(a==b and q==r)
        return score(q+'-'+str(a),h,r+'-'+str(b),k,m)
    return (V(i,u)+V(j,v))/2,(V(i,v)+V(j,u))/2
def transfer(selected,qual,m,details=None):
    rows=[]
    for q,d in selected.items():
        for i,j in combinations(d,2):
            donors=[r for r,e in selected.items() if r!=q and i in e and j in e]
            if not donors or not qual(q,i,j):continue
            z,t=contrast(q,q,i,j,i,j,m)
            A=[contrast(q,r,i,j,i,j,m) for r in donors]
            a,b=map(mean,zip(*A))
            Y=[contrast(q,r,i,j,i,j,m,h,k) for r in donors for h,k in product(range(2),repeat=2)]
            avg=mean(w-v for w,v in Y)
            rows.append(dict(metric=m,q=q,i=i,j=j,gap=j-i,weight=2/(len(d)-1),donors=''.join(donors),real=z,swap=t,gain=z-t,other=a,other_swap=b,transfer=a-b,difference=z-t-a+b,transfer_all_sides=avg))
    if details is not None:details.extend(rows)
    def W(field):return sum(x['weight']*x[field] for x in rows)/sum(x['weight'] for x in rows)
    return dict(metric=m,pairs=len(rows),gatherings=len({x['q'] for x in rows}),links=sum(len(x['donors']) for x in rows),**{k:W(k) for k in list(rows[0])[7:]})
detail=[];sums=[]
for m in metrics+['common','local']:
    groups={'all':lambda q,i,j:True,'adjacent':lambda q,i,j:j-i==1,'gap2':lambda q,i,j:j-i==2,'gap3':lambda q,i,j:j-i==3,'no_centres':lambda q,i,j:j!=4,'no_outer':lambda q,i,j:i!=1,'intermediate':lambda q,i,j:i==2 and j==3}
    for sample,qual in groups.items():
        sums.append(dict(sample=sample,**transfer(H,qual,m,detail if sample=='all' else None)))
    for omit in H:
        sums.append(dict(sample='drop_'+omit,**transfer({q:d for q,d in H.items() if q!=omit},groups['all'],m)))
write('transfer',sums);write('depth_pairs',detail)
for x in sums:
    if x['sample']=='all':
        if x['metric']=='common':assert x['gain']==x['transfer']>0
        if x['metric']=='local':assert x['gain']==1 and x['transfer']==0
# Jointly relabel both halves of each intact sheet. Exact reference for a recurring depth pattern.
def ranks(m):
    Q=list(H);P=[list(permutations(H[q])) for q in Q]
    R=[r for r in detail if r['metric']==m];den=sum(x['weight'] for x in R)
    T=[]; S=[]
    for l,n in permutations(range(len(Q)),2):
        q,r=Q[l],Q[n];rows=[x for x in R if x['q']==q and r in x['donors']]
        if not rows:continue
        def one(p,t):
            D=dict(zip(H[q],p));E=dict(zip(H[r],t));v=0
            for x in rows:
                i,j=x['i'],x['j']
                a,b=contrast(q,r,D[i],D[j],E[i],E[j],m)
                v+=(a-b)*x['weight']/len(x['donors'])/den
            return v
        T.append((l,n,[[one(p,t) for t in P[n]] for p in P[l]]))
    for u in product(*(range(len(p)) for p in P)):
        S.append(sum(a[u[l]][u[n]] for l,n,a in T))
    a=S[0];assert abs(a-next(x['transfer'] for x in sums if x['metric']==m and x['sample']=='all'))<1e-8
    assert abs(mean(S))<1e-8
    return dict(metric=m,observed=a,assignments=len(S),upper=sum(t>=a-1e-10 for t in S),lower=sum(t<=a+1e-10 for t in S),q025=sorted(S)[len(S)//40],q975=sorted(S)[-1-len(S)//40])
write('transfer_ranks',[ranks(m) for m in metrics])
# Compare each shared target with its current neighbouring leaves, and the other halves of those neighbours.
targets='A2 A3 B1 B2 B3 C1 C2 C3 D3 E1 E2 E3 G3 M3 M4'.split()
T=[x[0]+'-'+x[1] for x in targets]
bridge=[]
for m in metrics[:-1]:
    for f,(s,h) in sorted(fol.items()):
        if s not in T:continue
        ns=[n for n in (f-1,f+1) if n in fol and fol[n][0]!=s and meta[s]['block']==meta[fol[n][0]]['block']]
        a=score(s,h,s,1-h,m)
        b,c=[mean(score(s,h,fol[n][0],fol[n][1]^flip,m) for n in ns) if ns else None for flip in (0,1)]
        bridge.append(dict(metric=m,sheet=s,folio=f,neighbours=' '.join(map(str,ns)),partner=a,near=b,mirror=c,partner_minus_near=a-b if ns else None,near_minus_mirror=b-c if ns else None))
write('bridge',bridge);results=[]
for m in metrics[:-1]:
    for key,keep in [('all',lambda s:True),('hand1',lambda s:s[0] in H and meta[s]['block'].endswith('HA1')),('hand2',lambda s:meta[s]['block'].endswith('2'))]+[('drop_'+q,lambda s,q=q:s[0]!=q) for q in 'ABCDEGM']:
        R=[r for r in bridge if r['metric']==m and r['near']!=None and keep(r['sheet'])]
        z=sorted({r['sheet'] for r in R})
        results.append(dict(sample=key,metric=m,sheets=len(z),leaves=len(R),positive_sheets=sum(mean(r['partner_minus_near'] for r in R if r['sheet']==s)>1e-9 for s in z),**{k:mean(r[k] for r in R) for k in list(R[0])[4:]}))
write('bridge_summary',results)
