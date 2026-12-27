"""python interiors.py PACK > interiors.tsv"""
import re,sys,collections,hashlib
from pathlib import Path
data=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
rows=collections.defaultdict(list)
print('ZL_sheet\trows\tdots\tdrawings\tm_dot\tg_dot\teither_dot\teither_dot_clean_next\tfinal_y_or_n')
for l in data.decode().split('===== BEGIN SOURCE: ')[1].splitlines():
 if l.startswith('<f') and '$Q=' in l:
  m=dict(re.findall(r'\$(\w)=(\w)',l)); k=m['Q']+m['B']
 if not re.match(r'^<f[^,]+,.P0>',l):continue
 s=re.sub(r'<(?!->)[^>]+>','',l).strip()
 rows[k].append(re.sub(r'\[[^]]*\]','?',s))
for k in ['A2','A3','C1','C2','C3','C4']:
 r=rows[k]
 print(k,len(r),sum(s.count('.') for s in r),sum(s.count('<->') for s in r),*(sum(bool(re.search(p,s)) for s in r) for p in [r'm\.',r'g\.',r'[mg]\.',r'[mg]\.[a-z]+(?=\.|<->|$)',r'[yn]$']),sep='\t')
