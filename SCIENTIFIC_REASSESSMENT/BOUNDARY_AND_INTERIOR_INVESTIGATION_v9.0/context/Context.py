"""Python 3.10+, NumPy 2.3.5. Run python Context.py /path/to/project_sources."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations
import csv, json, re, sys, hashlib
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent.parent/'project_sources'
def source(prefix, digest):
    path, = ROOT.glob(prefix+'-*')
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    return path.read_text(encoding='utf-8-sig').splitlines()

rows = list(map(json.loads,source('01','1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b')))
pack = source('04','8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')
raw = pack[:next(i for i,x in enumerate(pack) if x.startswith('===== END SOURCE:'))]
stars = {n[1:n.index('>')] for s,n in zip(raw,raw[1:]) if re.match(r'^# (Dark|Light)(ish)? star',s) and n.startswith('<f')}
q20 = [r for r in rows if r['quire_code']=='T']
assert len(stars)==322 and stars.issubset({r['locus_id'] for r in q20})
herbal = [r for r in rows if r['illustration_code']=='H' and r['lfd_hand']=='1' and r['currier_language']=='A']

def positions(lines, marks, edge=False, width=1):
    data=[]
    page=entry=None
    for r in lines:
        p,loc=r['page_id'],r['locus_id']
        if page!=p:
            page=p
            entry=None
            index=line=0
        line+=1
        if loc in marks:entry=loc
        words=r['tokens']
        for j,w in enumerate(words):
            index+=1
            role = 'first' if j==0 else 'last' if j==len(words)-1 else 'inner'
            if len(w)<=2*width or (role!='inner' and not edge) or entry is None:continue
            data.append(dict(sheet=r['physical_bifolio'],hand=r['lfd_hand'],page=p,line=line,index=index,entry=entry,onset=loc==entry,role=role,frame=(len(w),w[:width],w[-width:]),word=w))
    return data

def group(D,*keys):
    by=defaultdict(list)
    for i,d in enumerate(D):
        by[tuple(d[k] for k in keys)].append(i)
    return by

def pairs(D,mode):
    for (p,f),ids in group(D,'page','frame').items():
        for i,j in combinations(ids,2):
            a,b=D[i],D[j]
            dr=b['line']-a['line']
            if mode=='same_line' and dr!=0:continue
            if mode=='near' and not 1<=dr<=3:continue
            if mode=='near_cross' and not (1<=dr<=3 and a['entry']!=b['entry']):continue
            if mode=='near_within' and not (1<=dr<=3 and a['entry']==b['entry']):continue
            if mode=='far' and (dr<8 or a['entry']==b['entry']): continue
            if mode=='herbal' and dr<2:continue
            if mode=='adj' and dr!=1: continue
            yield i,j

N=4999
def codes(seq):
    lookup={}
    return np.array([lookup.setdefault(item,len(lookup)) for item in seq],dtype=np.int32)
def save(filename,L):
    with (HERE/(filename+'.csv')).open('w',encoding='utf8',newline='') as out:
        w=csv.DictWriter(out,fieldnames=list(L[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(L)
def permuted(values,blocks,n,rng):
    # Within each block each row gets an independent permutation.
    y=np.tile(values,(n,1))
    bysize=defaultdict(list)
    for v in blocks:
        if len(v)>1: bysize[len(v)].append(v)
    for k,a in bysize.items():
        order=rng.permuted(np.broadcast_to(a,(n,len(a),k)),axis=2)
        y[:,a]=values[order]
    return y
def stats(obs,dist):
    return dict(score=round(obs,8),null_mean=round(dist.mean(),8),null_sd=round(dist.std(ddof=1),8),
                lo=round(np.quantile(dist,.025),8),hi=round(np.quantile(dist,.975),8),
                p_upper=round((1+(dist>=obs-1e-9).sum())/(1+len(dist)),7))
def weights(cells,inside):
    nx=np.bincount(cells,weights=inside)
    ny=np.bincount(cells)-nx
    w=np.where(inside,ny[cells],-nx[cells])/(nx+ny)[cells]
    total=w[w>0].sum()
    return w/(total if total else 1)
def prob(a,b):
    # Same shuffle cell implies sampling without replacement.
    return (sum(v*(b[w]-(a is b)) for w,v in a.items())/
           (a.total()*(b.total()-(a is b))))
results=[]; strata=[]; pages=[]; extras=[]
def trial(label,D,mode,keys,seed,bw=6):
    rng=np.random.default_rng(seed)
    words=codes(d['word'] for d in D)
    shuffle=group(D,*keys)
    freq=[None]*len(D)
    for ids in shuffle.values():
        count=Counter(words[ids])
        for idx in ids:freq[idx]=count
    ids=list(pairs(D,mode))
    A,B=np.array(ids).T
    inside=np.array([D[i]['entry']==D[j]['entry'] for i,j in ids])
    cells=codes((D[i]['page'],D[i]['frame'],(D[j]['index']-D[i]['index'])//bw) for i,j in ids)
    w=weights(cells,inside) if mode=='adj' else np.ones(len(ids))
    use=w!=0
    y=(words[A]==words[B])
    expected=np.array([prob(freq[i],freq[j]) for i,j in ids])
    variable=(expected>0)&(expected<1)
    tab=dict(comparison=label,positions=len(D),pairs=len(A),used=use.sum(),
             distinct_positions=len(set(A[use])|set(B[use])),within_pairs=(use&inside).sum(),within_match=(use&inside&y).sum(),
             other_pairs=(use&~inside).sum(),other_match=(use&~inside&y).sum(),
             forced_matches=(use&(expected==1)).sum(),forced_nonmatches=(use&(expected==0)).sum(),
             variable_pairs=(use&variable).sum(),variable_matches=(use&y&variable).sum(),
             variable_positions=len(set(A[use&variable])|set(B[use&variable])),
             variable_frames=len({D[i]['frame'] for i in A[variable&use]}))
    A1,B1,v=A[use],B[use],w[use]
    if label=='adjacent':assert len(set(cells[use]))==89
    sims=[]
    for start in range(0,N,128):
        Y=permuted(words,shuffle.values(),min(N-start,128),rng)
        sims.extend(np.sum((Y[:,A1]==Y[:,B1])*v,axis=1))
    obs=(y*w).sum()
    dist=np.array(sims)
    tab.update(dict(exact_mean=round((expected*w).sum(),8),**stats(obs,dist)))
    print(label,tab['score'],tab['p_upper'],flush=True)
    results.append(tab)
    for field,L in [('frame',strata),('sheet',pages),('page',pages)]:
        g=defaultdict(list)
        for k,i in enumerate(A):
            if use[k]:g[D[i][field]].append(k)
        for key,K in g.items():
            L.append(dict(comparison=label,level=field,item=str(key),pairs=len(K),matches=y[K].sum(),variable=variable[K].sum(),
                       score=round((y[K]*w[K]).sum(),8),null_mean=round((expected[K]*w[K]).sum(),8),
                       excess=round(((y[K]-expected[K])*w[K]).sum(),8)))
    if label=='adjacent':
        bypage=defaultdict(list)
        for k,i in enumerate(A):bypage[D[i]['page']].append(k)
        # Shift each page's vector of start indicators. Exclude the same original unassigned fragment.
        shifted=np.zeros((N,len(A)),bool)
        for page,K in bypage.items():
            starts=np.array([r['locus_id'] in stars for r in q20 if r['page_id']==page])
            lineidx=np.array([D[B[k]]['line']-1 for k in K])
            shifts=rng.integers(0,len(starts),(N,1))
            shifted[:,K]=~starts[(lineidx+shifts)%len(starts)]
        assert np.array_equal(inside,np.array([not D[i]['onset'] for i in B]))
        alt=np.array([(weights(cells,s)*y).sum() for s in shifted])
        extras.append(dict(test='rotate_marks',**stats(obs,alt)))
    save('Comparisons',results)
    save('Frames',strata)
    save('Locations',pages)

D=positions(q20,stars)
base=['frame','sheet','hand']
local=['frame','page','onset']
trial('page',D,'far',base,25101)
trial('adjacent',D,'adj',local,25102)
trial('page_onset',D,'far',base+['onset'],25103)
trial('page_deeper',positions(q20,stars,width=2),'far',base,25104)
trial('adjacent_unbinned',D,'adj',local,25105,999)
trial('adjacent_deeper',positions(q20,stars,width=2),'adj',local,25106)
trial('adjacent_include_edges',positions(q20,stars,edge=True),'adj',local+['role'],25107)
trial('adjacent_paragraph',positions(q20,{r['locus_id'] for r in q20 if r['paragraph_start'] or r['line_index_on_page']==1}),'adj',local,25108)
trial('herbal',positions(herbal,{r['locus_id'] for r in herbal}),'herbal',base,25109)
save('Intact',extras)

# Local comparison, added after the main tests.
for k,mode in enumerate(['same_line','near','near_within','near_cross']):
    trial(mode,D,mode,local,25200+k)

# Allocate whole entries to page labels within sheet x hand x row-count bin.
def entry_test():
    rng=np.random.default_rng(25210)
    entry={}
    for r in q20:
        if r['locus_id'] in stars:
            entry[r['locus_id']]=dict(sheet=r['physical_bifolio'],hand=r['lfd_hand'],page=r['page_id'],length=0)
            current=entry[r['locus_id']]
        elif r['locus_id']=='f104r.1,@P0':continue
        current['length']+=1
    for d in entry.values():d['length']=min(d['length'],5)
    ids={key:i for i,key in enumerate(entry)}
    p=codes(d['page'] for d in entry.values())
    blocks=group(list(entry.values()),'sheet','hand','length')
    mat=defaultdict(float)
    for block in group(D,*base).values():
        if len(block)<2:continue
        c=Counter(D[k]['word'] for k in block)
        pr=prob(c,c)
        for a,b in combinations(block,2):
            i,j=ids[D[a]['entry']],ids[D[b]['entry']]
            if i!=j:mat[i,j]+=(D[a]['word']==D[b]['word'])-pr
    i,j=np.array(list(mat)).T
    values=np.array(list(mat.values()))
    obs=((p[i]==p[j])*values).sum()
    dist=[]
    for start in range(0,N,128):
        y=permuted(p,blocks.values(),min(N-start,128),rng)
        dist.extend(((y[:,i]==y[:,j])*values).sum(axis=1))
    extras.append(dict(test='move_entries',**stats(obs,np.array(dist))))
entry_test()
save('Intact',extras)

# Exact-length intact moves preserve row slots for distance checks.
def exact_entry_test():
    rng=np.random.default_rng(25211)
    entries={}
    for r in q20:
        if r['locus_id'] in stars:
            entries[r['locus_id']]=dict(sheet=r['physical_bifolio'],hand=r['lfd_hand'],page=r['page_id'],length=0)
            current=entries[r['locus_id']]
        elif r['locus_id']=='f104r.1,@P0':continue
        current['length']+=1
    assert len(entries)==322 and sum(u['length'] for u in entries.values())==1083
    indices={key:i for i,key in enumerate(entries)}
    slots=np.arange(len(entries))
    pages=codes(d['page'] for d in entries.values())
    blocks=group(list(entries.values()),'sheet','hand','length')
    starts=np.cumsum([0]+[d['length'] for d in entries.values()])[:-1]
    off={}
    pagecounts=Counter()
    for r in q20:
        pagecounts[r['page_id']]+=1
        if r['locus_id'] in stars:off[r['locus_id']]=pagecounts[r['page_id']]
    matrix=defaultdict(float)
    for block in group(D,*base).values():
        if len(block)<2:continue
        c=Counter(D[k]['word'] for k in block)
        pr=prob(c,c)
        if pr==0 or pr==1: continue
        for a,b in combinations(block,2):
            u,v=D[a],D[b]
            i,j=indices[u['entry']],indices[v['entry']]
            delta=(v['line']-off[v['entry']])-(u['line']-off[u['entry']])
            if i!=j:matrix[i,j,delta]+=(u['word']==v['word'])-pr
    i,j,delta=np.array(list(matrix),dtype=np.int32).T
    values=np.array(list(matrix.values()))
    outside=np.array([e['sheet']!='T-6' for e in entries.values()])[i]
    def score(assign):
        p=pages[assign]
        s=starts[assign]
        d=np.abs(s[:,j]-s[:,i]+delta)
        same=(p[:,i]==p[:,j])*values
        parts=[same*(d<=3),same*((d>=4)&(d<=7)),same*(d>=8)]
        return np.column_stack([a.sum(axis=1) for a in [same]+parts]+[a[:,outside].sum(axis=1) for a in [same]+parts])
    obs=score(slots[None,:])[0]
    dist=np.concatenate([score(permuted(slots,blocks.values(),min(N-start,48),rng)) for start in range(0,N,48)])
    assert abs(obs[0]-extras[-1]['score'])<1e-6
    assert abs(obs[3]-results[0]['score']+results[0]['exact_mean'])<1e-6
    for k,key in enumerate(['all','1_3','4_7','8_plus']):
        extras.append(dict(test='exact_moves_'+key,**stats(obs[k],dist[:,k])))
        extras.append(dict(test='omit_T6_moves_'+key,**stats(obs[k+4],dist[:,k+4])))
exact_entry_test()
save('Intact',extras)
for d in D:d['zone']=(d['line']-1)//12
trial('near_zone',D,'near',local+['zone'],25212)
trial('near_deeper',positions(q20,stars,width=2),'near',local,25213)
trial('near_no_q',[d for d in D if d['word'][0]!='q'],'near',local,25214)
trial('near_without_T6',[d for d in D if d['sheet']!='T-6'],'near',local,25215)
