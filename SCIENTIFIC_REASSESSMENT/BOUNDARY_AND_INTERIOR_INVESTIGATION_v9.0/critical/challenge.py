"""Conditional pairing and latent gap checks. Python 3.12 and NumPy 2.3.
Run python challenge.py /path/to/project_sources [output_directory].
"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import pairwise,combinations
import sys, csv, json, hashlib
import numpy as np
src=Path(sys.argv[1])
out=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent
out.mkdir(parents=True,exist_ok=True)
file,=src.glob('01-*.jsonl')
assert hashlib.sha256(file.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
R=list(map(json.loads,file.read_text().splitlines()))
def write(fname,lines):
    with (out/fname).open('w',newline='') as f:
        cw=csv.DictWriter(f,fieldnames=lines[0].keys(),lineterminator='\n')
        cw.writeheader()
        cw.writerows(lines)
def sheet(r):return r['physical_bifolio']
def para(r):return r['page_id'],r['paragraph_index']
def stretches(r):
    z=r['tokens']
    for i,j in pairwise([0]+sorted(b['token_index_after_boundary'] for b in r['drawing_boundaries'])+[len(z)]):
        if j>i:yield i,z[i:j]
sheets=sorted(set(map(sheet,R)))
words=[w for r in R for w in r['tokens']]
E={c:i for i,c in enumerate(sorted({w[-1] for w in words}))}
S={c:i for i,c in enumerate(sorted({w[0] for w in words}))}
def idx(x,y):return E[x[-1]],S[y[0]]
def cross(x,y,z,t):
    return E[x[-1]],S[y[0]],E[z[-1]],S[t[0]]
def result(X,tab):
    a,b,c,d=X.T
    p=tab[a,b]*tab[c,d]
    q=tab[a,d]*tab[c,b]
    w=np.sum(p>q); t=np.sum(p==q)
    return int(w),int(t),len(X)-int(w+t)
def numbers(w,t,l):
    return dict(n=w+t+l,wins=w,ties=t,losses=l,pct=round(100*(w+.5*t)/(w+t+l),3) if w+t+l else '')
def table(lag):
    counts=defaultdict(lambda:np.zeros((len(E),len(S)),np.int64))
    for r in R:
        for h,t in stretches(r):
            for i,x in enumerate(t):
                if 0<=i+lag<len(t):
                    k=idx(x,t[i+lag])
                    counts['all'][k]+=1;counts[sheet(r)][k]+=1
    return {s:1+counts['all']-counts[s] for s in sheets}
def tests(lag):
    # Only scores a single edge per placement. No line ends as either member.
    bins=defaultdict(list)
    for ri,r in enumerate(R):
        for h,t in stretches(r):
            for i in range(1,len(t)-1):
                if not 1<=i+lag<len(t)-1:continue
                a,b=t[i],t[i+lag]
                bins[para(r),len(a),len(b)].append((ri,h,t,i,a,b))
    cases=defaultdict(list)
    for lst in bins.values():
        for (ri,h,u,i,a,b),(rj,k,v,j,c,d) in combinations(lst,2):
            r,q=R[ri],R[rj]
            s=sheet(r)
            X=(*cross(a,b,c,d),ri,rj)
            if ri==rj:
                if h==k and j-i>abs(lag):
                    cases['row',s].append(X)
                continue
            cases['paragraph',s].append(X)
            if a[0]==c[0] and b[-1]==d[-1]:
                cases['paragraph_outer',s].append(X)
            if a[:-1]==c[:-1] and b[1:]==d[1:]:
                cases['paragraph_all_else',s].append(X)
            if r['paragraph_start']!=q['paragraph_start'] or r['paragraph_last']!=q['paragraph_last']:continue
            cases['role',s].append(X)
            if h+i!=k+j:continue
            cases['ordinal',s].append(X)
            if r['token_count']==q['token_count']:cases['both_distances',s].append(X)
            if a[0]==c[0] and b[-1]==d[-1]:cases['ordinal_outer',s].append(X)
            if i+2<len(u)-1 and j+2<len(v)-1 and len(u[i+1])==len(v[j+1]) and len(u[i+2])==len(v[j+2]) and lag in (1,2):
                cases['ordinal_common',s].append(X)
    if lag==1:
        bins=defaultdict(list)
        for ri,r in enumerate(R):
            for h,t in stretches(r):
                for a,b in pairwise(t[1:-1]):
                    bins[sheet(r),r['illustration_code'],r['currier_language'],r['lfd_hand'],a[:-1],b[1:]].append((ri,a,b))
        for (s,*_),lst in bins.items():
            for (ri,a,b),(rj,c,d) in combinations(lst,2):
                if ri==rj:continue
                X=(*cross(a,b,c,d),ri,rj)
                for label in (['sheet']+(['page'] if R[ri]['page_id']==R[rj]['page_id'] else [])):
                    cases[label+'_all_else',s].append(X)
                    if min(len(a),len(b))>=3:
                        cases[label+'_all_else_min3',s].append(X)
    return cases
def regions(s):
    return ['all',('Q20' if s.startswith('T-') else 'other'),s]
matched=[]
for lag in [1,-1,2,3,4]:
    tables=table(lag)
    cases=tests(lag)
    if lag==1:facing=tables
    totals=defaultdict(Counter);roster=defaultdict(set)
    for (sample,s),A in cases.items():
        M=np.asarray(A)
        X=M[:,:4]
        wins,ties,losses=result(X,tables[s])
        tiesable=np.sum((X[:,0]==X[:,2])|(X[:,1]==X[:,3]))
        for g in regions(s):
            totals[sample,g].update(dict(w=wins,t=ties,l=losses,m=int(tiesable)))
            roster[sample,g].update(M[:,4:].flatten())
    for (sample,g),D in sorted(totals.items()):
        matched.append(dict(lag=lag,sample=sample,unit=g,lines=len(roster[sample,g]),forced_ties=D['m'],**numbers(D['w'],D['t'],D['l'])))
write('Crossed.csv',matched)
# EM fit of the joint distribution as a mixture of product distributions.
# End and start are sampled independently within each component.
def latent(counts,k):
    A=counts/counts.sum()
    candidates=[]
    if k==1:
        return A.sum(1)[:,None],A.sum(0)[None,:]
    rng=np.random.default_rng(19765+k)
    for _ in range(3):
        L=rng.uniform(.05,1,(len(E),k))
        H=rng.uniform(.05,1,(k,len(S)))
        L/=L.sum()
        H/=H.sum(axis=1,keepdims=True)
        for j in range(180):
            fit=L@H
            ratio=A/fit
            L,H=L*(ratio@H.T),H*(L.T@ratio)
            H/=H.sum(axis=1,keepdims=True)
        candidates.append((np.sum(A*np.log(L@H)),L,H))
    return max(candidates,key=lambda z:z[0])[1:]
def swaps(s):
    I=[]; rows=[]
    for ri,r in enumerate(R):
        if sheet(r)!=s:continue
        for h,t in stretches(r):
            for i,j in combinations(range(1,len(t)-1),2):
                if t[i]==t[j] or len(t[i])!=len(t[j]):continue
                b=t.copy()
                b[i],b[j]=t[j],t[i]
                cuts=sorted({i-1,i,j-1,j})
                # Duplicate a common dummy factor for length-three cases.
                I.append([[idx(v[k],v[k+1]) for k in cuts]+[(0,0)]*(4-len(cuts)) for v in [t,b]])
                rows.append(ri)
    return np.array(I),rows
def swappoints(I,tab,rule):
    if rule=='independent':return np.zeros(len(I),int)
    a,b=I.transpose(3,0,1,2)
    tab=tab.astype(float)
    p,q=tab[a,b].prod(axis=2).T
    return np.where(np.isclose(p,q,atol=0,rtol=1e-12),0,np.sign(p-q)).astype(int)
tally=defaultdict(Counter)
component=[]
def describe(label,M,k):
    L,H=latent(M,k)
    for h in range(k):
        prior=L[:,h].sum()
        for side,D,x in [('end',E,L[:,h]/prior),('start',S,H[h,:])]:
            for ch,i in D.items():
                component.append(dict(fit=label,classes=k,component=h+1,share=round(prior,7),side=side,character=ch,p_conditional=round(x[i],7)))
nonstar=np.zeros_like(facing[sheets[0]])
for r in R:
    if r['quire_code']!='T':
        for h,t in stretches(r):
            for x,y in pairwise(t):nonstar[idx(x,y)]+=1
for s,mode in [(s,m) for s in sheets for m in (['map','star_only'] if s.startswith('T-') else ['map'])]:
    M=facing[s] if mode=='map' else facing[s]-nonstar
    tr=M/M.sum()
    left,right=latent(M,1)
    base=left@right
    models={'independent':base,**{str(k):np.matmul(*latent(M,k)) for k in [2,3,4,6]},'joint':tr}
    # Compare one probability and one decision per recorded item on held-out sheet.
    obs=np.array([idx(x,y) for r in R if sheet(r)==s for h,t in stretches(r) for x,y in pairwise(t)])
    I,rows=swaps(s)
    reference=swappoints(I,tr,"joint")
    for rule,T in models.items():
        points=swappoints(I,T,rule)
        w,t,l=[int((points==v).sum()) for v in (1,0,-1)]
        bits=np.log2(T[tuple(obs.T)]/base[tuple(obs.T)]).sum()
        for g in (regions(s) if mode=='map' else ['Q20_only',s+'_only']):
            tally[g,rule].update(dict(w=w,t=t,l=l,bits=bits,joins=len(obs),lines=len(set(rows)),changed=int((points!=reference).sum()),better=int((points>reference).sum()),worse=int((points<reference).sum())))
overall=[]
for (g,rule),d in sorted(tally.items()):
    overall.append(dict(unit=g,classes=rule,joins=d['joins'],bits_per_join_above_independence=round(d['bits']/d['joins'],7),
                        lines_with_swaps=d['lines'],changed_vs_joint=d['changed'],better_vs_joint=d['better'],worse_vs_joint=d['worse'],**numbers(d['w'],d['t'],d['l'])))
assert tally['all','joint']['w']==7024 and tally['all','joint']['l']==2295
assert tally['Q20_only','joint']['w']==3015 and tally['Q20_only','joint']['l']==870
write('Mixtures.csv',overall)
full=np.ones_like(facing[sheets[0]])
for r in R:
    for h,t in stretches(r):
        for x,y in pairwise(t):full[idx(x,y)]+=1
for k in [2,3,4,6]:describe('full_descriptive_only',full,k)
write('Profiles.csv',component)
# Cross-sheet stress test. Train on neither of the two observed sheets.
dropped={s:full-facing[s] for s in sheets}
bins=defaultdict(list)
for ri,r in enumerate(R):
    for h,t in stretches(r):
        for pos,(a,b) in enumerate(pairwise(t[1:-1]),h+2):
            bins['Q20' if r['quire_code']=='T' else r['illustration_code'],r['currier_language'],r['lfd_hand'],a[:-1],b[1:]].append((ri,pos,a,b))
scores=defaultdict(Counter)
degree=defaultdict(list)
frame=defaultdict(Counter)
pairs=[]
for (g,lang,hand,left,right),rows in bins.items():
    for (ri,i,a,b),(rj,j,c,d) in combinations(rows,2):
        s,t=sheet(R[ri]),sheet(R[rj])
        if s==t:continue
        tab=full-dropped[s]-dropped[t]
        e,f,k,l=cross(a,b,c,d)
        diff=tab[e,f]*tab[k,l]-tab[e,l]*tab[k,f]
        sign=int(np.sign(diff))
        p,q=tab[e,f]*tab[k,l],tab[e,l]*tab[k,f]
        confidence=max(p,q)/(p+q)
        if sign!=0:
            pairs.append(dict(section=g,lang=lang,hand=hand,one=R[ri]['locus_id'],first_position1=i,pair1=a+' '+b,two=R[rj]['locus_id'],first_position2=j,pair2=c+' '+d,sign=sign,p_model_win=round(confidence,7)))
        for unit in ['all',g]:
            for pop in ['all']+(['min3'] if left and right and min(len(left),len(right))>=2 else []):
                scores[unit,pop][sign]+=1
                if sign:frame[unit,pop,left,right][sign]+=1;degree[unit,pop].append(confidence)
write('Alternatives.csv',pairs)
rows=[]
for (unit,pop),counts in sorted(scores.items()):
    stat=[(d[1]-d[-1])/sum(d.values()) for (u,p,l,r),d in frame.items() if (u,p)==(unit,pop)]
    rows.append(dict(section=unit,sample=pop,**numbers(counts[1],counts[0],counts[-1]),decisive_frames=len(stat),model_pct_decisive=round(100*np.mean(degree[unit,pop]),3) if stat else '',pct_decisive_frame_weighted=round(50+50*np.mean(stat),3) if stat else ''))
write('CrossSheet.csv',rows)
