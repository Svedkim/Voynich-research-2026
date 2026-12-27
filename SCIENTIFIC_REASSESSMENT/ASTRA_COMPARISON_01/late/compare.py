"""Independent structural checks. Run with the supplied transliteration pack path."""
from pathlib import Path
from collections import defaultdict,Counter
import sys,re,csv,random,statistics
pack=Path(sys.argv[1]).read_text(encoding='utf-8')
def source(name):
    return pack.split('===== BEGIN SOURCE: '+name+'.txt =====')[1].split('===== END SOURCE')[0].splitlines()
def stream(name,join=False):
    pending=False
    ended=False
    for s in source(name):
        if re.match(r'^# (?:Light|Dark)(?:ish)? star',s):
            pending=True
        if re.match(r'^<f[^.>]+>',s):
            hdr=dict(re.findall(r'\$(\w)=(.)',s))
            pending=False
        loc=re.match(r'^<(f[^.>]+)\.(\d+),.P.>\s*(.*)',s)
        if loc:
            fol,n,t=loc.groups()
            if (m:=re.search('<@H=(.)>',t)): hdr['H']=m[1]
            raw=re.sub(r'<(?!->)[^>]*>','',t).replace('<->','.').replace(',', '' if join else '.')
            ts=tuple(filter(None,raw.split('.')))
            yield fol+'.'+n, hdr.copy(), pending, '<%>' in t or ended, ts
            ended='<$>' in t
            pending=False
def write(name,cols,rows):
    with Path(__file__).with_name(name+'.tsv').open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split());w.writerows(rows)
def windows(ts,k):
    return zip(*(ts[i:] for i in range(k)))
data={'ZL':list(stream('ZL3b-n')), 'IT':list(stream('IT2a-n')), 'ZL_join':list(stream('ZL3b-n',True))}
def groups(rows):
    last=None
    b,s={},{}
    for loc,hdr,star,para,ts in rows:
        fol=loc.split('.')[0]
        if hdr.get('I')=='B' and hdr['H']=='2':
            if fol!=last or para: bg=loc
            b[loc]=bg
        if hdr.get('Q')=='T' and hdr['H']=='3':
            if fol!=last or star: sg=loc if star else None
            if not sg: continue
            s[loc]=sg
        last=fol
    return b,s
b,s=groups(data['ZL'])
def idx(rows,k):
    d=defaultdict(list)
    for loc,h,_,_,ts in rows:
        for i,g in enumerate(windows(ts,k)):
            d[g].append((loc,i))
    return d
def cross(rows):
    b,_=groups(rows)
    T=idx(rows,3)
    return {(B,S,t) for t,A in T.items() for B in {b[l] for l,_ in A if l in b} for S in {s[l] for l,_ in A if l in s}}
def ending(rows):
    pairs=[]
    for loc,h,_,_,ts in rows:
        z=[t for t in ts if t in ('qokain','qokaiin','dain','daiin')]
        pairs.extend((loc,l,r,int(l[3:]==r[1:])) for l,r in windows(z,2) if l.startswith('q') and r.startswith('d'))
    return pairs
def samples(v,d,reps=499):
    bath,_=groups(d)
    rng=random.Random(568)
    T=idx(d,3)
    weight={g:len({bath[l] for l,i in A if l in bath}) for g,A in T.items()}
    lines=[(s[l],ts) for l,h,_,_,ts in d if l in s and len(ts)>=3]
    by=defaultdict(list)
    for e,ts in lines:
        for a,m,z in windows(ts,3):
            by[e.split('.')[0],m].append((e,a,z))
    strata=[]
    for (_,m),events in by.items():
        prev=[(e,a,m) for e,a,z in events]
        succ=[z for e,a,z in events]
        if any(weight.get((a,m,z)) for e,a,m in prev for z in set(succ)):
            strata.append((prev,succ))
    for kind in ('words','blocks','adjacency'):
        counts=[]
        for _ in range(reps):
            found=set()
            if kind=='adjacency':
                for prev,succ in strata:
                    rng.shuffle(succ)
                    for (e,a,m),z in zip(prev,succ):
                        if weight.get((a,m,z)):found.add((e,(a,m,z)))
            else:
                for e,ts in lines:
                    if kind=='words':
                        z=list(ts)
                        rng.shuffle(z)
                    else:
                        i=rng.randrange(2)
                        blocks=[ts[j:j+2] for j in range(i,len(ts),2)]
                        if i: blocks.append(ts[:1])
                        rng.shuffle(blocks)
                        z=sum(blocks,())
                    for g in windows(z,3):
                        if weight.get(g): found.add((e,g))
            counts.append(sum(weight[g] for e,g in found))
        obs=len(cross(d))
        yield (v,kind,obs,reps,round(statistics.mean(counts),3),sorted(counts)[12],sorted(counts)[486],(1+sum(x>=obs for x in counts))/(1+reps))
