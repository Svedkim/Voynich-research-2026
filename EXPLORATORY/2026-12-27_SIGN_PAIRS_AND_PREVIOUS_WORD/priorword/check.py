"""Check held-out predictions independently with explicit train/test splits.
Use a corpus pack as argv[1]. Optionally provide the directory containing the sheet study's hand1.py as argv[2].
"""
from previous import *
def get(filename):
    with (out/filename).open() as inp:return list(csv.DictReader(inp))
table={(r['source'],r['subset'],r['sheet']):r for r in get('nested_folds.csv')}
results=[]
def verify(src,mode,rows):
    buckets=defaultdict(lambda:defaultdict(list))
    for q in sorted({r[0] for r in rows}):
        train=[r for r in rows if r[0]!=q]
        test=[r for r in rows if r[0]==q]
        co=Counter();ct=Counter();known=set()
        def contexts(a):
            y=a[-1]; t=a[-2] if len(a)>1 else '#'
            return [(y,),(y,t),(y,len(a)),(y,len(a),t)]
        types=Counter()
        for *_,a,b in train:
            known.add((a,b));types.update([a,b])
            for ctx in [()]+contexts(a):
                co[ctx,b[0]]+=1
                ct[ctx]+=1
        top=set(sorted(types,key=lambda t:(-types[t],t))[:30])
        row=table[src,mode,q]
        pred=[];fixed=[]
        for *_,a,b in test:
            yy=b[0];last,pen,lg,both=contexts(a)
            def prob(ctx,n,p):
                if n=='omit':return p
                return (co[ctx,yy]+int(n)*p)/(ct[ctx]+int(n))
            base=prob(last,16,(co[(),yy]+.5)/(len(train)+16))
            pp=prob(pen,row['pen_alpha'],base)
            ll=prob(lg,row['len_alpha'],base)
            ex=prob(both,row['extra_alpha'],ll)
            scores=[math.log2(pp/base),math.log2(ll/base),math.log2(ex/ll)]
            pred.append(scores)
            fixed.append(math.log2(prob(pen,32,base)/base))
            for name in ['all','seen' if (a,b) in known else 'novel','top30' if top.intersection((a,b)) else 'other']:
                buckets[name][q].append(scores)
        for name,arr in zip(['pen_gain','len_gain','extra_gain'],zip(*pred)):
            assert abs(sum(arr)/len(arr)-float(row[name]))<1e-9
        ref=next(r for r in bysheet if r['source']==src and r['variant']==mode and r['sheet']==q)
        assert abs(sum(fixed)/len(fixed)-float(ref['penultimate']))<1e-9
    for kind,group in sorted(buckets.items()):
        scores=[v for a in group.values() for v in a]
        p,l,e=[sum(z)/len(z) for z in zip(*scores)]
        results.append(dict(source=src,variant=mode,scope=kind,n=len(scores),sheets=len(group),pen_gain=p,len_gain=l,extra_gain=e))
bysheet=get('sheets.csv')
for src in ['ZL3b-n','IT2a-n']:
    P=words(src)
    if len(sys.argv)>2:
        sys.path.insert(0,sys.argv[2]);import hand1
        orig,sheets=hand1.read(src)
        for p,s,L in P:
            assert s==sheets[p]
            check=[]
            for opener,w,sep in L:
                usable=[]
                for i,z in enumerate(w):
                    if not i or i==len(w)-1 or '|' in sep[i]+sep[i+1] or {'?','*'}.intersection(z):continue
                    z=normal(z)
                    if len(z)>=3:usable.append(z)
                check.append((opener,usable))
            assert check==orig[p],p
        assert len(P)==len(orig)==95
        print(src,'verified normalized groups for',len(P),'pages')
    for mode in ['raw','interior']:
        R=pairset(P,mode)
        S=[(a[-2] if len(a)>1 else '#',a[-1],b[0]) for *_,a,b in R]
        x=Counter(S);w=Counter(u[1] for u in S);y=Counter(u[:2] for u in S);z=Counter(u[1:] for u in S)
        cmi=sum(math.log2(x[k]*w[k[1]]/(y[k[:2]]*z[k[1:]])) for k in S)/len(S)
        first=next(t for t in get('reference.csv') if t['source']==src and t['variant']==mode and t['metric']=='cmi')
        assert abs(float(first['observed'])-cmi)<1e-9
        verify(src,mode,R)
        print(src,mode,'CMI and fixed plus nested predictions checked across 24 sheets')
save('strata',results)
