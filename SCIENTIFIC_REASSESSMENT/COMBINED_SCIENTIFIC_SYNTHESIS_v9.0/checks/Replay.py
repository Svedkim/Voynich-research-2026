"""Descriptive comparisons. Python 3.10+. No fitting, inference or changes to archives.
No arguments reads the supplied extract. To reconstruct it supply the five positional
paths BND1.zip BND3.zip BND4S.zip BND4O.zip Step4A.jsonl. No files are written.
"""
import csv, hashlib, io, json, sys, zipfile
from collections import defaultdict, Counter
from pathlib import Path
from statistics import mean

base=Path(__file__).resolve().parent
def load(archives):
    lines={}
    for row in map(json.loads,archives[-1].open(encoding='utf8')):
        m=[x['token_index_after_boundary'] for x in row['drawing_boundaries'] if x['marker']=='<->']
        if m:lines[row['locus_id']]=(row['physical_bifolio'],row['tokens'],m)
    s,o={},{}
    for name,p in zip(('BND1','BND3','BND4S','BND4O'),archives):
        stop=name in ('BND1','BND4S')
        with zipfile.ZipFile(p) as z:
            def read(suffix):
                filename,=[f for f in z.namelist() if f.endswith(suffix+'.csv')]
                return list(csv.DictReader(io.StringIO(z.read(filename).decode('utf-8-sig'))))
            if name=='BND3':
                values={r['row_id']:float(r['predicted_LO1_open_probability']) for r in read('LO1_external_row_scores_v0.1')}
                links=read('LO1_primary_roster_v0.1_FROZEN')
            else:links=read('mapping_scores_v0.1')
            scores=read('target_results_v0.1' if name=='BND3' else 'target_scores_v0.1')
        original={r.get('target_id',r.get('target_key')):float(r['target_matched_superiority' if stop else 'matched_superiority']) for r in scores}
        for r in links:
            if stop:
                l,k=r['target_locus_id'],int(r['target_token_ordinal'])
                c=r['control_locus_id']
                assert k==int(r['control_token_ordinal'])
                x,y=map(float,(r['target_stop_score'],r['control_stop_score']))
            else:
                u,v=(r['target_id'],r['control_id']) if name=='BND3' else (r['target_row_id'],r['control_row_id'])
                l,k=u.rsplit('@',1)
                c,j=v.rsplit('@',1)
                assert k==j
                k=int(k)
                x,y=(values[u],values[v]) if name=='BND3' else map(float,(r['target_score'],r['control_score']))
            degree=lines[l][2].index(k)+1
            assert (degree==1)==(name in ('BND1','BND3'))
            assert lines[l][0]==r['physical_bifolio']
            target=(s if stop else o).setdefault((l,k),(x,{},original[r.get('target_id',r.get('target_key'))]))
            assert x==target[0] and c not in target[1]
            target[1][c]=y
    assert o.keys()<=s.keys()
    for x,controls,rank in [*s.values(),*o.values()]:
        assert abs(rank-mean((x>y)+.5*(x==y) for y in controls.values()))<1e-12
    rows=[]
    for l,(block,tokens,marks) in lines.items():
        for i,k in enumerate(marks,1):
            if (l,k) not in o and i!=3:continue
            row=dict(locus=l,bifolio=block,order=i,cut=k,remaining=len(tokens)-k,last=int(i==len(marks)),form=tokens[k])
            if (l,k) in o:
                a,A,sa=s[l,k]
                b,B,sb=o[l,k]
                controls=sorted(A.keys()&B.keys())
                assert controls
                row.update(stop=sa,opening=sb,stop_raw=a,open_raw=b,stop_ref=mean(A.values()),open_ref=mean(B.values()),
                           stop_ids=' '.join(sorted(A)),open_ids=' '.join(sorted(B)),
                           outcomes=' '.join(('W' if a>A[c] else 'L' if a<A[c] else 'T')+('W' if b>B[c] else 'L' if b<B[c] else 'T') for c in controls))
            rows.append(row)
    buf=io.StringIO()
    writer=csv.DictWriter(buf,fieldnames=list(max(rows,key=len)),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()

saved=base/'Edges.csv'
if len(sys.argv)>1:
    paths=list(map(Path,sys.argv[1:]))
    assert len(paths)==5
    source=list(csv.DictReader((base/'Sources.csv').open()))
    for p,r in zip(paths,source):assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    content=load(paths)
    assert content==saved.read_text()
    print('Extract verified')
rows=list(csv.DictReader(saved.open()))
events=[r for r in rows if r['opening']]
first={r['locus']:r for r in events if r['order']=='1'}
later=[r for r in events if r['order']!='1']
pairs=[(first[b['locus']],b) for b in later if b['locus'] in first]

def blockmean(pairs,fn):
    groups=defaultdict(lambda:defaultdict(list))
    for a,b in pairs:groups[b['bifolio']][b['locus']].append(fn(a,b))
    return {block:mean(mean(line) for line in lines.values()) for block,lines in groups.items()}
def contrast(pair_set):
    print('pairs, lines, bifolios',len(pair_set),len({a['locus'] for a,b in pair_set}),len({a['bifolio'] for a,b in pair_set}))
    for field in ('stop','opening','stop_raw','stop_ref','open_raw','open_ref'):
        x,y=[mean(blockmean(pair_set,lambda a,b:float((a,b)[j][field])).values()) for j in range(2)]
        print(field,'first, later, change',*(round(t,7) for t in (x,y,y-x)))
    def gap(x):return float(x['stop'])-float(x['opening'])
    d=blockmean(pair_set,lambda a,b:gap(b)-gap(a))
    print('Change in gap',mean(d.values()),{k:round(v,5) for k,v in sorted(d.items())})

contrast(pairs)
contrast([(a,b) for a,b in pairs if a['stop_ids']==a['open_ids']==b['stop_ids']==b['open_ids']])
for roster in [first.values(),later]:
    lo=hi=expected=moving=0
    outcomes=Counter()
    for r in roster:
        links=r['outcomes'].split()
        outcomes.update(links)
        s,o=[sum(item[i]=='W' for item in links) for i in (0,1)]
        n=len(links)
        lo+=max(0,s+o-n)
        hi+=min(s,o)
        expected+=s*o/n
        moving+=int(0<s<n and 0<o<n)
    print('events, links, outcomes, bounds, mean under rearrangement, variable',len(roster),sum(outcomes.values()),outcomes,lo,hi,expected,moving)
    def joint(a,r):
        values={'W':1,'T':.5,'L':0}
        links=[(values[p],values[q]) for p,q in r['outcomes'].split()]
        return mean(p*q for p,q in links)-mean(p for p,q in links)*mean(q for p,q in links)
    print('mean within-target covariance, ties .5, equal lines then bifolios',mean(blockmean([(r,r) for r in roster],joint).values()))
thirds=[r for r in rows if r['order']=='3']
print('all thirds, scored, remaining, y',Counter((bool(r['opening']),r['remaining'],r['form'].startswith('y')) for r in thirds))
triple={r['locus'] for r in thirds if r['opening']}
for i in ('1','2','3'):
    group=[r for r in events if r['locus'] in triple and r['order']==i]
    assert len(group)==len(triple)==9
    print('order, stop, open, forms',i,*[mean(blockmean([(r,r) for r in group],lambda a,b:float(a[key])).values()) for key in ('stop','opening')],[r['form'] for r in group])
