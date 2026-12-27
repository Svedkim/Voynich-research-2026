"""Secondary sensitivity to endpoint profiles. Run after compare.py and hand1.py."""
from pathlib import Path
from collections import defaultdict
from statistics import mean
from itertools import permutations, product
from math import prod
import csv
root=Path(__file__).resolve().parent
R=defaultdict(lambda:defaultdict(dict))
for f in ('depth_pairs','hand1_depths'):
    for r in csv.DictReader((root/(f+'.csv')).open()):
        if f=='depth_pairs' and r['metric'] in ('cos','four'):m=r['metric'];v=r['gain']
        elif f=='hand1_depths' and r['method']=='pairs':m=r['source'];v=r['local']
        else:continue
        R[m][r['q']][int(r['i']),int(r['j'])]=float(v)
results=[]
for m,groups in R.items():
    for profile,fn in [('linear',lambda x:x),('both_ends',lambda x:int(x in (1,4))),('centre',lambda x:int(x==4)),('outside',lambda x:int(x==1))]:
        choices={}
        for q,loss in groups.items():
            d=sorted({k for p in loss for k in p});n=len(d)
            levels=[fn(i) for i in d]
            if n<=2 or len(set(levels))==1:continue
            a=[]
            for p in permutations(levels):
                y={k:u-mean(levels) for k,u in zip(d,p)}
                a.append(-2*sum(y[i]*y[j]*x for (i,j),x in loss.items())/sum(z*z for z in y.values())*n/(n-1))
            choices[q]=a
        for omit in ['']+sorted(choices):
            W=[v for q,v in choices.items() if q!=omit]
            vals=[sum(z) for z in product(*W)]
            ge=sum(x>=vals[0]-1e-8 for x in vals)
            results.append(dict(measure=m,profile=profile,omit=omit,groups=''.join(q for q in choices if q!=omit),orderings=len(vals),ge=ge,upper=ge/len(vals)))
with (root/'shapes.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=results[0],lineterminator='\n');w.writeheader();w.writerows(results)
