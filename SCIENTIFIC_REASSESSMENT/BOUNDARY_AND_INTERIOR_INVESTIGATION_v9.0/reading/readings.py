"""Rebuild with python3 readings.py /path/to/project_sources (Python 3.10+, stdlib).
Reads files 01, 04 and 05. No network. Outputs beside this script.
"""
from collections import Counter
from hashlib import sha256
from functools import lru_cache
from itertools import combinations,pairwise
from math import prod
from pathlib import Path
import csv,json,re,runpy,sys,tempfile
here=Path(__file__).resolve().parent
root=Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[1]/'project_sources'
def src(n): return next(root.glob(f'{n:02}-*'))
def save(name,rows):
    with (here/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
Q={r['locus_id']:r for r in map(json.loads,src(1).read_text().splitlines()) if r['quire_code']=='T'}
B={l:r['tokens'] for l,r in Q.items()}
S={l:r['physical_bifolio'] for l,r in Q.items()}
assert not any(r['drawing_boundaries'] for r in Q.values())
# Adapted from the prior critical/challenge.py pack reader and normalizer.
parser=runpy.run_path(str(src(5)))['parse']
pack=src(4).read_bytes()
R={}
for m in re.finditer(rb'===== BEGIN SOURCE: (.*?\.txt) =====\nSHA256: (\w+)\nBYTES: (\d+)\n\n',pack):
    name,sha,n=m.groups()
    raw=pack[m.end():m.end()+int(n)]
    assert sha256(raw).hexdigest()==sha.decode()
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/name.decode()
        path.write_bytes(raw)
        obj=parser(path)
    R[path.stem]={x['locus_id']:x['raw_text'] for p in obj['pages'].values()
                  for x in p['loci'] if x['locus_id'] in Q}
def read(n,split=False,alt=0):
    def parse(t):
        s=re.sub('<[!@].*?>|<[%$]>','',t).replace('<->','.').replace('<~>','.')
        s=re.sub(r'\[([^\]]*)\]',lambda m:m[1].split(':')[alt],s).replace(',','.' if split else '')
        return [w for w in s.split('.') if w]
    return {l:parse(t) for l,t in R[n].items()}
def norm(D):
    return {l:[re.sub(r"@\d{3};|\?",'x',re.sub("[{}']","",w)) for w in t] for l,t in D.items()}
Z=read('ZL3b-n')
assert norm(Z)==B
RF,ER,IT,GC=map(read,['RF1b-e','RF1b-er','IT2a-n','GC2a-n'])
assert {l:len(t) for l,t in RF.items()}=={l:len(t) for l,t in ER.items()}
def segment(D,pattern=''):
    # Keep raw IVTFF codes & brace-delimited sequences atomic. '?' is masked.
    rx=re.compile(r'\{[^{}]+\}|@\d{3};|'+pattern+'.')
    def code(w):
        if '?' in w:return None
        u=tuple(rx.findall(w))
        if "'" in u:return None
        assert ''.join(u)==w and not set(u)&set("{}'@;"), (u,w)
        return u
    return {l:[code(w) for w in t] for l,t in D.items()}
bench='ch|sh|'
combo='[cs][ktpf]h|'+bench
runs=combo+'ee+|i+[nrml]|'
# Also replay the order study's grid and local edit rules under unit changes.
@lru_cache(60000)
def edit(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        h=[i]
        for j,y in enumerate(b):
            h.append(min(d[j+1]+1,h[-1]+1,d[j]+(x!=y)))
        d=h
    return d[-1]
def fit(D):
    total=[Counter() for _ in range(12)]
    by={s:[Counter() for _ in range(12)] for s in set(S.values())}
    for l,t in D.items():
        for a,b in pairwise(t):
            if a and b:
                for j,k in enumerate(keys(a,b)):
                    total[j][k]+=1
                    by[S[l]][j][k]+=1
    return {s:[x-y for x,y in zip(total,c)] for s,c in by.items()}
def keys(a,b):
    return ((a[-1],b[0]),(a,b),(a[-2:],b[:2]))+tuple(
        (a[-u] if len(a)>=u else None,b[v-1] if len(b)>=v else None)
        for u in (1,2,3) for v in (1,2,3))
def judge(D,F,site):
    l,i,j=site
    t=D[l]
    cuts=sorted({i-1,i,j-1,j})
    if any(not t[p] or not t[p+1] for p in cuts):return None
    u=t.copy()
    u[i],u[j]=u[j],u[i]
    def score(w):
        k=[keys(w[p],w[p+1]) for p in cuts]
        p=[prod(1+c[v[h]] for v in k) for h,c in enumerate(F[S[l]])]
        return p[:3]+[prod(p[3:]),-sum(edit(w[d],w[d+1]) for d in cuts)]
    return tuple((a>b)-(a<b) for a,b in zip(score(t),score(u)))
def eq(a,b,w=1):return a[:w]==b[:w] and a[-w:]==b[-w:]
def match(D,k,w):
    l,i,j=k
    a,b=D[l][i],D[l][j]
    return a and b and a!=b and len(a)==len(b) and eq(a,b,w)
def sites(D):
    for l in B:
        if l not in D: continue
        t=D[l]
        for i,j in combinations(range(1,len(t)-1),2):
            a,b=t[i],t[j]
            if a and b and a!=b and len(a)==len(b):yield l,i,j
def unique(t,span):
    u=[i for i in range(len(t)-len(span)+1) if t[i:i+len(span)]==span]
    return u[0] if len(u)==1 else None
def align(D,k):
    # Include every intervening group and both outer neighbors.
    l,i,j=k
    span=Z[l][i-1:j+2]
    if not all(w.isalnum() for w in span) or unique(Z[l],span)!=i-1:return
    r=unique(D.get(l,[]),span)
    if r is not None:return (l,r+1,r+1+j-i)
def row(name,scope,m,base,projection=None):
    # m maps Step 4A sites to alternate sites or native sites to themselves.
    out=[]
    for h,rule in enumerate(('edge1','whole','edge2','grid','similar')):
        def stats(arr):
            c=Counter(arr)
            return c[1],c[0],c[-1],round(100*(c[1]+.5*c[0])/len(arr),3) if arr else ''
        a=[base[t][h] for t in m.values()]
        b=[obs[t][h] for t in m] if projection else []
        lines=Counter(l for l,i,j in m)
        win,tie,loss,pct=stats(a)
        out.append(dict(reading=name,scope=scope,rule=rule,n=len(m),lines=len(lines),
                     pages=len({Q[l]['page_id'] for l in lines}),sheets=len({S[l] for l in lines}),
                     slots=len({(l,p) for l,i,j in m for p in (i,j)}),max_per_line=max(lines.values(),default=0),
                     wins=win,ties=tie,losses=loss,pct=pct,original_pct=stats(b)[3],
                     same_verdict=sum(x==y for x,y in zip(a,b)) if b else '',
                     win_loss_reversal=sum(x*y<0 for x,y in zip(a,b)) if b else ''))
    return out
E=segment(B)
F=fit(E)
obs={k:judge(E,F,k) for k in sites(E)}
inner={k for k in obs if match(E,k,1)}
assert len(obs)==4901 and len(inner)==325 and sum(d[0] for d in obs.values())==2145
def desc(t):return ' '.join(t) if t else '?'
def verdict(v):return ''.join('W' if x>0 else 'L' if x<0 else 'T' for x in v) if v else ''
G=segment(B,combo)
U=segment(B,runs)
details={}
for k in obs:
    l,i,j=k
    a,b=B[l][i],B[l][j]
    u,v=G[l][i],G[l][j]
    details[k]=dict(locus=l,sheet=S[l],i=i+1,j=j+1,left=a,right=b,
        equal_edges=int(k in inner),equal_two=int(eq(a,b,2)),
        grouped_i=desc(u),grouped_j=desc(v),equal_unit_count=int(len(u)==len(v)),
        equal_unit_edges=int(eq(u,v)),equal_two_unit_edges=int(eq(u,v,2)),
        codes_near=int(any('?' in Z[l][p] or '@' in Z[l][p] for p in {i-1,i,i+1,j-1,j,j+1})),
        ligatures_near=int(any('{' in Z[l][p] for p in {i-1,i,i+1,j-1,j,j+1})),
        original=verdict(obs[k]))
out=[]
def run(name,D,mode=None):
    F=fit(D)
    scores={k:v for k in sites(D) if (v:=judge(D,F,k)) is not None}
    def add(scope,p,ref=True):out.extend(row(name,scope,p,scores,ref))
    native={k:k for k in scores}
    add('native',native,False)
    for w in (1,2):add(f'native_fixed{w}',{k:k for k in scores if match(D,k,w)},False)
    if mode is None:return
    p={}
    for k in obs:
        l,i,j=k
        if mode=='ordinal':
            if len(D.get(l,()))!=len(B[l]):continue
            t=k
        elif mode in ('ER','IT','split'):
            t=links[mode].get(k)
            if not t:continue
        else:t=k
        if t not in scores:
            if mode=='direct' and (v:=judge(D,F,t)) is not None:scores[t]=v
            else:continue
        p[k]=t
        if mode=='direct' and name!='Step4A':details[k][name]=verdict(scores[t])
        if mode in ('ordinal','ER','IT','split'):
            line,x,y=t
            details[k][name+'_ij']=f'{x+1}/{y+1}'
            details[k][name+'_fixed']=int(match(D,t,1))
            details[k][name]=verdict(scores[t])
    if mode=='direct':
        add('original_positions',p)
        add('original_325',{k:t for k,t in p.items() if k in inner})
    same={k:t for k,t in p.items() if t in native}
    add('retained',same)
    for w in (1,2):
        add(f'retained_fixed{w}',{k:t for k,t in same.items() if k in inner and match(D,t,w)})
    if mode in ('ER','IT'):
        for title,group in consensus.items():
            add(title,{k:t for k,t in same.items() if k in group})
    if mode=='direct':
        common={t for t in same if t in inner and match(D,t,1)}
        add('new_fixed1',{k:k for k in native if k not in common and match(D,k,1)},False)
    if mode=='direct' and name in ('Step4A','Combined'):
        for title,group in consensus.items():add(title,{k:k for k in group})
        for title,g in [('clean',clean),('clean_fixed1',clean&inner)]:
            add(title,{k:k for k in g if k in native})
split=read('ZL3b-n',True)
links={n:{k:t for k in obs if (t:=align(d,k))} for n,d in [('ER',ER),('IT',IT),('split',split)]}
agreed=set(links['ER'])&set(links['IT'])
clean={k for k in obs if not (details[k]['codes_near'] or details[k]['ligatures_near'])}
consensus={'RF_IT_span':agreed,'RF_IT_span_fixed1':agreed&inner,
           'RF_IT_span_combined1':{k for k in agreed&inner if match(G,k,1)},
           'RF_IT_span_combined2':{k for k in agreed&inner if match(E,k,2) and match(G,k,2)}}
for k,d in details.items():
    d['shared_span']=int(k in agreed)
    d['shared_strict']=int(k in consensus['RF_IT_span_combined2'])
for name,D,mode in [
    ('Step4A',E,'direct'),('Benches',segment(B,bench),'direct'),('Combined',G,'direct'),('Runs',U,'direct'),
    ('OnlyEE',segment(B,combo+'ee+|'),'direct'),('OnlyI',segment(B,combo+'i+[nrml]|'),'direct'),
    ('ZL_atomic',segment(Z),'direct'),('ZL_last',segment(norm(read('ZL3b-n',alt=-1))),'direct'),
    ('ZL_split',segment(norm(split)),'split'),('RF_reduced',segment(ER),'ER'),
    ('RF_expanded',segment(RF),'ER'),('IT',segment(IT),'IT'),('GC',segment(GC),'ordinal')]:
    run(name,D,mode)
cols=dict.fromkeys((c for d in details.values() for c in d),'')
assert len(consensus['RF_IT_span_combined2'])==39
assert sum(obs[k][4] for k in inner)==42 and sum(obs[k][3] for k in inner)==11
save('ReadingScores',out)
save('Sites',[{**cols,**d} for d in details.values()])
