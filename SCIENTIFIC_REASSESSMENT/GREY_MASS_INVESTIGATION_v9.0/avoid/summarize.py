"""Tabulate simulated nulls, enumerate necessary triple overlap constraints."""
import csv,collections,statistics as st,itertools,json,sys
from pathlib import Path
out=Path(__file__).resolve().parent
names=['full','T','other_B','A','unclassified']
L=[json.loads(x) for x in Path(sys.argv[1]).read_text().splitlines()]
def group(x):return 1 if x['quire_code']=='T' else {'A':3,'B':2,None:4}[x['currier_language']]
def save(name,rows):
 with (out/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
counts={}
evidence=[]
for g in range(5):
 for n in (3,4,5):
  c=collections.defaultdict(list)
  for x in L:
   if g and group(x)!=g:continue
   u=x['tokens']
   for i in range(len(u)-n+1):
    c[tuple(u[i:i+n])].append((group(x),i>0,i+n<len(u),x['locus_id'],i+1,x['physical_bifolio'],any(i<q['token_index_after_boundary']<i+n for q in x['drawing_boundaries'])))
  counts[g,n]=c
  if g==0:
   for t,r in c.items():
    if len(r)>1:
     for a,b,d,l,i,s,k in r:
      evidence.append(dict(size=n,forms=' '.join(t),copies=len(r),group=names[a],sheet=s,locus=l,start=i,cross_drawing=int(k)))
save('Occurrences.csv',evidence)
def paths(c,n):
 triples={k for k,v in c.items() if len(v)>=2}
 paths=triples
 for _ in range(n-3):
  paths={p+(t[-1],) for p in paths for t in triples if p[-2:]==t[:2]}
 return sorted(paths)
# Check necessary resources independently at each triple. Endpoints' roles
# are fixed by the simulation. This ignores simultaneous completion outside
# candidate windows, so positive results are upper bounds only.
def supply(c,segments):
 wanted=collections.defaultdict(list)
 for g,t in segments:
  for i in range(len(t)-2):
   wanted[g,t[i:i+3]].append((i>0,i+3<len(t)))
 for (g,k),req in wanted.items():
  eligible=[(b,d) for a,b,d,*rest in c[k] if a==g]
  if len(eligible)<len(req):return False
  if not any(all(b>=left and d>=right for (b,d),(left,right) in zip(perm,req)) for perm in itertools.permutations(eligible,len(req))):return False
 return True
op=[]
for g in range(5):
 c=counts[g,3]
 groups=[g] if g else list(range(1,5))
 for n in [4,5]:
  test=paths(c,n)
  for t in test:
   disjoint=any(supply(c,[(a,t),(b,t)]) for a,b in itertools.combinations_with_replacement(groups,2))
   overlap=any(supply(c,[(a,t+t[-z:])]) for z in range(1,n) if t[z:]==t[:-z] for a in groups)
   op.append(dict(group=names[g],size=n,candidate=' '.join(t),passes_supply=int(disjoint or overlap),observed=int(len(counts[g,n].get(t,[]))>=2)))
  print(names[g],n,len(test),sum(r['passes_supply'] for r in op if r['group']==names[g] and r['size']==n))
save('TriplePaths.csv',op)
rows=[]
for i in range(1,9):
 by=collections.defaultdict(list)
 for r in csv.DictReader((out/f'temp_{i}.csv').open()):
  by[(r['mode'],int(r['group']),int(r['size']))].append(r)
 for (mode,g,n),r in by.items():
  c=counts[g,n]
  assert sum(len(z) for z in c.values())==int(r[0]['windows'])
  assert sum(len(z)>1 for z in c.values())==int(r[0]['types'])
  assert sum(len(z)*(len(z)-1)//2 for z in c.values())==int(r[0]['pairs'])
  for m in list(r[0])[4:-1]:
   if not r[0][m] or (n!=3 and m in ('changed_continuations','changed_length_lines')):continue
   obs=int(r[0][m])
   x=sorted(int(t[m]) for t in r[1:])
   D=len(x)
   if (i in (1,2,6,7,8) or n==3) and m=='windows':assert x[0]==x[-1]==obs
   if i in (5,8) and n==3 and m=='types':assert x[0]==x[-1]==obs
   lo=(1+sum(t<=obs for t in x))/(D+1)
   hi=(1+sum(t>=obs for t in x))/(D+1)
   rows.append(dict(mode=mode,group=names[g],size=n,metric=m,observed=obs,draws=D,mean=round(st.mean(x),5),sd=round(st.stdev(x),5),min=x[0],q025=x[int(.025*D)],q975=x[int(.975*D)],max=x[-1],p_low=lo,p_high=hi,zero_draws=x.count(0)))
save('Avoidance.csv',rows)
