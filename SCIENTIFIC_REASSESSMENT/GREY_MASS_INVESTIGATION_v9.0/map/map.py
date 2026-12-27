"""Run python map.py project_sources [output_dir]. Python 3.12, NumPy 2.3.5."""
from collections import Counter,defaultdict
from pathlib import Path
from itertools import pairwise,combinations
import numpy as np
import csv,json,re,sys,hashlib
src=Path(sys.argv[1]); dest=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent
dest.mkdir(exist_ok=True,parents=True)
def read(prefix,digest):
    path,=src.glob(prefix+'*')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    return path.read_text(encoding='utf-8-sig').splitlines()
R=list(map(json.loads,read('01-','1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b')))
Z=read('04-','8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')
Z=Z[:next(i for i,v in enumerate(Z) if v.startswith('===== END SOURCE:'))]
stars={n[1:n.index('>')] for l,n in pairwise(Z) if re.match(r'^# (Dark|Light)(ish)? star',l) and n.startswith('<f')}
assert len(stars)==322 and stars<={r['locus_id'] for r in R if r['quire_code']=='T'}
def stretches(r):
    t=r['tokens']
    b=[0]+sorted(d['token_index_after_boundary'] for d in r['drawing_boundaries'])+[len(t)]
    for i,j in pairwise(b):yield t[i:j]
def section(r):return 'Q20' if r['quire_code']=='T' else r['illustration_code']
def sheet(r):return r['physical_bifolio']
groups=defaultdict(list)
counts=defaultdict(Counter)
body={m[1]:m[2] for l in Z if (m:=re.match(r'^<([^>]+)>\s+(.+?)\s*$',l))}
clean=np.array([body.get(r['locus_id'])=='.'.join(r['tokens']) for r in R])
last={}
for i,r in enumerate(R):
    s=sheet(r); p=r['page_id']; ix=r['line_index_on_page']
    for t in stretches(r):
        for a,b in pairwise(t):
            for k in ['all',s]:counts[k][a[-1],b[0]]+=1
    entries=[('all','All'),('section',section(r)),('sheet',s),('page',p),('paragraph',p+'#'+str(1+r['paragraph_index']))]
    if r['quire_code']=='T':
        if r['locus_id'] in stars:last[p]=r['locus_id']
        if p in last and ix<{'f105r':35,'f107v':45,'f116r':31}.get(p,1000):
            entries.append(('star',last[p]))
        entries+= [('region','T6' if s=='T-6' else 'Q20_other'),('role',('star' if r['locus_id'] in stars else 'noStar')+('P' if r['paragraph_start'] else 'Cont'))]
        if p=='f116r':entries.append(('region','f116r_1-30' if ix<=30 else 'f116r_31-45' if ix<=45 else 'f116r_46-50'))
        if s=='T-6':entries.append(('T6_role',entries[-1][1]))
        if s!='T-6' and p!='f116r':entries.append(('region','Q20_except_T6_and_f116r'))
    entries.append(('currier_section',section(r)+'_'+str(r['currier_language'])))
    for item in entries:groups[item].append(i)
