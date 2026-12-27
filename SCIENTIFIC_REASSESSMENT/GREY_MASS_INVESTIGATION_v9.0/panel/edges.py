"""Compare exact bigram and outer-character choices on the same swaps.
Run python edges.py Step4A.jsonl ../refs in this folder.
"""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations,pairwise
from math import prod
import sys,csv,json
q=[r for r in map(json.loads,open(sys.argv[1])) if r['quire_code']=='T']
N=sum(r['token_count'] for r in q)
output=[]
def keys(x,y):
 return [(x[-1],y[0]),(x,y),(x[0],y[0]),(x[-1],y[-1]),(x[0],y[-1])]
def run(name,words=None,reading=None):
 samples=[];i=0
 for r in q:
  if reading is not None:
   seq=reading.get(r["locus_id"],[])
   if all(w and w.isalnum() for w in seq): samples.append((r["physical_bifolio"],seq))
   continue
  n=r['token_count']
  samples.append((r['physical_bifolio'],words[i:i+n]))
  i+=n
 if reading is None: assert i==len(words)==10093
 results=defaultdict(Counter)
 for sheet in sorted(set(s for s,t in samples)):
  train=[t for s,t in samples if s!=sheet]
  freq=Counter(w for t in train for w in t)
  tables=[Counter() for _ in range(5)]
  for t in train:
   for x,y in pairwise(t):
    for D,k in zip(tables,keys(x,y)):D[k]+=1
  for s,t in samples:
   if s!=sheet:continue
   for i,j in combinations(range(1,len(t)-1),2):
    x,y=t[i],t[j]
    if x==y or len(x)!=len(y):continue
    b=t.copy(); b[i],b[j]=y,x
    cuts=sorted({i-1,i,j-1,j})
    V=[[keys(h[k],h[k+1]) for k in cuts]for h in (t,b)]
    subsets=['all']
    if not(freq[x] or freq[y]):subsets+=['both_unseen']
    if not any(tables[1][k[1]] for v in V for k in v):subsets+=['no_known_pairs']
    if x[0]==y[0] and x[-1]==y[-1]:subsets+=['same_edges']
    if i>=2 and j<=len(t)-3:subsets+=['deep']
    for m,rule in enumerate(('end_start','whole','start_start','end_end','start_end')):
     a,bscore=[prod(1+tables[m][k[m]] for k in v)for v in V]
     sign=(a>bscore)-(a<bscore)
     for group in subsets:
      for unit in ['pool',sheet]:
       results[unit,group,rule][sign]+=1
 for (unit,group,rule),d in results.items():
  n=sum(d.values())
  output.append(dict(text=name,unit=unit,sample=group,rule=rule,trials=n,wins=d[1],ties=d[0],losses=d[-1],
              pct=round(100*(d[1]+.5*d[0])/n,3)))
run('Stars',[w for r in q for w in r['tokens']])
for f in sorted(Path(sys.argv[2]).glob('*.txt')):
 a=f.read_text().split();i=(len(a)-N)//2
 run(f.stem,a[i:i+N])
import runpy
sys.argv[1]=str(Path(sys.argv[1]).parent)
cases=runpy.run_path(str(Path(__file__).resolve().parents[1]/'critical'/'challenge.py'))['cases']
for label in ('Step4A','ZL_split','RF1b-e_join','RF1b-er_join','GC2a-n_join','IT2a-n_join'):
 run(label+'_plain',reading=cases[label])
with open('Edges.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(output[0]),lineterminator='\n')
 w.writeheader();w.writerows(output)
