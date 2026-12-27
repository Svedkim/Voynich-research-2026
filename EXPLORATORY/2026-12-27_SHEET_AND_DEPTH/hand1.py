"""Independent Hand 1 reconstruction. python hand1.py path/to/voynich_transliteration_corpus_pack_v1.txt
No other hand scored. Compare published summaries with the author's RESULTAT.json.
"""
import csv,sys,re,math,hashlib
from statistics import mean
from itertools import combinations,product,permutations
from pathlib import Path
from collections import Counter,defaultdict
from functools import cache
out=Path(__file__).resolve().parent
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
H=dict(zip('ABCDEFG',['234','123','1234','134','34','24','134']))
our={q+i for q in H for i in H[q]}
def read(name):
    txt=raw.decode().split('===== BEGIN SOURCE: '+name+'.txt =====')[1].split('===== END SOURCE:')[0]
    pages={};sheet={};hand=None;hands=defaultdict(set)
    for line in txt.splitlines():
        hdr=re.match(r'^<(f[^.>]+)>',line)
        if hdr:
            p=hdr[1];info=dict(re.findall(r'\$(\w)=([^ >]+)',line))
            s=info.get('Q','?')+info.get('B','?');hand=info.get('H')
            take=info.get('I')=='H' and not s.startswith('T') and s!='M1'
            continue
        loc=re.match(r'^<(f[^.>]+)\.\d+,.(..)>(.*)',line)
        if not loc or not take:continue
        line=loc[3];override=re.search(r'<@H=(.)>',line)
        if override:hand=override[1]
        if loc[2]!='P0':continue
        hands[p].add(hand)
        if hand!='1':continue
        sheet[p]=s
        start='<%>' in line
        t=re.sub(r'<[-~]>','|',line)
        t=re.sub(r'<[^>]*>','',t)
        t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)
        t=re.sub(r'@\d+;','*',t)
        tokens=[];bar=set()
        for x in re.split(r'([.,|])',t):
            if x=='|':bar.add(len(tokens));continue
            w=tuple(re.findall('c[tkpf]h|ch|sh|[a-z*?]',re.sub(r"[{}'\s]","",x)))
            if w:tokens.append(w)
        if not tokens:continue
        words=[]
        for i,w in enumerate(tokens[1:-1],1):
            if i in bar or i+1 in bar or {'*','?'}.intersection(w):continue
            if w[:2]==('q','o'):w=w[1:]
            if len(w)>=3:words.append(w)
        pages.setdefault(p,[]).append((start,words))
    pages={p:v for p,v in pages.items() if hands[p]=={'1'}}
    return pages,{p:sheet[p] for p in pages}
def save(name,data):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=data[0],lineterminator='\n');w.writeheader()
        for r in data:w.writerow({k:round(v,10) if type(v)==float else v for k,v in r.items()})
