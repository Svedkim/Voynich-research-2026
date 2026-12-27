"""ZL only. Derive pools and check combinatorics from the v1 pack."""
import sys,hashlib,math,re
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
counts=defaultdict(Counter)
pools=defaultdict(Counter)
for loc,s in re.findall(r'^<(f[^,\n]+),.P0>[ \t]+(.+)',raw.decode().split('===== BEGIN SOURCE: ')[1],re.M):
 for run in s.replace('<%>','').replace('<$>','').split('<->'):
  w=run.split('.')
  for i in range(len(w)-2):
   for j in range(i+2,len(w)):
    if not all(re.fullmatch(r'[a-zA-Z0-9]+',g) for g in w[i:j+1]):break
    m=''.join(w[i+1:j]);div='.'.join(w[i+1:j])
    counts[w[i],m,w[j]][div]+=1
    pools[m][div]+=1
rep={k:v for k,v in counts.items() if sum(v.values())>1}
print(len(rep),sum(sum(v.values())for v in rep.values()),'mixed',sum(len(v)>1 for v in rep.values()),pools['shedyqokedy'])
exposed=Counter(k[1] for k,v in rep.items() if len(pools[k[1]])>1)
assert all(sum(v.values())==2 for k,v in rep.items() if k[1] in exposed)
E=F(0);P=F(1);choose=math.comb
for name,m in sorted(exposed.items()):
 a,r=sorted(pools[name].values(),reverse=True)
 n=a+r
 # P(unmixed for all pairs). j complete pairs receive two rare divisions;
 # remaining rare divisions must land outside all repeated pairs.
 q=F(sum(choose(m,j)*choose(n-2*m,r-2*j) for j in range(min(m,r//2)+1)),choose(n,r))
 P*=q; E+=m*F(2*r*(n-r),n*(n-1))
 print(name,n,r,m,float(q))
print('Expected mixed',E,float(E),'P(zero)',P,float(P))
