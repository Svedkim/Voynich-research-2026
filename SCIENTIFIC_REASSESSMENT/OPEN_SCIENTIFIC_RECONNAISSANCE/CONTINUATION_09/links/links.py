"""python links.py PACK  --  outputs in working directory"""
from collections import defaultdict,Counter
import csv, hashlib,re,sys,itertools
from pathlib import Path
pack=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
blocks=pack.decode().split('===== BEGIN SOURCE: ')[1:6]
meta={}
for line in blocks[0].splitlines():
    if m:=re.match(r'<(f\d+[rv])>.*?\$Q=(\S+).*?\$B=(\S+)',line):
        meta[m[1]]=m[2],m[2]+m[3]
# Only complete ordinary four-page sheets with simple page IDs on both leaves.
sg=defaultdict(set)
for p,(q,s) in meta.items():sg[s].add(p)
valid={s for s,ps in sg.items() if len(ps)==4 and len({p[:-1] for p in ps})==2}
def output(fn,header,data):
    with open(fn+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(data)
def runs(block,mode):
    for line in block.splitlines():
        m=re.match(r'<(f\d+[rv])\.(\d+),.P0>\s+(.+)',line)
        if not m:continue
        p,y,s=m.groups()
        if p not in meta or meta[p][1] not in valid:continue
        if mode=='split':s=s.replace(',','.')
        if mode=='join':s=s.replace(',','')
        s=s.strip().removeprefix('<%>').removesuffix('<$>')
        for j,segment in enumerate(s.split('<->')):
            yield p,int(y),j,segment.split('.')
def build(block,mode):
    pairs=defaultdict(list)
    triples=[]
    for p,y,j,w in runs(block,mode):
        q,s=meta[p]
        for n in [2,3]:
            for i in range(len(w)-n+1):
                g=tuple(w[i:i+n])
                if not all(re.fullmatch('[a-zA-Z0-9]+',x) for x in g):continue
                z=(p,s,f'{p}.{y}',j+1,i+1,g)
                if n==2:pairs[q,g].append(z)
                else:triples.append(z)
    return pairs,triples
rows=[];counts=[];focus=[];edges=[];adj=[];single=[];rivals=[]
def offsets(block,mode,pairs):
    d={}
    for p,y,j,w in runs(block,mode):
        if meta[p][0]=='C':d[f'{p}.{y}']=(j+1,w)
    def right(v):
        p,s,loc,j,i,g=v
        hj,w=d[loc]
        tail=w[i+1:]
        return len(tail) if hj==j and all(re.fullmatch('[a-zA-Z0-9]+',x) for x in tail) else None
    if mode=='strict':
        key='4oh19' if name.startswith('GC') else 'qokchy'
        for p,y,j,w in runs(block,mode):
            if meta[p][0]!='C':continue
            for i,x in enumerate(w):
                if x!=key:continue
                loc=f'{p}.{y}'
                last=d[loc][0]==j+1
                tail=w[i+1:]
                k=len(tail) if last and all(re.fullmatch('[a-zA-Z0-9]+',a) for a in tail) else None
                single.append([name,key,loc,j+1,i+1,k,'.'.join(w)])
    contacts=[]
    for (q,g),v in pairs.items():
        if q!='C':continue
        for a,z in itertools.permutations(v,2):
            if a[1]==z[1]:continue
            ra,rz=right(a),right(z)
            equal=None if ra is None or rz is None else ra==rz
            contacts.append((a,z,equal))
            if a[2]<z[2]:
                edges.append([name,mode,'.'.join(g),*a[2:5],ra,*z[2:5],rz,equal])
    for (a,z,match),(b,y,match2) in itertools.permutations(contacts,2):
        if a[0]!=b[0] or int(b[2].split('.')[1])-int(a[2].split('.')[1])!=1:continue
        if z[1]!=y[1] or z[0][:-1]==y[0][:-1] or a[-1]==b[-1]:continue
        adj.append([name,mode,a[2],'.'.join(a[-1]),z[2],match,b[2],'.'.join(b[-1]),y[2],match2])
for b in blocks:
 name=b.split()[0]
 for mode in ('strict','split','join'):
    pairs,triples=build(b,mode)
    offsets(b,mode,pairs)
    stats=defaultdict(Counter);faces=defaultdict(set);mids=defaultdict(Counter)
    qtok=defaultdict(Counter)
    any_leaves=defaultdict(set)
    for p,y,j,w in runs(b,mode):
        qtok[meta[p][0]].update(x for x in w if re.fullmatch('[a-zA-Z0-9]+',x))
    for p,s,loc,j,i,g in triples:
        q=meta[p][0]
        stats[q]['tested']+=1;mids[q][g[1]]+=1
        for a,z in itertools.product(pairs[q,g[:2]],pairs[q,g[1:]]):
            if q=='C' and len({p[:-1],a[0][:-1],z[0][:-1]})==3:
                key=(p[:-1],*sorted([a[0][:-1],z[0][:-1]]))
                any_leaves[key].add(loc)
            if a[1]==s or a[1]!=z[1] or a[0][:-1]==z[0][:-1]:continue
            faces[p[:-1],a[1]].add((p,loc,j,i,g))
            if q in "ABCDEFGH":rows.append([name,mode,q,s,loc,j,i,'.'.join(g),a[1],*a[2:5],*z[2:5]])
    for key,loci in sorted(any_leaves.items()):
        both=len({loc.split('.')[0] for loc in loci})==2
        rivals.append([name,mode,*key,both,' '.join(sorted(loci))])
    for q,c in stats.items():
        a={t for k,v in faces.items() if k[1][0]==q for t in v}
        two=[k for k,v in faces.items() if k[1][0]==q and len({t[0] for t in v})==2]
        freq=qtok[q].most_common(1)[0][0]
        counts.append([name,mode,q,c['tested'],len(a),len(two),freq,mids[q][freq],sum(t[-1][1]==freq for t in a)])
    if mode=='strict':
       for (q,g),v in pairs.items():
        if q=='C' and len({p for p,*_ in v})>1:
           for p,s,loc,j,i,t in v:focus.append([name,'.'.join(g),s,loc,j,i])
output('overlaps','reading mode quire anchor_sheet anchor segment start triple linked_sheet left_locus left_segment left_start right_locus right_segment right_start',rows)
output('counts','reading mode quire triples qualifying both_faces most_frequent centered_on_most_frequent qualifying_centered_on_most_frequent',counts)
output('pairs','reading pair sheet locus segment start',focus)
output('edges','reading mode pair a a_segment a_start a_remaining b b_segment b_start b_remaining equal',edges)
output('adjacent','reading mode a pair_a target_a equal_a b pair_b target_b equal_b',adj)
output('qokchy','reading form locus segment start remaining content_of_segment',single)
output('rivals','reading mode leaf other_leaf_1 other_leaf_2 both_faces loci',rivals)