parts=[];result=[];details=[];tr=[];order=[];cross=[]
def run(name,method='pairs',omit=''):
    pages,sheet=read(name);pages={p:l for p,l in pages.items() if sheet[p][0]!=omit}
    F=defaultdict(list);S=defaultdict(list)
    mult={};C=defaultdict(Counter);D=defaultdict(Counter);M=defaultdict(Counter);G=Counter()
    for p,lines in pages.items():
        if re.fullmatch(r'f\d+[rv]',p):
            leaf=int(p[1:-1]);F[leaf].append(p)
            if leaf not in S[sheet[p]]:S[sheet[p]].append(leaf)
        for j,(start,words) in enumerate(lines):
            role=0 if start else (2 if j==len(lines)-1 or lines[j+1][0] else 1)
            for w in words:
                padded=('^',)+w+('$',)
                items=[w] if method in ('words','exact') else list(zip(padded,padded[1:]))
                if method=='exact':mult[w]=Counter(zip(padded,padded[1:]))
                C[p].update(items);M[p][role]+=len(items);D[p,role].update(items);G.update(items)
    wt={w:n**(-.5) for w,n in G.items()}
    if method=='exact':
        total=Counter()
        for w,bigrams in mult.items():
            for b,freq in bigrams.items():total[b]+=G[w]*freq
        wt={w:sum(freq*freq/math.sqrt(total[b]) for b,freq in bigrams.items()) for w,bigrams in mult.items()}
        # Each word contributes len(w)+1 pieces to paragraph reference mass.
        for p in pages:
            for o in range(3):
                M[p][o]=sum((1+len(w))*n for w,n in D[p,o].items())
    def dot(a,b):return sum(x*b[w]*wt[w] for w,x in a.items() if w in b)
    @cache
    def background(skip):
        L=[Counter(),Counter(),Counter()]
        for p in pages:
            if sheet[p] not in skip:
                for o in range(3):L[o].update(D[p,o])
        return [{k:v/sumN for k,v in l.items()} for l in L for sumN in [sum((1+len(w))*n for w,n in l.items()) if method=='exact' else sum(l.values())]]
    @cache
    def expected(p,skip):
        return [dot(C[p],b) for b in background(skip)]
    @cache
    def compare(a,b,skip=()):
        x=y=z=0
        for p,q in product(F[a],F[b]):
            if p==q:continue
            x+=dot(C[p],C[q])
            e=expected(p,skip or tuple(sorted({sheet[p],sheet[q]})))
            y+=sum(e[o]*k for o,k in M[q].items())
            z+=sum(M[q].values())
        return (x,y,z)
    def sid(a):return sheet[F[a][0]]
    for opt in (['published','shared','common','outside','mirror'] if not omit else ['published']):
        data=[]
        for a in sorted(F):
            s=sid(a)
            if opt in ('shared','common','outside') and s not in our:continue
            other=[b for b in S[s] if b!=a]
            if len(other)!=1 or abs(other[0]-a)==1:continue
            near=[b for b in (a-1,a+1) if b in F and sid(b)[0]==s[0] and sid(b)!=s and (opt not in ('shared','common','outside') or sid(b) in our)]
            if not near:continue
            skip=()
            if opt=='common':skip=tuple(sorted({s}|{sid(b) for b in near}))
            if opt=='outside':skip=tuple(sorted({v for v in sheet.values() if v[0]==s[0]}))
            if opt=='mirror':
                mir=[f for b in near for f in S[sid(b)] if f!=b]
                if len(mir)!=len(near):continue
                other,near=near,mir
            items=[]
            for B in [other,near,[a]]:
                items.append([sum(z) for z in zip(*(compare(a,b,skip) for b in B))])
            m,n=items[0][2],items[1][2]
            if min(m,n)==0:continue
            w=m*n/(m+n)
            V=[w*v/z if z else 0. for x,y,z in items for v in (x,y)]
            data.append((s,V))
            if not omit or method!='words':details.append(dict(source=name,method=method,sample=opt,omit=omit,sheet=s,folio=a,first=' '.join(map(str,other)),second=' '.join(map(str,near)),**dict(zip(['obs1','exp1','obs2','exp2','obs_rev','exp_rev'],V))))
        def calc(leave=''):
            v=[sum(z) for z in zip(*(V for s,V in data if s!=leave))]
            x,y,r=[v[i]/v[i+1] for i in (0,2,4)]
            return x,y,r,x/y,x-1-.5*(r-1)
        vals=calc();sheets=sorted(set(s for s,V in data))
        jks=[math.log(calc(s)[3]) for s in sheets]
        n=len(sheets);half=2.201*math.sqrt((n-1)/n*sum((x-mean(jks))**2 for x in jks)) if n==12 else None
        result.append(dict(source=name,method=method,sample=opt,omit=omit,pages=len(pages),sheets=n,leaves=len(data),first=vals[0],second=vals[1],reverse=vals[2],R=vals[3],P=vals[4],lo=vals[3]*math.exp(-half) if half else None,hi=vals[3]*math.exp(half) if half else None))
    if omit or method=='exact':return
    # Equal weight per depth pair within each focal gathering. Same outside reference for all four cells.
    @cache
    def cell(q,r,i,j):
        skip=tuple(sorted({v for v in sheet.values() if v[0] in (q,r)}))
        a=min(S[q+i]);b=max(S[r+j])
        assert len(S[q+i])==len(S[r+j])==2
        u,v,_=compare(a,b,skip);x,y,_=compare(b,a,skip)
        return (u/v+x/y)/2
    def delta(q,r,i,j,k,l):return (cell(q,r,i,k)+cell(q,r,j,l)-cell(q,r,i,l)-cell(q,r,j,k))/2
    for drop in ['']+list(H):
        for sample in ['all','adjacent','no_centres']:
            A=[]
            for q,d in H.items():
                if q==drop:continue
                for i,j in combinations(d,2):
                    if sample=='adjacent' and int(j)-int(i)!=1 or sample=='no_centres' and j=='4':continue
                    donors=[r for r,e in H.items() if r!=q and r!=drop and i in e and j in e]
                    if not donors:continue
                    a=delta(q,q,i,j,i,j);b=mean(delta(q,r,i,j,i,j) for r in donors)
                    A.append((2/(len(d)-1),a,b))
                    if not drop and sample=='all':cross.append(dict(source=name,method=method,q=q,i=i,j=j,local=a,transfer=b))
            a,b=[sum(z[0]*z[i] for z in A)/sum(z[0] for z in A) for i in (1,2)]
            tr.append(dict(source=name,method=method,sample=sample,omit=drop,pairs=len(A),local=a,transfer=b,diff=a-b))
    opts=[]
    for q,d in H.items():
        values=[]
        for p in permutations(d) if len(d)>2 else [d]:
            z={i:int(k)-mean(map(int,d)) for i,k in zip(d,p)}
            values.append(len(d)/(len(d)-1)*sum(z[i]*z[j]*cell(q,q,i,j) for i,j in product(d,repeat=2))/sum(x*x for x in z.values()))
        opts.append(values)
    vals=[sum(t)/20 for t in product(*opts)]
    order.append(dict(source=name,method=method,linear=vals[0],ordering_mean=mean(vals),placements=len(vals),upper=sum(x>=vals[0]-1e-10 for x in vals)))
