from collections import defaultdict,Counter
import sys,re,itertools,csv,hashlib
from pathlib import Path
pack=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources=pack.decode().split('===== BEGIN SOURCE: ')[1:6]
sheets={}
for t in sources[0].splitlines():
 if t.startswith('<f') and '$Q=' in t:
  k=dict(re.findall(r'\$(\w)=(\w)',t));sheets[t[1:t.index('>')]]=k['Q']+k['B']
def sheet(l):return sheets[l.split('.')[0]]
def get(src,kind='P0'):
 return dict(re.findall(r'^<(f[^,\n]+),.'+kind+r'>[ \t]+(.+)',src,re.M))
def walks(rows,n,breaks=False):
 for l,s in rows.items():
  for seg in s.replace('<%>','').replace('<$>','').split('|' if breaks else '<->'):
   p=re.split(r'(\.|<->)',seg);g=p[::2]
   for j in range(len(g)-n+1):
    a=tuple(g[j:j+n])
    if all(x.isascii() and x.isalnum() for x in a):
     yield l,a,''.join('|' if z=='<->' else '.' for z in p[2*j+1:2*(j+n)-1:2])
