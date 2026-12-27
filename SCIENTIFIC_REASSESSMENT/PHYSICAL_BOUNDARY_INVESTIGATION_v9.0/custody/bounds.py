"""Outcome-masked form-choice support ceilings. Only Step 4A is read.
Run python bounds.py [path/to/Step4A.jsonl]. Requires NumPy and SciPy >=1.9.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import csv
import hashlib
import json
import sys
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv)>1 else next((HERE.parents[1]/"project_sources").glob("01-*.jsonl"))
assert hashlib.sha256(SRC.read_bytes()).hexdigest() == "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b"

def read():
    rows = {}
    paragraphs = defaultdict(list)
    pages = defaultdict(set)
    for line in SRC.read_text().splitlines():
        r = json.loads(line)
        i = r['locus_id']
        assert i not in rows
        role = r['paragraph_start'],r['paragraph_end']
        assert role[0] == (r['line_in_paragraph']==0)
        assert role[1] == r['paragraph_last']
        paragraphs[r['page_id'],r['paragraph_index']].append((r['line_in_paragraph'],role))
        pages[r['page_id']].add((r['physical_bifolio'],r['lfd_hand'],r['illustration_code']))
        sites = []
        for pos,(prev,word) in enumerate(zip(r['tokens'],r['tokens'][1:]),2):
            if word.startswith(('o','qo')):
                # Immediately collapse either variant. Include the bare o base.
                sites.append((word.removeprefix('q'),prev[-1],r['lfd_hand'],r['illustration_code'],pos,role))
        rows[i] = (r['page_id'],r['physical_bifolio'],r['quire_code'],r['illustration_code'],role,r['locus_type'],sites)
    assert len(rows)==3986 and len(paragraphs)==707
    assert all(len(v)==1 for v in pages.values())
    for seq in paragraphs.values():
        assert sorted(seq)==[(k,(k==0,k==len(seq)-1)) for k in range(len(seq))]
    return rows

def pack(groups,meta,detail=False):
    """Integer row assignments, exactly 4 per set. Optional extrema over all optima."""
    if not groups: return dict(max_sets=0,min_sheets=0,max_sheets=0,min_bases=0,max_bases=0,least_largest_base=0,most_largest_base=0)
    bound,eq,lower,upper=[],[],[],[]
    def var(cap=1):
        bound.append(cap)
        return len(bound)-1
    def constrain(d,lo,hi):
        eq.append(d); lower.append(lo); upper.append(hi)
    def solve(obj):
        ri,ci,z = zip(*((i,j,v) for i,expr in enumerate(eq) for j,v in expr.items()))
        A=coo_matrix((z,(ri,ci)),shape=(len(eq),len(bound))).tocsc()
        c=np.zeros(len(bound))
        for j,v in obj.items(): c[j]=v
        sol=milp(c,integrality=np.ones(len(c)),bounds=Bounds(0,bound),
            constraints=LinearConstraint(A,lower,upper),options={'mip_rel_gap':0.0})
        assert sol.success and sol.fun-sol.mip_dual_bound < 0.5 and abs(sol.fun-round(sol.fun))<1e-6, sol.message
        x=np.rint(sol.x)
        assert ((A@x>=lower)&(A@x<=upper)).all() and ((x>=0)&(x<=bound)).all()
        assert abs(sol.fun-c@x)<1e-6
        return int(c@x)
    byrow,bysheet,bybase=defaultdict(list),defaultdict(list),defaultdict(list)
    totals={}
    for key,ids in groups.items():
        n=var(len(ids)//4)
        totals[n]=1
        bybase[key[0]].append(n)
        expr={n:-4}
        for i in ids:
            u=var()
            byrow[i].append(u); bysheet[meta[i][1]].append(u)
            expr[u]=1
        constrain(expr,0,0)
    for us in byrow.values(): constrain(dict.fromkeys(us,1),0,1)
    best=-solve(dict.fromkeys(totals,-1))
    ans=dict(max_sets=best)
    if not detail: return ans
    constrain(totals,best,best)
    for name,bins in [('sheets',bysheet),('bases',bybase)]:
        active=[]
        for us in bins.values():
            v=var(); active.append(v)
            expr=dict.fromkeys(us,1)
            constrain({**expr,v:-1},0,np.inf)
            constrain({**expr,v:-sum(bound[j] for j in us)},-np.inf,0)
        ans['min_'+name]=solve(dict.fromkeys(active,1))
        ans['max_'+name]=-solve(dict.fromkeys(active,-1))
    top=var(best)
    for us in bybase.values():
        expr=dict.fromkeys(us,1)
        constrain({**expr,top:-1},-np.inf,0)
    ans['least_largest_base']=solve({top:1})
    ans['most_largest_base']=max(-solve(dict.fromkeys(us,-1)) for us in bybase.values())
    return ans

def save(name,records):
    with (HERE/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
        w.writeheader(); w.writerows(records)

def check_primary(groups,meta,best):
    # Independent upper certificate. Two separate pairs of strata cannot
    # simultaneously supply eight distinct rows per pair.
    sets=[set(ids) for ids in groups.values()]
    assert Counter(map(len,sets))=={4:12,5:7,6:1,7:1}
    conflicts=[(i,j,len(a|b)) for (i,a),(j,b) in combinations(enumerate(sets),2) if len(a|b)<8]
    assert sorted(t for i,j,t in conflicts)==[6,7]
    assert len({k for i,j,t in conflicts for k in (i,j)})==4
    assert best==len(sets)-len(conflicts)==19
    for idx,expected in [(0,{1:78,2:9}),(1,{1:49,2:13,3:7})]:
        counts=Counter(n for ids in sets for n in Counter(meta[i][idx] for i in ids).values())
        assert counts==expected

def census():
    rows=read()
    metrics,clusters=[],[]
    for scope in ['herbal_inner','herbal_all','prose_all']:
        for reserve in [True,False]:
            meta={i:r for i,r in rows.items() if (not reserve or r[2]!='A')
                  and (scope=='prose_all' or r[3]=='H')
                  and (scope!='herbal_inner' or not any(r[4]))}
            for same in [False,True]:
                groups=defaultdict(list)
                for i,r in meta.items():
                    for k in r[-1]: groups[k+(r[0] if same else None,)].append(i)
                g={k:ids for k,ids in groups.items() if len(ids)>=4}
                involved=set(i for ids in g.values() for i in ids)
                bybase=Counter()
                for k,ids in g.items(): bybase[k[0]]+=len(ids)//4
                opts=pack(g,meta,scope!='prose_all')
                item=dict(scope=scope,quire_A='reserved' if reserve else 'included',
                    geography='one_page' if same else 'any_page',
                    input_rows=len(meta),input_pages=len(set(r[0] for r in meta.values())),
                    input_sheets=len(set(r[1] for r in meta.values())),
                    pooled_sites=sum(map(len,groups.values())),strata=len(groups),
                    strata_ge4=len(g),sites_ge4=sum(map(len,g.values())),rows_ge4=len(involved),
                    pages_ge4=len(set(meta[i][0] for i in involved)),
                    sheets_ge4=len(set(meta[i][1] for i in involved)),bases_ge4=len(bybase),
                    sum_floor=sum(bybase.values()),**opts)
                metrics.append(item)
                print(item,flush=True)
                if scope=='herbal_inner' and reserve and not same:
                    check_primary(g,meta,opts['max_sets'])
                    for base in bybase:
                        sub={k:v for k,v in g.items() if k[0]==base}
                        rr=set(i for ids in sub.values() for i in ids)
                        clusters.append(dict(strata=len(sub),sizes=' '.join(map(str,sorted(map(len,sub.values()),reverse=True))),
                            distinct_endings=len(set(k[1] for k in sub)),distinct_ordinals=len(set(k[4] for k in sub)),
                            rows=len(rr),pages=len(set(meta[i][0] for i in rr)),sheets=len(set(meta[i][1] for i in rr)),
                            standalone_max_sets=pack(sub,meta)['max_sets']))
    clusters.sort(key=lambda r:(r['standalone_max_sets'],r['rows'],r['sheets']),reverse=True)
    save("support.csv",metrics)
    save("base_clusters.csv",[dict(base_id=f'B{n:02}',**r) for n,r in enumerate(clusters,1)])
if __name__=='__main__': census()