if __name__=="__main__":
    for name in ['ZL3b-n','IT2a-n']:
        for mode in ['pairs','words','exact']:
            run(name,mode)
            for q in 'ABCDEG':run(name,mode,q)
    for name in ['ZL3b-n','IT2a-n']:
        for o in ['']+list('ABCDEG'):
            for opt in (['published'] if o else ['published','shared','common','outside','mirror']):
                def part(mode):
                    L=[z for z in details if z['source']==name and z['sample']==opt and z['method']==mode and z['omit']==o]
                    return [sum(z[k] for z in L) for k in ('obs1','exp1','obs2','exp2')]
                a,b,c,d=part('pairs');e,f,g,h=part('exact')
                R=a*d/(b*c)
                same=((e-f)/b-(g-h)/d)/(c/d)
                other=(((a-e)-(b-f))/b-((c-g)-(d-h))/d)/(c/d)
                assert abs(R-1-same-other)<1e-10 and min(a-e,b-f,c-g,d-h)>0
                parts.append(dict(source=name,sample=opt,omit=o,R=R,exact_component=same,other_component=other,
                                  share=same/(R-1),different_only_R=(a-e)*(d-h)/((b-f)*(c-g)),same_only_R=e*h/(f*g)))
    save('decomposition',parts)
    save('hand1',result);save('hand1_leaves',details);save('hand1_transfer',tr);save('hand1_order',order);save('hand1_depths',cross)
