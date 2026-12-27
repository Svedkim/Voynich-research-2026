"""Condition the overlap scan on the same pairs as ASTRA 571."""
import sys,collections,random,math,itertools,csv
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'late'))
import compare as C
R=9999
audit=[];summary=[]
for v,d in C.data.items():
 bath,_=C.groups(d)
 W=collections.defaultdict(list); L=collections.defaultdict(list)
 for loc,h,_,_,ts in d:
  if loc in bath:
   for i,q in enumerate(C.windows(ts,4)):
    if q[:3]!=q[1:]:W[q].append((loc,i))
  if loc in C.s:
   for a,m,z in C.windows(ts,3):L[loc.split('.')[0],m].append((a,z))
 Q=set(x for q in W for x in (q[:3],q[1:]))
 bins=[]; support=collections.defaultdict(list);P={};observed=set()
 for (face,m),g in sorted(L.items()):
  a,z=zip(*g);usable={}
  for x in sorted(set(a)):
   for y in sorted(set(z)):
    k=(x,m,y)
    if k not in Q:continue
    hit=(k,face)
    support[k].append(face);usable[x,y]=hit
    P[hit]=1-math.comb(len(a)-a.count(x),z.count(y))/math.comb(len(a),z.count(y))
    if (x,y) in g:observed.add(hit)
  if usable:bins.append((a,list(z),usable))
 candidates=[]
 for q in sorted(W):
  for f,g in itertools.product(support[q[:3]],support[q[1:]]):
   if f==g:continue
   u=(q[:3],f);w=(q[1:],g)
   same=f[:-1]==g[:-1] and {f[-1],g[-1]}=={'r','v'}
   candidates.append((u,w,same))
   audit.append([v,' '.join(q),','.join(l for l,i in W[q]),f,g,int(same),int(u in observed and w in observed),P[u],P[w],P[u]*P[w]])
 rng=random.Random(840108)
 tally=[[],[]]
 for it in range(R+1):
  if it==0:events=observed
  else:
   events=set()
   for a,z,usable in bins:
    rng.shuffle(z)
    events.update(usable[key] for key in zip(a,z) if key in usable)
  hits=[same for u,w,same in candidates if u in events and w in events]
  tally[0].append(len(hits));tally[1].append(sum(hits))
 for k,counts in enumerate(tally):
  mean=sum(P[u]*P[w] for u,w,same in candidates if same or not k)
  summary.append([v,'opposite_faces' if k else 'different_pages',len(W),sum(s or not k for u,w,s in candidates),counts[0],mean,sum(counts[1:])/R,sum(c>=counts[0] for c in counts)/(R+1)])
for name,h,rows in [('bridge_support','source four bath_lines left_face right_face same_leaf observed p_left p_right expected',audit),('bridge_scan','source scope distinct_four feasible observed expected simulated_mean upper_tail',summary)]:
 with (root/(name+'.tsv')).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
