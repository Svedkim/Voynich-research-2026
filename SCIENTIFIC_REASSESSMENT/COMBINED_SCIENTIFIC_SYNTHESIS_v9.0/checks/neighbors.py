"""Run python neighbors.py [project_sources] [output_dir]. Python 3.10+, standard library."""
import csv, hashlib, json, re, sys
from pathlib import Path
from collections import defaultdict, Counter

here = Path(__file__).resolve().parent
base = Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()/'project_sources'
out = Path(sys.argv[2]) if len(sys.argv)>2 else here
out.mkdir(exist_ok=True,parents=True)

def read(file,digest):
    data=(base/file).read_bytes()
    assert hashlib.sha256(data).hexdigest()==digest, file
    return data.decode()
rows=[json.loads(s) for s in read('01-voynich_step4a_line_records_v0.6.jsonl',
    '1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b').splitlines()]
pack=read('04-voynich_transliteration_corpus_pack_v1.txt',
    '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')
zl=pack.split('===== END SOURCE: ZL')[0]
loci=re.findall(r'^<([^> ]+\.[^> ]+)>',zl,re.M)
loc={x:i for i,x in enumerate(loci)}
assert len(rows)==3986 and len(loci)==len(loc)==5385
assert all(t['locus_id'] in loc for t in rows)
pools=defaultdict(lambda:defaultdict(list))
gaps=Counter()
# Occurrence IDs are (zero-based row, zero-based ordinal).
def token(p):return rows[p[0]]['tokens'][p[1]]
def add(name,p,q):pools[name][rows[p[0]]['page_id']].append((p,q))
for i,line in enumerate(rows):
    ts=line['tokens']
    assert ts and all(ts) and len(ts)==line['token_count']
    br={x['token_index_after_boundary'] for x in line['drawing_boundaries']}
    assert len(br)==line['drawing_boundary_count'] and br<=set(range(1,len(ts)))
    for j in range(1,len(ts)):
        add('drawing' if j in br else 'ordinary',(i,j-1),(i,j))
    if not i:continue
    prev=rows[i-1]
    if all(prev[x]==line[x] for x in ('page_id','paragraph_index')):
        p,q=(i-1,len(prev['tokens'])-1),(i,0)
        add('line',p,q)
        gap=loc[line['locus_id']]-loc[prev['locus_id']]
        gaps[gap]+=1
        if gap==1:add('raw_line',p,q)
assert gaps=={1:3240,2:38,3:1}
def write(name,table):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(table[0]),lineterminator='\n')
        w.writeheader();w.writerows(table)
# Distances on literal normalized EVA strings, not glyphs.
def metric(a,b):
    if a==b: return 0
    if len(a)==len(b):
        for i in range(len(a)):
            if a[i]!=b[i]:
                return 1 if a[i+1:]==b[i+1:] else 3
    if len(a)>len(b): a,b=b,a
    if len(b)==len(a)+1:
        for i in range(len(a)):
            if a[i]!=b[i]: return 2 if a[i:]==b[i+1:] else 3
        return 2
    return 3
def role(p):
    return (p[1]==0,p[1]+1==rows[p[0]]['token_count'])
def para(p):
    return rows[p[0]]['paragraph_index']
def edge(a,b):
    return (role(a),role(b))
def results():
    from itertools import product
    for name,pg in pools.items():
        if name=='line':continue
        for rule in ['page','other_rows','same_row','paragraph_role','length_role','local_length_role']:
            if name=='raw_line' and rule=='same_row':continue
            for page,pairs in pg.items():
                grouped=defaultdict(list)
                def key(p,q):
                    if rule=='same_row':return p[0]
                    if rule=='paragraph_role':return para(p),edge(p,q)
                    if rule=='length_role':return edge(p,q),len(token(q))
                    if rule=='local_length_role':return para(p),edge(p,q),len(token(q))
                    return ()
                for u,v in pairs:grouped[key(u,v)].append((u,v))
                o=[0]*4
                e=[0.]*4
                for p,q in pairs:
                    donor=Counter()
                    for u,v in grouped[key(p,q)]:
                        if v==q or u==q or v==p or u==p:continue
                        if rule=='other_rows' and (u[0] in (p[0],q[0]) or v[0] in (p[0],q[0])):continue
                        donor[token(v)]+=1
                    total=sum(donor.values())
                    if total==0:continue
                    o[metric(token(p),token(q))]+=1
                    for b,n in donor.items():
                        e[metric(token(p),b)]+=n/total
                assert abs(sum(e)-sum(o))<1e-5
                if sum(o):
                    yield dict(edge=name,rule=rule,page=page,sheet=rows[pairs[0][0][0]]['physical_bifolio'],n=sum(o),
                        exact=o[0],expected_exact=e[0],one=o[1]+o[2],expected_one=e[1]+e[2],
                        sub=o[1],expected_sub=e[1],indel=o[2],expected_indel=e[2])
