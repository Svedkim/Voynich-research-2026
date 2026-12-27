"""python boundaries.py /path/to/project_sources [output_dir]"""
from pathlib import Path
import csv,sys,hashlib,re,json
import numpy as np
from collections import Counter,defaultdict
from functools import lru_cache
src=Path(sys.argv[1]); dest=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent
dest.mkdir(exist_ok=True,parents=True)
def read(prefix,digest):
    path,=src.glob(prefix+'*')
    d=path.read_bytes()
    assert hashlib.sha256(d).hexdigest()==digest
    return d.decode()
R=list(map(json.loads,read('01-','1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b').splitlines()))
Z=read('04-','8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52').split('===== END SOURCE: ZL')[0]
L=re.findall(r'^<([^> ]+\.[^> ]+)>',Z,re.M)
idx={x:i for i,x in enumerate(L)}
assert len(R)==3986 and len(L)==len(idx)==5385
edges=defaultdict(lambda:defaultdict(list)); counts=defaultdict(Counter)
for i,r in enumerate(R):
    page=r['page_id']; sheet=r['physical_bifolio']
    br={b['token_index_after_boundary']:b['marker'] for b in r['drawing_boundaries']}
    assert r["locus_id"] in idx and set(br)<=set(range(1,r["token_count"]))
    for j in range(1,r['token_count']):
        edges['marked' if j in br else 'space'][page].append((i,j-1,i,j))
    prev=R[i-1]
    if i and prev['page_id']==page and idx[r['locus_id']]-idx[prev['locus_id']]==1:
        edges['turn' if prev['paragraph_index']==r['paragraph_index'] else 'paragraph'][page].append((i-1,prev['token_count']-1,i,0))
def feat(e):
    i,j,k,m=e
    a=R[i]['tokens'][j]; b=R[k]['tokens'][m]
    return a[-1],b[0],len(a),len(b)
assert {k:sum(map(len,e.values())) for k,e in edges.items()}==dict(marked=752,space=27314,turn=3240,paragraph=472)
for kind,E in edges.items():
    for page,lst in E.items():
        for e in lst:
            for k in ['all',R[e[0]]['physical_bifolio']]:counts[kind,k][feat(e)[:2]]+=1
def write(fname,rows):
    with (dest/fname).open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n'); wr.writeheader(); wr.writerows(rows)
def mat(kind,s):
    M=np.ones((128,128),np.int64)
    for (a,b),n in (counts[kind,'all']-counts[kind,s]).items():M[ord(a),ord(b)]+=n
    return M
def score(M,a,b,c,d):
    P=M[a,b]*M[c,d]; Q=M[a,d]*M[c,b]
    return np.sign(P-Q),abs(P-Q)/(P+Q),np.log2(2*P/(P+Q))
def vals(es):
    return np.array([(ord(a),ord(b),l,r) for a,b,l,r in map(feat,es)]).T
# For each pair of seams find all eligible ordinary joins on their source lines.
# Compare left line with left line, or right with right. Never reuse a seam token.
def controls(page,E,X,Y,M):
    opt=defaultdict(list)
    for e in edges['space'][page]:opt[e[0]].append(e)
    @lru_cache(None)
    def alternatives(i,j,k,m):
        return [(u,[e for e in opt[u] if (u,e[1]) not in [(i,j),(k,m)] and (u,e[3]) not in [(i,j),(k,m)]]) for u in sorted({i,k})]
    @lru_cache(None)
    def compare(u,v):
        cv=[]
        for (_,A),(_,B) in zip(alternatives(*u),alternatives(*v)):
            if not A or not B:continue
            a,b,_,_=vals(A); c,d,_,_=vals(B)
            cv.append(np.mean(score(M,a[:,None],b[:,None],c,d),axis=(1,2)))
        return np.mean(cv,axis=0) if cv else np.full(3,np.nan)
    return np.array([compare(E[x],E[y]) for x,y in zip(X,Y)]).T
# Exact inventory check. Match on the whole unordered set of endings and
# unordered set of openings, within the very same paragraph. Exclude ties.
def inventory(page,E,X,Y,M):
    opts=defaultdict(list)
    for e in edges['space'][page]:
        opts[R[e[0]]['paragraph_index'],*feat(e)[:2]].append(e)
    def one(u,v):
        a,b=feat(u)[:2]; c,d=feat(v)[:2]
        h=R[u[0]]['paragraph_index']
        busy={(i,j) for i,j,k,m in [u,v]}|{(k,m) for i,j,k,m in [u,v]}
        def eligible(a,b):
            return [i for i,j,k,m in opts[h,a,b] if (i,j) not in busy and (k,m) not in busy]
        def ways(b,d):
            f=eligible(a,b); g=eligible(c,d)
            return sum(i!=j for i in f for j in g)
        n=ways(b,d); m=ways(d,b)
        if not n+m:return np.full(3,np.nan)
        win,expect,bit=score(M,*map(ord,(a,b,c,d)))
        alt=score(M,*map(ord,(a,d,c,b)))[2]
        return np.array([win*(n-m)/(n+m),expect,(bit*n+alt*m)/(n+m)])
    return np.array([one(E[x],E[y]) for x,y in zip(X,Y)]).T
