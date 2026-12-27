"""Run after mask.py with the same arguments."""
import csv,json,sys
from pathlib import Path
from collections import defaultdict,Counter
from math import log2
import numpy as np
D=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent
rows=defaultdict(list);loc={}
for r in map(json.loads,Path(sys.argv[1]).read_text().splitlines()):
    p=r['page_id']
    loc[r['locus_id']]=(p,len(rows[p]))
    rows[p].append(r['tokens'])
def frame(w):return w[0]+str(len(w))+w[-1]
modes=['near','far','page','prev','earlier','paired_near','paired_far']
result=defaultdict(lambda:defaultdict(lambda:np.zeros((len(modes)+4,6))))
for t in csv.DictReader((D/'Predictions.csv').open()):
    if int(t['options'])<2:continue
    s=t['sheet'];kind='Q20' if s.startswith('T-') else 'other'
    p,i=loc[t['locus']];page=rows[p];w=t['answer'];f=t['frame']
    assert page[i][int(t['ordinal'])-1]==w and f==frame(w)
    known=bool(t['base_bits']);bits=float(t['base_bits'] or 0)
    def inside(d):return 0<=i+d<len(page)
    n=[d for d in (-3,-2,-1,1,2,3) if inside(d)]
    shift=lambda d:d+3 if d>0 else d-3
    a=[d for d in n if inside(shift(d))]
    b=[shift(d) for d in a]
    far=[shift(d) for d in n if inside(shift(d))]
    windows=[n,far,[j-i for j in range(len(page)) if j!=i],[d for d in n if d<0],[d for d in far if d<0],a,b]
    x=[]
    for window in windows:
        c=Counter(v for d in window for v in page[i+d] if frame(v)==f)
        gain=log2(.9+.1*c[w]/sum(c.values())*2**bits) if known and c else 0
        x.append([known,known and bool(c),known and w in c,not known,not known and w in c,gain])
    x.append([known,0,0,not known,0,x[-2][-1]-x[-1][-1]])
    x.append([known,0,0,not known,0,bits-float(t['near_bits'] or 0)])
    direct=x[-1][-1]
    for alpha in (.1,.5):x.append([known,0,0,not known,0,log2(1-alpha+alpha*2**direct)])
    for group in ('all',kind,s):result[group][s]+=np.array(x)
fields='sample model sheets known donors_with_frame donors_with_answer absent absent_recovered_in_list mean_gain_bits lower upper positive_sheets'.split()
with (D/'Local.csv').open('w',newline='') as g:
    z=csv.writer(g,lineterminator='\n');z.writerow(fields)
    for group,by in sorted(result.items()):
        X=np.stack(list(by.values()));N=len(by)
        wt=np.random.default_rng(401).multinomial(N,np.ones(N)/N,size=9999)
        q=np.quantile((wt@X[:,:,-1])/(wt@X[:,:,0]),[.025,.975],axis=0)
        for k,name in enumerate(modes+['paired_difference','adjacent_model','blend10','blend50']):
            r=X[:,k].sum(0)
            z.writerow([group,name,N,*map(int,r[:5]),round(r[5]/r[0],7),*np.round(q[:,k],7),sum(X[:,k,-1]>0)])
