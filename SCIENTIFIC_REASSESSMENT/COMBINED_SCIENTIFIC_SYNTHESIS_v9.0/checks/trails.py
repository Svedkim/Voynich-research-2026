"""Exact conditional diagnostic on the uninterrupted interiors in neighbors.py.
Usage python trails.py project_sources output_folder. Standard library.
"""
import csv,hashlib,json,sys,math
from functools import lru_cache
from collections import Counter
from pathlib import Path
f=Path(sys.argv[1])/'01-voynich_step4a_line_records_v0.6.jsonl'
assert hashlib.sha256(f.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
def paths(s):
    edges=Counter(zip(s,s[1:]))
    options=list(edges)
    @lru_cache(None)
    def visit(prev,current,counts):
        if not any(counts):
            assert current==s[-1]
            return (1,0,0,0,0)
        total=first=second=0
        lo,hi=len(s),0
        for k,(a,b) in enumerate(options):
            if a!=current or counts[k]==0:continue
            n=list(counts)
            n[k]-=1
            ways,u,v,t,w=visit(a,b,tuple(n))
            if not ways: continue
            add=int(prev==b)
            total+=ways
            first+=u+ways*add
            second+=v+2*u*add+ways*add
            lo=min(lo,t+add)
            hi=max(hi,w+add)
        return (total,first,second,lo,hi)
    res=visit('',s[0],tuple(edges.values()))
    visit.cache_clear()
    return res
data=[]
for r in map(json.loads,f.open()):
    if r['drawing_boundary_count'] or len(r['tokens'])<6:continue
    for name,k in [('first',0),('last',-1)]:
        s=''.join(t[k] for t in r['tokens'][1:-1])
        obs=sum(a==b for a,b in zip(s,s[2:]))
        ways,u,v,t,w=paths(s)
        assert t<=obs<=w
        data.append(dict(edge=name,locus=r['locus_id'],sheet=r['physical_bifolio'],sequence=s,observed=obs,
                         mean=u/ways,variance=v/ways-(u/ways)**2,orders=ways,minimum=t,maximum=w))
with (Path(sys.argv[2])/'Trails.csv').open('w',newline='') as out:
    w=csv.DictWriter(out,fieldnames=list(data[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(data)
for name in ('first','last'):
    rr=[d for d in data if d['edge']==name]
    print(name,len(rr),sum(d['maximum']>d['minimum'] for d in rr),sum(d['observed'] for d in rr),
          sum(d['mean'] for d in rr),math.sqrt(sum(d['variance'] for d in rr)))
