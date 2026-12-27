"""A second implementation. Keep extended character codes and alphabet-specific signs literally."""
import re, sys, csv, itertools
from pathlib import Path
from collections import defaultdict
with open('literal.csv','w', newline='') as f:
 w=csv.writer(f)
 w.writerow('source brackets commas wrap pairs target_panels rival_panels rival'.split())
 for b in Path(sys.argv[1]).read_text().split('===== BEGIN SOURCE: ')[1:6]:
  src=b.split()[0]
  target='okcos.am' if src.startswith('GC') else 'oteos.aiin'
  for alt,commas,wrap in itertools.product(('first','block'),('join','split','block'),(0,1)):
   count=0
   D=defaultdict(set)
   for row in b.splitlines():
    m=re.match(r'^<(f(?:70v[12]|71[rv]|72[rv][123]|73[rv]))\.\d+,.Cc>\s+(.+)',row)
    if not m:continue
    page,s=m.groups()
    count+=1
    s=re.sub(r'<!\d\d:\d\d[^>]*>', '', s)
    s=re.sub(r'<[^>]*>', '?',s)
    s=re.sub(r'\[([^]:]+):[^]]+\]', r'\1' if alt=='first' else '?',s)
    a=s.replace('{','').replace('}','').replace(',',{'split':'.','join':'','block':'?'}[commas]).split('.')
    for x,y in zip(a,a[1:]+a[:wrap]):
     if x and y and '?' not in x+y: D[x+'.'+y].add(page)
   assert count==36
   nt=len(D.pop(target))
   mx=max(map(len,D.values()))
   w.writerow([src,alt,commas,wrap,len(D)+1,nt,mx,' '.join(sorted(k for k,v in D.items() if len(v)==mx))])
