"""Retrospective sensitivity, across all five files. Run here with PACK."""
from collections import defaultdict,Counter
from pathlib import Path
from itertools import combinations
import csv,sys,re,hashlib
p=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(p).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources=p.decode().split('===== BEGIN SOURCE: ')[1:6]
sheets={}
for t in sources[0].splitlines():
 if t.startswith('<f') and '$Q=' in t:
  k=dict(re.findall(r'\$(\w)=(\w)',t));sheets[t[1:t.index('>')]]=k['Q']+k['B']
def first(s):
 return re.match('[a-zA-Z0-9]*',s.removeprefix('<%>').replace('.',''))[0]
def longest(a,b):
 for n in range(min(len(a),len(b)),0,-1):
  for i in range(len(a)-n+1):
   if a[i:i+n] in b:return a[i:i+n]
 return ''
with open('sensitivity.csv','w') as f,open('rivals.csv','w') as g:
 w=csv.writer(f);w.writerow('file rule limit pages pairs first second shorter above tie_incl_target best_other'.split())
 u=csv.writer(g);u.writerow('file rule limit page1 page2 first second'.split())
 for src in sources:
  v=src.split()[0];rows=dict(re.findall(r'^<(f[^,\n]+),.P0>[ \t]+(.+)',src,re.M))
  pages={l[:-2]:(first(s),first(rows[l[:-2]+'.2'])) for l,s in rows.items() if l.endswith('.1') and l[:-2]+'.2' in rows}
  for n in [8,10,12,16]:
   # Full flexibility inside each initial span, selected only after the published candidate was seen.
   vals=[]
   for a,b in combinations(pages,2):
    if sheets[a]==sheets[b]:continue
    x,y=[longest(s[:n],t[:n])for s,t in zip(pages[a],pages[b])]
    vals.append((min(len(x),len(y)),a,b,x,y))
   t=next(i for i in vals if set(i[1:3])=={'f18v','f21v'})
   hist=Counter(i[0] for i in vals);other=max(i[0] for i in vals if i!=t)
   w.writerow([v,'anywhere',n,len(pages),len(vals),*t[3:],t[0],sum(count for score,count in hist.items() if score>t[0]),hist[t[0]],other])
   for r in sorted(vals,reverse=True):
    if r[0]>=max(4,min(t[0],other)):u.writerow([v,'anywhere',n,*r[1:]])
