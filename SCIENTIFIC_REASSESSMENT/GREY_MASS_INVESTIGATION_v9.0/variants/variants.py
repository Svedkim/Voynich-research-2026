"""Exploratory cross-bifolio recurrence. Run from any directory, Python 3.10+ and NumPy."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
import csv,re,json,sys
import numpy as np
base=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else base.parent.parent/'project_sources'
lines=list(map(json.loads,next(src.glob('01*jsonl')).open()))
pack=next(src.glob('04*txt')).read_text()
raw=pack.split('===== END SOURCE:')[0]
selected={'f103r.53','f112v.16','f81v.18','f75v.47','f84r.22'}
records=[]
for chunk in pack.split('===== BEGIN SOURCE: ')[1:6]:
    for line in chunk.splitlines():
        if line.startswith('<') and line[1:].split(',')[0] in selected:
            records.append(dict(source=chunk.split()[0],locus=line[1:].split('>')[0],body=line.split('>',1)[1].strip()))
assert len(records)==25

clean={s.split('>')[0][1:]:s.split('>',1)[1].strip() for s in raw.splitlines() if s.startswith('<') and '>' in s}
draws=1999
rng=np.random.default_rng(170239)
out=[]; examples=[]; rules=[]
def save(name,rows):
    with (base/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def norm(s):return re.sub(r'(e+|i+)',lambda m:m[0][0],re.sub('^qo','o',s.replace('t','k').replace('sh','ch')))
def rule(x,y):
    if x==y:return 'exact'
    if norm(x)!=norm(y):return 'different'
    if len(x)==len(y):
        diff=[i for i,(a,b) in enumerate(zip(x,y)) if a!=b]
        if len(diff)==1:
            i=diff[0]
            if {x[i],y[i]}=={'k','t'}:return 'kt'
            if {x[i],y[i]}=={'c','s'} and x[i+1:i+2]=='h':return 'chsh'
    if abs(len(x)-len(y))==1:
        if len(x)<len(y):x,y=y,x
        if x=='q'+y and y.startswith('o'):return 'qo'
        for i in range(1,len(x)):
            if x[i]==x[i-1] and x[i] in 'ie' and x[:i]+x[i+1:]==y:return x[i]
    return 'compound'
# integer status 0 exact, 1 single, 2 compound, 3 unrelated
vocab=sorted({t for r in lines for t in r['tokens']})
ids={t:i for i,t in enumerate(vocab)}
families=defaultdict(list)
for t in vocab:families[norm(t)].append(t)
status=np.full((len(ids),len(ids)),3,dtype=np.uint8)
for fam in families.values():
    for a in fam:
        for b in fam:
            k=rule(a,b);status[ids[a],ids[b]]=0 if a==b else 2 if k=='compound' else 1
def process(g,sub,n,reverse=False):
    windows=[]
    for row in sub:
        t=row['tokens']
        for i in range(len(t)-n+1):
            x=t[i:i+n]
            windows.append((row,i,x[::-1] if reverse else x,i==0,i+n==len(t)))
    suffix=defaultdict(list);pools=defaultdict(list)
    for i,(r,j,x,start,end) in enumerate(windows):
        suffix[tuple(map(norm,x[1:]))].append(i)
        pools[r['page_id'],x[1],start,end].append(i)
    pairs=[(a,b) for vs in suffix.values() for a,b in combinations(vs,2)
           if windows[a][0]['physical_bifolio']!=windows[b][0]['physical_bifolio']
           and (g!='Q20_vs_other_B' or (windows[a][0]['quire_code']=='T')!=(windows[b][0]['quire_code']=='T'))]
    ia,ib=np.array(pairs,dtype=int).reshape(-1,2).T
    tokens=np.array([[ids[t] for t in w[2]] for w in windows])
    st=status[tokens[ia,1:],tokens[ib,1:]]
    # Only draws affecting eligible comparisons needed. Use random ranks within each bin.
    relevant=set(ia)|set(ib)
    var=np.tile(tokens[:,0].astype('uint16'),(draws+1,1))
    movable=0
    for pool in pools.values():
        if len(set(tokens[pool,0]))>1:
            movable+=len(pool)
            if relevant.intersection(pool):
                var[1:,pool]=rng.permuted(var[1:,pool],axis=1)
    a=status[var[:,ia],var[:,ib]]
    sa=np.sum(st==0,axis=1)
    direct=(st.max(axis=1)<=1)
    if reverse:
        tests={'strict_context':sa==n-1,'anchored_context':(sa>=1)&(sa<n-1)&direct,'broad_context':sa<n-1}
        hits={k:(a==0)&m for k,m in tests.items()}
    else:
        hits={'strict':(sa==n-1)&(a==0),
              'anchored':(direct&(a<=1)&(sa+(a==0)>=1)&(sa+(a==0)<n)),
              'broad_all':(a<=2)}
    for name,m in hits.items():
        counts=m.sum(axis=1)
        out.append(dict(sample=g,n=n,metric=name,windows=len(windows),mobile_windows=movable,
           context_pairs=int(tests[name].sum()) if reverse else '',observed=counts[0],
           mean=round(counts[1:].mean(),4),p025=int(np.quantile(counts[1:],.025,method='nearest')),
           p975=int(np.quantile(counts[1:],.975,method='nearest')),at_least_observed=int((counts[1:]>=counts[0]).sum()),draws=draws,
           hits_all_draws=int(m.all(axis=0).sum()),variable_pairs_sampled=int((m.any(axis=0)&~m.all(axis=0)).sum())))
    if not reverse:
        for k in np.where(hits['broad_all'][0])[0]:
            r,i,x,*_=windows[ia[k]];s,j,y,*_=windows[ib[k]]
            rel=[rule(p,q) for p,q in zip(x,y)]
            group='strict' if x==y else 'anchored' if hits['anchored'][0,k] else 'loose_only'
            def details(r,i,x,letter):
                d={'sheet':r['physical_bifolio'],'line':r['locus_id'],'start':i+1,'text':' '.join(x),
                    'raw_row_plain':clean.get(r['locus_id'])=='.'.join(r['tokens']),
                    'next':next(iter(r['tokens'][i+n:]),'')}
                return {letter+'_'+key:v for key,v in d.items()}
            examples.append(dict(sample=g,n=n,group=group,edits=' '.join(rel),**details(r,i,x,'a'),**details(s,j,y,'b')))
for g,test in [('Q20',lambda r:r['quire_code']=='T'),('other_B',lambda r:r['quire_code']!='T' and r['currier_language']=='B'),('A',lambda r:r['currier_language']=='A')]:
    sub=[r for r in lines if test(r) and not r['drawing_boundaries']]
    print(g,len(sub),len({r['physical_bifolio'] for r in sub}),flush=True)
    freq=Counter(t for r in sub for t in r['tokens'])
    for typ in ['kt','chsh','e','i','qo','compound']:
        pairs=[(a,b) for fam in families.values() for a,b in combinations(fam,2) if a in freq and b in freq and rule(a,b)==typ]
        top=sorted(pairs,key=lambda z:-min(freq[z[0]],freq[z[1]]))[:3]
        rules.append(dict(sample=g,rule=typ,types=len(pairs),examples=' | '.join(f'{a} {freq[a]} / {b} {freq[b]}' for a,b in top)))
    for n in range(3,7):process(g,sub,n)
    process(g,sub,4,True)
sub=[r for r in lines if r['currier_language']=='B' and not r['drawing_boundaries']]
for n in range(3,7):process('Q20_vs_other_B',sub,n)
process('Q20_vs_other_B',sub,4,True)
save('Readings.csv',records)
save('Results.csv',out);save('Witnesses.csv',examples);save('Rules.csv',rules)