block=defaultdict(list)
witness=[]
for kind,pages in sorted(edges.items()):
    for page,E in sorted(pages.items()):
        s=R[E[0][0]]['physical_bifolio']
        A,B,LL,RR=vals(E)
        I,J,K,T=np.array(E).T
        H=np.array([R[i]['paragraph_index'] for i in I])
        x,y=np.triu_indices(len(E),1)
        x,y=x[K[x]<I[y]],y[K[x]<I[y]]
        if not len(x):continue
        a,b,c,d=A[x],B[x],A[y],B[y]
        M=mat('space',s)
        sig,pred,bits=score(M,a,b,c,d)
        home=score(mat(kind,s),a,b,c,d)
        def record(tag,F,sign=sig,expected=pred,gain=bits,control=None):
            if not np.any(F):return
            X,Y=x[F],y[F]
            V=np.bincount(np.r_[X,Y]); W=1/V[X]+1/V[Y]
            z=sign[F]
            w,t,p,g=np.stack((z,z==0,expected[F],gain[F]))@W
            co=cp=cg=0.
            if control is not None:co,cp,cg=control[:,F]@W
            block[kind,tag].append([s,page,np.count_nonzero(V),len(X),w,t,p,g,co,cp,cg])
        allrows=np.ones(len(x),bool)
        record('page',allrows)
        if kind=='paragraph':continue
        para=H[x]==H[y]
        record('within_paragraph',para)
        record('right_length',para&(RR[x]==RR[y]))
        record('both_lengths',para&(RR[x]==RR[y])&(LL[x]==LL[y]))
        record('well_supported',para&(np.minimum.reduce([M[a,b],M[c,d],M[a,d],M[c,b]])>20))
        record('same_kind_training',para,*home)
        if page in edges['marked']:record('marked_pages',para)
        if s[0]=='T':record('Q20',para)
        if kind in ['marked','turn']:
            ctrl=np.full((3,len(x)),np.nan)
            if np.any(para):ctrl[:,para]=controls(page,E,x[para],y[para],M)
            record('same_lines',para&np.isfinite(ctrl[0]),control=ctrl)
            exact=np.full((3,len(x)),np.nan)
            ok=para&(sig!=0)
            if np.any(ok):exact[:,ok]=inventory(page,E,x[ok],y[ok],M)
            record('same_characters',np.isfinite(exact[0]),control=exact)
            for j in np.flatnonzero(para):
                def details(e):
                    i,t,k,m=e
                    return [R[i]['locus_id'],t+1,R[i]['tokens'][t],R[k]['locus_id'],m+1,R[k]['tokens'][m]]
                witness.append(dict(kind=kind,sheet=s,page=page,**dict(zip([t+u for t in ['first_','second_'] for u in ['left_row','left_position','left','right_row','right_position','right']],details(E[x[j]])+details(E[y[j]]))),actual_product=M[a[j],b[j]]*M[c[j],d[j]],cross_product=M[a[j],d[j]]*M[c[j],b[j]],control_pct=round(50+50*ctrl[0,j],6) if np.isfinite(ctrl[0,j]) else '',inventory_pct=round(50+50*exact[0,j],6) if np.isfinite(exact[0,j]) else ''))
write('BoundaryPairs.csv',witness)
rng=np.random.default_rng(182206)
summary=[]; sheets=[]
def dec(v):return round(float(v),5)
def stats(Z):
    n,choices,w,t,p,g,c,cp,cg=Z
    return np.array([50+50*w/n,100*t/n,50+50*p/n,g/n,50+50*c/n,50+50*cp/n,cg/n,50*(c-w)/n,50*(p-w)/n])
keys='score_pct ties_pct model_implied_pct bits control_pct control_odds_pct control_bits control_minus_seam_pp odds_minus_observed_pp'.split()
for (kind,tag),data in block.items():
    b=defaultdict(lambda:np.zeros(9))
    for sheet,page,*z in data:b[sheet]+=np.array(z)
    T=np.array(list(b.values()))
    V=stats(T.sum(axis=0))
    sh=rng.multinomial(len(T),np.full(len(T),1/len(T)),size=9999)
    lo,hi=np.quantile(stats((sh@T).T),[.025,.975],axis=1)
    def selected(i):return (tag in ('same_lines','same_characters') or i not in [4,5,6,7])
    r=dict(kind=kind,match=tag,sheets=len(T),pages=len(data),eligible=int(T[:,0].sum()),choices=int(T[:,1].sum()),above_half=int((T[:,2]>1e-7).sum()))
    for i,key in enumerate(keys):
        r[key]=dec(V[i]) if selected(i) else ''
        if i in (0,3,7,8):
            r[key+'_lo']=dec(lo[i]) if selected(i) else ''
            r[key+'_hi']=dec(hi[i]) if selected(i) else ''
    summary.append(r)
    if tag in ['within_paragraph','same_lines','same_characters']:
        for sheet,v in sorted(b.items()):
            sheets.append(dict(kind=kind,match=tag,sheet=sheet,eligible=int(v[0]),choices=int(v[1]),**{key:dec(val) if selected(i) else '' for i,(key,val) in enumerate(zip(keys,stats(v)))}))
write('BoundaryScores.csv',summary)
write('BoundarySheets.csv',sheets)