assert len([g for g in groups if g[0]=='star'])==322
def write(name,rows):
    with (dest/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader();w.writerows(rows)
N=1999
rng=np.random.default_rng(63972)
# Each comparison contributes +1 for an original win, -1 for a loss, zero for a tie.
net=np.zeros((len(R),N+1),dtype=np.int16)
num=np.zeros(len(R),int);ties=np.zeros(len(R),int);adj=np.zeros((len(R),2),int)
deep=np.zeros((len(R),2),int)
for row,r in enumerate(R):
    s=sheet(r)
    for t in stretches(r):
        n=len(t)
        if n<4:continue
        bins=defaultdict(list)
        for i in range(1,n-1):bins[len(t[i])].append(i)
        viable=[v for v in bins.values() if len(set(t[i] for i in v))>1]
        if not viable:continue
        W=np.array([[1+counts['all'][a[-1],b[0]]-counts[s][a[-1],b[0]] for b in t] for a in t],np.int64)
        assert int(W.max())**4<2**63
        P=np.broadcast_to(np.arange(n,dtype=np.int16)[:,None],(n,N+1)).copy()
        for v in viable:P[v,1:]=rng.permuted(P[v,1:],axis=0)
        for v in viable:
            for i,j in combinations(v,2):
                if t[i]!=t[j]:num[row]+=1
                a,b,c,d=P[i-1],P[i],P[j],P[j+1]
                obs=W[a,b]*W[c,d]
                alt=W[a,c]*W[b,d]
                if i+1==j:
                    obs*=W[b,c];alt*=W[c,b]
                else:
                    obs*=W[b,P[i+1]]*W[P[j-1],c];alt*=W[c,P[i+1]]*W[P[j-1],b]
                sign=np.sign(obs-alt).astype(np.int16)
                net[row]+=sign
                if t[i]!=t[j]:
                    ties[row]+=int(sign[0]==0)
                    if i+1==j:adj[row]+=[1,int(sign[0])]
                    if i>=2 and j<=n-3:deep[row]+=[1,int(sign[0])]
assert abs(net[:,1:].sum(axis=0).mean())<5*net[:,1:].sum(axis=0).std()/np.sqrt(N)
def rate(x,n):return round(50+50*int(x)/int(n),3) if n else ''
def summary(kind,key,items):
    first,last=R[items[0]],R[items[-1]]
    z=net[items].sum(axis=0)
    n=num[items].sum();t=ties[items].sum();w=(n-t+z[0])//2
    assert 2*w==n-t+z[0]
    lo,hi=np.quantile(z[1:],[.025,.975],method='inverted_cdf')
    a,d=adj[items].sum(axis=0)
    omitted=[rate(z[0]-net[i,0],n-num[i]) for i in items if num[i] and n>num[i]]
    dc,dd=deep[items].sum(axis=0)
    q=np.array(items)[clean[items]]
    qc=num[q].sum()
    return dict(level=kind,unit=key,section=' '.join(sorted(set(section(R[i]) for i in items))),sheets=' '.join(sorted(set(sheet(R[i]) for i in items))),first_locus=first['locus_id'],last_locus=last['locus_id'],rows=len(items),rows_scored=sum(num[items]>0),starts=sum(R[i]['paragraph_start'] for i in items),stars=sum(R[i]['locus_id'] in stars for i in items),swaps=n,wins=w,ties=t,losses=n-t-w,pct=rate(z[0],n),null_low=rate(lo,n),null_high=rate(hi,n),null_ge=int(sum(z[1:]>=z[0])) if n else '',null_le=int(sum(z[1:]<=z[0])) if n else '',adjacent_swaps=a,adjacent_pct=rate(d,a),omit_row_min=min(omitted,default=''),omit_row_max=max(omitted,default=''),decided_pct=rate(z[0],n-t),deep_swaps=dc,deep_pct=rate(dd,dc),plain_swaps=qc,plain_pct=rate(net[q,0].sum(),qc))
res=[summary(*g,v) for g,v in groups.items()]
write('Map.csv',res)
write('MapRows.csv',[summary('row',r['locus_id'],[i]) for i,r in enumerate(R)])
# Between-unit heterogeneity. Keep learned scores, row-level dependence,
# unit sizes and exact number of comparisons per row. Reassign whole row scores.
checks=[]
for level in ['section','sheet','paragraph','star']:
    ids=[(key,v) for (kind,key),v in groups.items() if kind==level and num[v].sum()]
    ix=np.array([i for _,v in ids for i in v if num[i]])
    cuts=np.cumsum([sum(num[v]>0) for _,v in ids])[:-1]
    n=np.add.reduceat(num[ix],np.r_[0,cuts])
    for rule in ('swaps','section_currier_swaps','page_swaps'):
        if rule=='page_swaps' and level in ('section','sheet'):continue
        if rule=='section_currier_swaps' and level!='sheet':continue
        pools=defaultdict(list)
        for i in ix:
            r=R[i]
            k={'swaps':(), 'section_currier_swaps':(section(r),r['currier_language']), 'page_swaps':(r['page_id'],)}[rule]
            pools[k+(num[i],)].append(i)
        rng2=np.random.default_rng(469)
        v=np.broadcast_to(net[:,0,None],(len(R),N+1)).copy()
        for pool in pools.values():
            if len(pool)>1:v[pool,1:]=rng2.permuted(v[pool,1:],axis=0)
        z=np.add.reduceat(v[ix],np.r_[0,cuts],axis=0)
        assert np.all(z.sum(axis=0)==z[:,0].sum())
        rates=50+50*z/n[:,None]
        sd=np.sqrt(np.average((rates-np.average(rates,axis=0,weights=n))**2,axis=0,weights=n))
        lo,mid,hi=np.quantile(sd[1:],[.025,.5,.975],method='inverted_cdf')
        checks.append(dict(level=level,match=rule,units=len(n),rows=len(ix),swaps=n.sum(),units_varying=int(sum(np.ptp(z,axis=1)>0)),weighted_sd_pp=round(sd[0],4),q025=round(lo,4),q50=round(mid,4),q975=round(hi,4),ge=int(sum(sd[1:]>=sd[0]-1e-10)),draws=N))
write('Dispersion.csv',checks)
