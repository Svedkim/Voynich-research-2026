"""Run python3 challenge.py /path/to/project_sources. Uses only the standard library."""
import csv, json, re, sys, runpy, tempfile, hashlib, collections
from pathlib import Path
ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2] / 'project_sources'
def source(n): return next(ROOT.glob(f'{n:02}-*'))
z={r['locus_id']:r for r in map(json.loads,source(1).read_text().splitlines())}
Q={k for k,r in z.items() if r['quire_code']=='T'}
pack=source(4).read_bytes()
def readings():
    parse=runpy.run_path(str(source(5)))['parse']
    for name,sha,n in re.findall(rb'===== BEGIN SOURCE: (.*?\.txt) =====\nSHA256: (\w+)\nBYTES: (\d+)\n\n',pack):
        start=pack.index(b'BYTES: '+n+b'\n\n',pack.index(name))+len(n)+9
        raw=pack[start:start+int(n)]
        assert hashlib.sha256(raw).hexdigest()==sha.decode(), (raw[:50],raw[-50:])
        with tempfile.TemporaryDirectory() as d:
            tmp=Path(d)/name.decode()
            tmp.write_bytes(raw)
            obj=parse(tmp)
        d={x['locus_id']:x['raw_text'] for p in obj['pages'].values() for x in p['loci'] if x['locus_type'] in {'P0','P1','Pc','Pr'}}
        yield name.decode().split('.')[0],d
R=dict(readings())
def tokens(s, split=False, alt=0, strip=False):
    s=re.sub('<[!@].*?>|<[%$]>','',s).replace('<->','.').replace('<~>','.')
    s=re.sub(r'\[([^\]]*)\]',lambda m:m[1].split(':')[alt],s)
    s=s.replace(',', '.' if split else '')
    if strip: s=s.replace('{','').replace('}','')
    return [w for w in s.split('.') if w]
def norm(w): return re.sub(r"@\d\d\d;|\?","x",w).replace("'","")
B={k:x['tokens'] for k,x in z.items()}
Z=R['ZL3b-n']
assert {k:[norm(w) for w in tokens(t,strip=True)] for k,t in Z.items()}==B
cases={'Step4A':B}
for name,D in R.items():
    for split in [False,True]:
        cases[name+('_split' if split else '_join')]={k:tokens(t,split) for k,t in D.items()}
cases['ZL_last']={k:[norm(w) for w in tokens(t,alt=-1,strip=True)] for k,t in Z.items()}
cases['ZL_split']={k:[norm(w) for w in tokens(t,True,strip=True)] for k,t in Z.items()}
cases['ZL_mask']={k:[norm(w) if not re.search(r'\?|@\d\d\d;',w) else None for w in tokens(t,strip=True)] for k,t in Z.items()}
def windows(D,n,cuts=False):
    d=collections.defaultdict(list)
    for k,t in D.items():
        for i in range(len(t)-n+1):
            w=tuple(t[i:i+n])
            if None in w or cuts and any(i<b['token_index_after_boundary']<i+n for b in z[k]['drawing_boundaries']): continue
            d[w].append((k,i+1))
    return d
def pairs(w3):
    p=collections.defaultdict(list)
    for w,occ in w3.items():
        p[w[:2]].extend((l,i,w[2]) for l,i in occ)
    return {w:v for w,v in p.items() if len(v)==2}
def reps(w): return {k:v for k,v in w.items() if len(v)>=2}
def metrics(name,scope,D,cuts=False):
    w3=windows(D,3,cuts)
    w4=windows(D,4,cuts)
    r3=reps(w3);r4=reps(w4)
    p=pairs(w3)
    correct=[v for v in p.values() if v[0][2]==v[1][2]]
    interior=[v for v in p.values() if z[v[0][0]]['page_id']!=z[v[1][0]]['page_id']
              and all(i+2<len(D[k]) for k,i,_ in v)]
    return dict(
        reading=name, scope=scope, loci=len(D), groups=sum(map(len,D.values())),
        windows3=sum(map(len,w3.values())), types3=len(w3), repeated3=len(r3),
        repeated3_distinct_lines=sum(len({k for k,i in v})>1 for v in r3.values()),
        repeated3_touch_Q20=sum(any(l in Q for l,i in v) for v in r3.values()),
        repeated3_only_Q20=sum(all(l in Q for l,i in v) for v in r3.values()),
        pairs_two=len(p), same_next=len(correct),
        same_next_distinct_pages=sum(z[l]['page_id']!=z[m]['page_id'] for (l,*_),(m,*_) in correct),
        pairs_distinct_pages_both_C_nonfinal=len(interior),
        hits_distinct_pages_both_C_nonfinal=sum(v[0][2]==v[1][2] for v in interior),
        windows4=sum(map(len,w4.values())), repeated4=len(r4),
        repeated5=len(reps(windows(D,5,cuts))))

