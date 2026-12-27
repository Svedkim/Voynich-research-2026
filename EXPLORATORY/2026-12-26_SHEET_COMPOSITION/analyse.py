"""Matched leaf contrasts. Python 3.10+, standard library only.
python3 analyse.py [output_directory] reads inventories.csv beside the script.
"""
from pathlib import Path
from csv import DictReader, DictWriter
from collections import Counter,defaultdict
from itertools import permutations, product, combinations, combinations_with_replacement
from math import sqrt, fsum, prod, comb, factorial
from statistics import mean
from functools import lru_cache
from bisect import bisect_left
import sys

src=Path(__file__).resolve().parent
dest=Path(sys.argv[1]) if len(sys.argv)>1 else src
dest.mkdir(exist_ok=True,parents=True)
def save(name,rows):
    with (dest/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows:w.writerow({k:round(x,10) if type(x)==float else x for k,x in r.items()})
def counts(txt):return Counter({int(i):int(j) for i,j in (t.split(':') for t in txt.split())})
blocks=defaultdict(list)
sheets={}
with (src/'inventories.csv').open(encoding='utf8') as f:
    for row in DictReader(f):
        g,b=row['block'],row['sheet']
        if b not in sheets:
            blocks[g].append(b)
            sheets[b]=[int(row['early']),int(row['late']),[]]
        x,y,p=sheets[b]
        assert b[0]==g[0] and b!='M-1' and b[0] in 'ABCDEFGM'
        assert row['page']==[f'f{n}{s}' for n in (x,y) for s in 'rv'][len(p)]
        d={k:counts(row[k]) for k in ('counts','interior','p0')}
        assert sum(d['counts'].values())==int(row['groups']) and len(d['counts'])==int(row['types'])
        p.append(d)
assert all(len(pg)==4 for x,y,pg in sheets.values())
def omission(gs,fn):
    smaller={g:[b for b in bs if not fn(b)] for g,bs in gs.items()}
    return {g:bs for g,bs in smaller.items() if len(bs)>=2}
def length_balance(g,bs,key):
    # Choose the same number of token slots for every page within each block.
    # Exact expectation over uniform samples without replacement. The expected
    # intersection is divided by the geometric mean of expected inventory sizes.
    a=min(sum(pg[key].values()) for b in bs for pg in sheets[b][2])
    arms={}
    for b in bs:
        arms[b]=[]
        for pg in sheets[b][2]:
            c=pg[key]
            n=sum(c.values())
            denom=comb(n,a)
            arms[b].append({t:1-comb(n-k,a)/denom for t,k in c.items()})
    return a,arms
def overlap(a,b):
    return fsum(x*b.get(t,0.) for t,x in a.items())/sqrt(fsum(a.values())*fsum(b.values()))
def orient(vals):
    rr,vv,vr,rv=vals
    cross=(rr+vv)*.5
    return dict(RR=rr,VV=vv,inside=vr,outside=rv,cross=cross,
                both_faces=(vr+rv)*.5,overall=(rr+vv+vr+rv)*.25,
                inside_less_cross=vr-cross,outside_less_inside=rv-vr,
                same_face_less_cross=(vr+rv)*.5-cross,inside_less_others=vr-(rr+vv+rv)/3)
pairs=[];scores={}
positions=[(0,2),(1,3),(1,2),(0,3)]
for g,bs in sorted(blocks.items()):
    budget,balanced=length_balance(g,bs,'counts')
    # Each spelling has a new identity in each block. Remove the union of
    # every inside page when measuring an outside-only vocabulary.
    inside=set().union(*(sheets[b][2][j]['counts'] for b in bs for j in (1,2)))
    for i,j in product(bs,repeat=2):
        x,_,a=sheets[i]
        _,y,b=sheets[j]
        pages=a[:2]+b[2:]
        def mapping(k):
            return [dict.fromkeys(pg[k],1) for pg in pages]
        def cos(v):return orient([overlap(v[u],v[t]) for u,t in positions])
        v=mapping('counts')
        results={'all':cos(v),'equal_budget':cos(balanced[i][:2]+balanced[j][2:]),
                 'no_edges':cos(mapping('interior')),'P0':cos(mapping('p0'))}
        types=[set(z) for z in v]
        results['all']['four_count']=len(set.intersection(*types))
        results['all']['four_any']=int(results['all']['four_count']>0)
        results['all']['outside_unique']=overlap({t:1 for t in sorted(types[0]-inside)},{t:1 for t in sorted(types[3]-inside)})
        # Remove each spelling that also appears on the reverse of its own leaf.
        private=[dict.fromkeys(z-types[u^1],1) for u,z in enumerate(types)]
        results['one_side_only']=cos(private)
        # Check sensitivity to page frequency with count cosine.
        cnt=[pg['counts'] for pg in pages]
        results['counts']=orient([fsum(x*cnt[t][k] for k,x in cnt[u].items())/
            sqrt(prod(sum(c**2 for c in cnt[k].values()) for k in (u,t))) for u,t in positions])
        for mode,res in results.items():
            scores[mode,i,j]=res
            pairs.append(dict(block=g,mode=mode,left=i,right=j,true=int(i==j),early=x,late=y,
                separation=y-x,equal_budget_per_page=budget if mode=='equal_budget' else '',
                **res))
save('pair_scores',pairs)

def enumerate_rank(components):
    # Meet in the middle to count all assignments with ties, without simulation.
    half=len(components)//2
    right=sorted(map(fsum,product(*components[half:])))
    total=prod(map(len,components))
    actual=fsum(v[0] for v in components)
    exceed=sum(len(right)-bisect_left(right,actual-fsum(row)-1e-10) for row in product(*components[:half]))
    assert 1<=exceed<=total
    return exceed,total
def contrast(mode,gs,metric,tag):
    observed=[];others=[];raw=[];gains=[];pos=0
    n=sum(map(len,gs.values()))
    for g,bs in gs.items():
        k=len(bs)
        square=[[scores[mode,i,j][metric] for j in bs] for i in bs]
        vals=[fsum(square[i][j] for i,j in enumerate(p)) for p in permutations(range(k))]
        # For each possible one-to-one matching, compare it to all other cells
        # in its own square. Every early leaf gets weight 1/n.
        full=fsum(map(fsum,square))
        ranks=[(v-(full-v)/(k-1))/n for v in vals]
        raw.append([v/n for v in vals]);gains.append(ranks)
        observed.append(vals[0]);others.append((full-vals[0])/(k-1))
        pos+=ranks[0]>1e-10
    real=fsum(observed)/n
    ref=fsum(others)/n
    ge,N=enumerate_rank(gains);gr,_=enumerate_rank(raw)
    return dict(sample=tag,mode=mode,metric=metric,sheets=n,blocks=len(gs),positive_blocks=pos,
            observed=real,alternatives=ref,difference=real-ref,at_least=ge,total=N,upper_fraction=ge/N,raw_mean_at_least=gr)
effects=[];byblock=[];per_sheet=[];distance=[]
main=list(scores['all','A-2','A-2'])
for metric in main:
    effects.append(contrast('all',blocks,metric,'complete'))
    for g,bs in blocks.items():
        byblock.append(contrast('all',{g:bs},metric,g))
        for i in bs:
            truth=scores['all',i,i][metric]
            ref=mean(scores['all',i,j][metric] for j in bs if i!=j)
            per_sheet.append(dict(block=g,sheet=i,metric=metric,observed=truth,alternatives=ref,difference=truth-ref))
            # Same separation using other early-late pairs. Only some
            # intermediate positions can have such alternatives.
            sep=sheets[i][1]-sheets[i][0]
            alt=[(u,v) for u,v in product(bs,repeat=2) if u!=v and sheets[v][1]-sheets[u][0]==sep]
            if alt:
                ref=mean(scores['all',u,v][metric] for u,v in alt)
                distance.append(dict(block=g,sheet=i,metric=metric,leaves_apart=sep,other_pairs=' '.join(u+'/'+v for u,v in alt),
                    observed=truth,alternatives=ref,difference=truth-ref))
save('by_block',byblock)
save('by_sheet',per_sheet)
save('equal_distance',distance)
for tag,gs in [('herbal',omission(blocks,lambda b:b[0]=='M')),
               ('Hand1_herbal',omission(blocks,lambda b:b[0]=='M' or b in ('E-1','E-2'))),
               ('bathing',omission(blocks,lambda b:b[0]!='M')),
               ('no_centre',omission(blocks,lambda b:b.endswith('-5' if b[0]=='M' else '-4'))),
               ('also_drop_B3',omission(blocks,lambda b:b.endswith('-5' if b[0]=='M' else '-4') or b=='B-3')),
               ('no_outermost',omission(blocks,lambda b:b.endswith('-1'))),
               ('no_C2_C4',omission(blocks,lambda b:b in ['C-2','C-4']))]+[
                 ('omit_'+q,omission(blocks,lambda b:b[0]==q)) for q in sorted(set(g[0] for g in blocks))]:
    for metric in main:effects.append(contrast('all',gs,metric,tag))
for mode in ('equal_budget','no_edges','P0','one_side_only','counts'):
    for metric in scores[mode,'A-2','A-2']:effects.append(contrast(mode,blocks,metric,'complete'))
save('effects',effects)
for d in effects:
    if d['sample']=='complete' and (d['mode']=='all' or d['metric'] in ('cross','inside','outside','overall')):
        print(d['mode'],d['metric'],'%.5f vs %.5f, %+.5f, %d/%d = %.4f'%(d['observed'],d['alternatives'],d['difference'],d['at_least'],d['total'],d['upper_fraction']))

# Follow-up checks after inspection of the primary results.
# A spelling on all four pages belongs to BOTH leaf intersections
# and equivalently to BOTH face intersections. Preserve either set of
# pairs, then ask what preserving all pair counts would allow.
pages4=tuple(product([0,1],repeat=4))
def margins(rows,model):
    links={'leaf':[(0,1),(2,3)],'face':[(0,3),(1,2)],
           'leaf_face':[(0,1),(2,3),(0,3),(1,2)],'six':list(combinations(range(4),2))}[model]
    return tuple(sum(x[u] for x in rows) for u in range(4))+tuple(sum(x[u]*x[v] for x in rows) for u,v in links)
@lru_cache(None)
def possible(k,model):
    # The 16 presence patterns give C(16+k-1,k) unordered tables of k sheets.
    # Ignore other words and all token counts. This relaxes any joint constraints.
    limits=defaultdict(Counter)
    for rows in combinations_with_replacement(pages4,k):
        mult=factorial(k)//prod(factorial(n) for n in Counter(rows).values())
        limits[margins(rows,model)][rows.count((1,1,1,1))]+=mult
    assert sum(sum(v.values()) for v in limits.values())==16**k
    return {m:(min(v),max(v),sum(z*w for z,w in v.items())/sum(v.values())) for m,v in limits.items()}
def intersection(v):
    # Products are exact probabilities of a spelling surviving on all four
    # pages in independent fixed-size samples. Unit weights give raw counts.
    return fsum(prod(pg.get(t,0) for pg in v) for t in v[0])
check=[];bound=[];contrib=[]
for g,bs in blocks.items():
    n=len(bs)
    budget,bal=length_balance(g,bs,'counts')
    sets={b:[set(pg['counts']) for pg in sheets[b][2]] for b in bs}
    df=Counter(t for b in bs for pg in sets[b] for t in pg)
    freq=Counter()
    for b in bs:
        for pg in sheets[b][2]:freq.update(pg['counts'])
    # No arbitrary tie-breaking. Exclude all ties at the top, or remove
    # types on more than half of the block's pages.
    peak=max(freq.values())
    keep={t for t in df if freq[t]<peak}
    uncommon={t for t in df if df[t]<=2*n}

    for t in sorted(df):
        early=sum(t in sets[i][0] and t in sets[i][1] for i in bs)
        late=sum(t in sets[i][2] and t in sets[i][3] for i in bs)
        real=sum(all(t in pg for pg in sets[i]) for i in bs)
        gain=real-(early*late-real)/(n-1)
        if real or gain:
            contrib.append(dict(block=g,local_type=t,occurrences=freq[t],pages=df[t],total_pages=4*n,
                early_leaves=early,late_leaves=late,all_four=real,excess_sum=gain))
    for model in ('leaf','face','leaf_face','six'):
        low=high=observed=vary=0
        expected=[]
        limits=possible(n,model)
        for t in sorted(df):
            rows=[tuple(int(t in pg) for pg in sets[i]) for i in bs]
            lo,hi,avg=limits[margins(rows,model)]
            actual=rows.count((1,1,1,1))
            expected.append(avg)
            assert lo<=actual<=hi
            low+=lo;high+=hi;observed+=actual;vary+=int(lo<hi)
        bound.append(dict(block=g,model=model,sheets=n,types=len(df),possible_tables=comb(15+n,n),
            variable_types=vary,min_four=low,observed_four=observed,max_four=high,uniform_mean=fsum(expected)))
    for i,j in product(bs,repeat=2):
        a,b=sets[i],sets[j]
        keep4=a[0]&a[1]&b[2]&b[3]
        f=a[0]&a[3]&b[1]&b[2]
        interior=set.intersection(*(set(pg['interior']) for pg in sheets[i][2][:2]+sheets[j][2][2:]))
        A=a[0]&a[1];B=b[2]&b[3]
        measures={'whole_leaves':len(keep4),'whole_faces':len(f),
            'whole_leaves_equal':intersection(bal[i][:2]+bal[j][2:]),
            'whole_faces_equal':intersection([bal[i][0],bal[i][3],bal[j][1],bal[j][2]]),
            'exclude_most_frequent':len(keep4&keep),'at_most_half_pages':len(keep4&uncommon),
            'no_edges':len(interior),'cosine_repeated_sets':len(keep4)/sqrt(len(A)*len(B))}
        assert measures['whole_leaves']==scores['all',i,j]['four_count']
        if i==j:assert len(f)==len(keep4)
        scores['four',i,j]=measures
        check.append(dict(block=g,left=i,right=j,**measures))
save('four_pairs',check)
save('four_bounds',bound)
save('four_contributions',contrib)
four=[contrast('four',gs,metric,tag) for tag,gs in [('complete',blocks),('herbal',omission(blocks,lambda b:b[0]=='M'))]
      for metric in scores['four','A-2','A-2']]
save('four_checks',four)
for d in four:
    print(d['sample'],d['metric'],'%.5f vs %.5f, %+.5f, %d/%d = %.5f'%(d['observed'],d['alternatives'],d['difference'],d['at_least'],d['total'],d['upper_fraction']))
for model in ('leaf','face','leaf_face','six'):
    print('preserved',model, [sum(r[k] for r in bound if r['model']==model) for k in ['types','variable_types','min_four','observed_four','max_four','uniform_mean']])

# Diagnostic only. Leave the real two leaves paired, but reverse which late
# page meets which early page. This breaks recto and verso roles, so it cannot
# separate orientational writing practices from parchment-face effects.
flip=[]
for mode in ('all','equal_budget','P0','no_edges','one_side_only','counts'):
    for tag,gs in [('complete',blocks),('herbal',omission(blocks,lambda b:b[0]=='M'))]:
        vals=[scores[mode,i,i]['same_face_less_cross'] for bs in gs.values() for i in bs]
        ge,N=enumerate_rank([[x/len(vals),-x/len(vals)] for x in vals])
        flip.append(dict(sample=tag,mode=mode,n=len(vals),mean_face_minus_cross=mean(vals),
                         positive=sum(x>0 for x in vals),at_least=ge,total=N,upper_fraction=ge/N))
save('orientation',flip)