def evidence(v,d):
    by={l:t for l,h,_,_,t in d}
    D=idx(d,3)
    pairs=idx(d,2)
    contexts=lambda w:{(a,c) for (a,m,c) in D if m==w}
    hits=lambda w:','.join(l for l,i in D[tuple(w.split())]) or '-'
    yield (559,v,'ends of f111r.28 and f111v.3',' | '.join(' '.join(by[l][-2:]) for l in ['f111r.28','f111v.3']))
    yield (560,v,'qotain followers f111v.20',' '.join(t for m,t in windows(by['f111v.20'],2) if m=='qotain'))
    yield (560,v,'ar ain ar alam at f104r.20',int(('ar','ain','ar','alam') in windows(by['f104r.20'],4)))
    yield (561,v,'oteedy okedy chedy',hits('oteedy okedy chedy'))
    yield (561,v,'common flanks of okedy and oteedy',len(contexts('okedy')&contexts('oteedy')))
    yield (562,v,'common flanks of otedy and oteedy',str(sorted(contexts('otedy')&contexts('oteedy'))))
    for mid in ('chedy','otedy','oteedy'):
        frame='qokan '+mid+' qotain'
        yield (562,v,frame,hits(frame))
    p=ending(d)
    yield (564,v,'qok→d same ending',str(sum(x[-1] for x in p))+'/'+str(len(p)))
    for k in [('cheey','chey'),('chey','cheey')]:
        yield (565,v,' '.join(k),' | '.join(l+' '+ ' '.join(by[l][i-1:i+3]) for l,i in pairs[k]) or '-')
    for a,c in [('qokaiin','qokain'),('qokain','qotain')]:
        yield (566,v,a+' _ '+c,' | '.join(sorted(l+' '+m for (x,m,z),events in D.items() if (x,z)==(a,c) for l,_ in events)))
    yield (567,v,'shedy qotain oteedy',hits('shedy qotain oteedy'))
    g=[by[l] for l in ['f79r.'+str(i) for i in range(39,45)]]
    h=[by[l] for l in ['f108v.'+str(i) for i in range(30,34)]]
    common=lambda rows:{p for ts in rows for p in windows(ts,2)}
    yield (568,v,'other shared pairs f79r.39–44 and f108v.30–33',str(sorted((common(g)&common(h))-{('shedy','qotain'),('qotain','oteedy')})))
def addresses(d):
    b2,_=groups(d)
    T=idx(d,3)
    return {(l,r,t):(b2[l],s[r]) for t,A in T.items() for l,i in A if l in b2 for r,j in A if r in s}
if __name__=='__main__':
    write('checks','study version test result',[r for v,d in data.items() for r in evidence(v,d)])
    write('endings','version line left right equal',[(v,*r) for v,d in data.items() for r in ending(d)])
    A=[addresses(d) for d in data.values()]
    write('triples','bath_line star_line triple ZL_starts IT_starts ZL_join_starts',[(l,r,' '.join(t),*[' '.join(a.get((l,r,t),('-',))) for a in A]) for l,r,t in sorted(set.union(*(set(a) for a in A)))])
    print('entry matches',len(set.intersection(*(cross(d) for d in data.values()))))
    print('line matches',len(set.intersection(*(set(a) for a in A))))
    write('controls','reading randomization observed trials mean q025 q975 upper_tail', [r for v,d in data.items() for r in samples(v,d)])
    common=set.intersection(*(set(a) for a in A))
    print('types across all three',len({t for l,r,t in common}))
    overlap=[]
    for l,r,t in sorted(common):
        for m,u,w in sorted(common):
            if not (l==m and u!=r and t[1:]==w[:2]): continue
            four=t+(w[-1],)
            if all(any(loc==l for loc,_ in idx(d,4)[four]) for d in data.values()):
                overlap.append((l,' '.join(four),r,u))
    write('overlap','bath_line four first_three_star_line last_three_star_line',overlap)
    assert [len(cross(d)) for d in data.values()]==[30,23,16]
    assert len(set.intersection(*(cross(d) for d in data.values())))==11 and len(common)==13