def write(name,rows):
    with Path(__file__).with_name(name+'.csv').open('w',encoding='utf-8',newline='') as fp:
        c=csv.DictWriter(fp,fieldnames=rows[0],lineterminator='\n')
        c.writeheader()
        c.writerows(rows)

def q20(D): return {k:v for k,v in D.items() if k in Q}
def restrict(D,ids): return {k:v for k,v in D.items() if k in ids}
def locs(v):return ' | '.join(f'{k}:{i}' for k,i,*_ in v)
def main():
    common=set.intersection(*(set(d) for d in R.values()))
    assert set(B)-common=={'f106r.29,+P0'}
    base=pairs(windows(q20(B),3))
    assert len(base)==246 and sum(v[0][2]==v[1][2] for v in base.values())==3
    reg={w:dict(AB=' '.join(w),locus1=v[0][0],start1=v[0][1],C1=v[0][2],locus2=v[1][0],start2=v[1][1],C2=v[1][2],
                both_C_final=int(all(i+2==len(B[k]) for k,i,c in v)),
                same_page=int(z[v[0][0]]['page_id']==z[v[1][0]]['page_id']),
                same_sheet=int(z[v[0][0]]['physical_bifolio']==z[v[1][0]]['physical_bifolio'])) for w,v in base.items()}
    metrics_rows=[]; examples=[]; support=[]
    base3=reps(windows(B,3))
    assert len(base3)==95 and len(reps(windows(q20(B),3)))==14
    reg3={w:dict(ABC=' '.join(w),loci=locs(v),within_Q20=sum(l in Q for l,i in v)>=2) for w,v in base3.items()}
    for name,D in list(cases.items())+[('ZL_stop_drawing',B),('ZL_common',restrict(B,common))]:
        cut=name=='ZL_stop_drawing'
        for scope,d in [('all',D),('Q20',q20(D))]:
            metrics_rows.append(metrics(name,scope,d,cut))
        w4=reps(windows(D,4,cut))
        for w,v in w4.items(): examples.append(dict(reading=name,n=4,scope='all_repeated',text=' '.join(w),loci=locs(v)))
        p=pairs(windows(q20(D),3,cut))
        for w,v in p.items():
            if v[0][2]==v[1][2]: examples.append(dict(reading=name,n=3,scope='Q20_AB_twice_hit',text=' '.join(w+(v[0][2],)),loci=locs(v)))
        for w,v in base.items():
            a=p.get(w)
            same=a and sorted(l for l,i,c in a)==sorted(l for l,i,c in v)
            reg[w][name]=('hit' if a[0][2]==a[1][2] else 'miss') if same else '-'
        r3=reps(windows(D,3,cut))
        q20_retained=0
        for w,v in base3.items():
            counts=collections.Counter(k for k,i in r3.get(w,[]))
            shared=counts & collections.Counter(k for k,i in v)
            reg3[w][name]=int(sum(shared.values())>=2)
            q20_retained+=sum(n for k,n in shared.items() if k in Q)>=2
        if name.startswith('GC'): # no cross-alphabet string comparison
            for row in [*reg.values(),*reg3.values()]: row[name]='NA'
            continue
        support.append(dict(reading=name,AB_same_two_loci=sum(row[name]!='-' for row in reg.values()),
                            AB_still_two_and_hit=sum(row[name]=='hit' for row in reg.values()),
                            AB_original_hits_still_hit=sum(row[name]=='hit' and row['Step4A']=='hit' for row in reg.values()),
                            ABC_retained=sum(row[name] for row in reg3.values()),
                            ABC_Q20_retained=q20_retained))
    assert all(m['repeated5']==0 and not (m['scope']=='Q20' and m['repeated4']) for m in metrics_rows)
    write('Sensitivity',metrics_rows)
    write('Witnesses',examples)
    write('Support',support)
    write('Two_opportunities',list(reg.values()))
    write('Repeated_triples',list(reg3.values()))
if __name__=='__main__':main()
