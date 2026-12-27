"""Run python edges.py [project_sources] [output_dir]. Python 3.10+, standard library."""
import csv, hashlib, json, re, sys
from pathlib import Path
from collections import defaultdict, Counter

here = Path(__file__).resolve().parent
base = Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[1]/'project_sources'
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
summary=[];cases=[]
for kind,pg in pools.items():
    for page,pairs in pg.items():
        for p,q in pairs:
            if kind in ('drawing','line') and token(p)==token(q):
                cases.append(dict(kind=kind,left=rows[p[0]]['locus_id'],left_no=p[1]+1,
                    right=rows[q[0]]['locus_id'],right_no=q[1]+1,form=token(p),
                    page_pairs=len(pairs),other_right_matches=sum(token(u)==token(p) and u!=q for _,u in pairs)))
    for rule in ['all','swappable','different_pair','disjoint','different_lines']:
        n=obs=eligible=variable=same=0
        expect=self_contribution=0.
        for page,pairs in pg.items():
            start=n
            rhs={v for u,v in pairs}
            assert len(rhs)==len(pairs)
            for p,q in pairs:
                if rule=='swappable' and len(pairs)<2:continue
                # All permutation expectations are exact, no Monte Carlo.
                # For restricted donors use a per-focal mean, no bijection assumed.
                if rule in ('all','swappable'):donors=pairs
                elif rule=='different_pair':donors=[(u,v) for u,v in pairs if v!=q]
                elif rule=='disjoint':donors=[(u,v) for u,v in pairs if u!=p and v!=q and u!=q and v!=p]
                else:donors=[(u,v) for u,v in pairs if u[0] not in (p[0],q[0]) and v[0] not in (p[0],q[0])]
                if not donors:continue
                n+=1
                obs+=token(p)==token(q)
                hits=sum(token(v)==token(p) for u,v in donors)
                if rule in ("all","swappable","different_pair") and p in rhs:
                    same+=1
                    self_contribution+=1/len(donors)
                variable+=0<hits<len(donors)
                expect+=hits/len(donors)
            eligible+=n>start
        summary.append(dict(kind=kind,donors=rule,pages=eligible,pairs=n,observed=obs,
            expected=round(expect,6),mixed_match_options=variable,possible_self=same,self_component=round(self_contribution,6)))
        print(kind,rule,eligible,n,obs,round(expect,4),variable)
write('EdgeCounts.csv',summary)
write('EdgeRepeats.csv',cases)