data=list(results())
write('By_page.csv',data)
summary=[]
for index in dict.fromkeys((d['edge'],d['rule']) for d in data):
    r=[d for d in data if (d['edge'],d['rule'])==index]
    for m in ('exact','one','sub','indel'):
        blocks=defaultdict(float)
        n=sum(d['n'] for d in r)
        o=sum(d[m] for d in r)
        e=sum(d['expected_'+m] for d in r)
        for d in r:blocks[d['sheet']]+=d[m]-d['expected_'+m]
        summary.append(dict(edge=index[0],rule=index[1],measure=m,pages=len(r),pairs=n,observed=o,
            expected=round(e,6),delta_per_1000=round(1000*(o-e)/n,4),sheets=len(blocks),
            above=sum(x>1e-8 for x in blocks.values()),below=sum(x< -1e-8 for x in blocks.values()),
            min_leave_sheet_out_excess=round(o-e-max(blocks.values()),4),
            max_leave_sheet_out_excess=round(o-e-min(blocks.values()),4)))
write('Neighbors.csv',summary)
assert [(z['pairs'],z['observed'],z['expected']) for z in summary if z['rule']=='page' and z['measure']=='exact']==[(27314,245,192.699511),(3240,6,8.237892),(729,4,3.376261)]
# Conditional permutation means. Only interiors of uninterrupted rows with >=4 interior groups.
from itertools import combinations
from statistics import mean
output=[]
def evaluate():
    for r in rows:
        if r['drawing_boundary_count'] or len(r['tokens'])<6: continue
        ts=r['tokens'][1:-1]
        size=len(ts)
        indices=list(range(size))
        scores=[[metric(x,y) for y in ts] for x in ts]
        for rule,fun in [('row',lambda x:0),('length',len),('length_first',lambda x:(len(x),x[0])),('length_last',lambda x:(len(x),x[-1]))]:
            bins=[[k for k in indices if fun(t)==fun(ts[k])] for t in ts]
            for lag in (1,2):
                o=[0]*4
                e=[0.]*4
                room=[0]*4
                for i in range(size-lag):
                    j=i+lag
                    vals=Counter(scores[a][b] for a in bins[i] for b in bins[j] if a!=b)
                    n=sum(vals.values())
                    o[scores[i][j]]+=1
                    for k,v in vals.items():
                        e[k]+=v/n
                        room[k]+=int(0<v<n)
                yield (rule,lag,r['physical_bifolio'],r['currier_language'] or 'unknown',o,e,room)
res=list(evaluate())
for rule,lag in dict.fromkeys(d[:2] for d in res):
    for group in ('all','A','B','unknown'):
        r=[d for d in res if d[:2]==(rule,lag) and (group=='all' or d[3]==group)]
        for m,idx in [('exact',[0]),('one',[1,2]),('sub',[1]),('indel',[2])]:
            blocks=defaultdict(float)
            n=sum(sum(d[4]) for d in r)
            o=sum(d[4][i] for d in r for i in idx)
            e=sum(d[5][i] for d in r for i in idx)
            # With length held fixed, one-edit possibilities at any site are sub OR indel.
            room=sum(d[6][i] for d in r for i in idx) if rule!='row' or m!='one' else ''
            for d in r:blocks[d[2]]+=sum(d[4][i]-d[5][i] for i in idx)
            output.append(dict(rule=rule,lag=lag,group=group,measure=m,rows=len(r),pairs=n,observed=o,
                expected=round(e,6),delta_per_1000=round(1000*(o-e)/n,4),sheets=len(blocks),
                above=sum(x>1e-8 for x in blocks.values()),below=sum(x< -1e-8 for x in blocks.values()),
                min_leave_sheet_out_excess=round(o-e-max(blocks.values()),4),
                max_leave_sheet_out_excess=round(o-e-min(blocks.values()),4),variable_sites=room))
write('Interiors.csv',output)
