"""Check same-edge recurrence by character, Currier group, sheet and uninterrupted stretch.
Run python returns.py project_sources output_folder. Standard library.
"""
import sys,hashlib,json,csv
from pathlib import Path
from collections import defaultdict,Counter
f=Path(sys.argv[1])/'01-voynich_step4a_line_records_v0.6.jsonl'
assert hashlib.sha256(f.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
T=defaultdict(Counter)
N=Counter()
for r in map(json.loads,f.open()):
    v=r['tokens']
    points=[0]+sorted(b['token_index_after_boundary'] for b in r['drawing_boundaries'])+[len(v)]
    family='plain' if len(points)==2 else 'split'
    for l,u in zip(points,points[1:]):
        if u-l<6: continue
        t=v[l+1:u-1]
        n=len(t)
        groups=['all','currier_'+str(r['currier_language']),'sheet_'+r['physical_bifolio']]
        pools=defaultdict(list)
        for a in t:pools[len(a)].append(a)
        for h in range(1,min(5,n)):
            for group in groups:N[family,group,h]+=n-h
            for a,b in zip(t,t[h:]):
                x,y=pools[len(a)],pools[len(b)]
                d=len(x)*(len(y)-int(x is y))
                for label,k in [('first',0),('last',-1)]:
                    hits=Counter(i[k] for p,i in enumerate(x) for q,j in enumerate(y) if (x is not y or p!=q) and i[k]==j[k])
                    for group in groups:
                        c=T[family,group,h,label]
                        c['expected']+=sum(hits.values())/d
                        if a[k]==b[k]:c['observed']+=1
                    for ch,count in hits.items():
                        c=T[family,'char_'+ch,h,label]
                        c['expected']+=count/d
                        if a[k]==b[k]==ch:c['observed']+=1
with open(Path(sys.argv[2])/'Returns.csv','w',newline='') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow('sample group lag edge pairs observed expected delta'.split())
    for (family,g,h,label),c in sorted(T.items()):
        w.writerow((family,g,h,label,N[family,'all' if g.startswith('char_') else g,h],c['observed'],round(c['expected'],6),round(c['observed']-c['expected'],6)))
