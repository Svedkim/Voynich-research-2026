"""Manual mask-to-locus index after reading the scans. No implied plant identity."""
import csv,sys,re
from pathlib import Path
sources=Path(sys.argv[1]).read_text().split('===== BEGIN SOURCE: ')[1:6]
with open('key.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['row','locus','class','from_start_Lf','from_end_Lf','block(s)']+[s.split()[0] for s in sources])
 for row,p,blocks in [('A','f88r','1 2 3 4 5 6'.split()),('B','f99v','vessel 1 2+3 4 5+6 7 8 9 10'.split())]:
  for i,block in enumerate(blocks):
   loc=p+'.'+str(i+1)
   lookup=[re.search('^<'+re.escape(loc)+r',.(L[cf])>[ \t]+(.+)',s,re.M) for s in sources]
   w.writerow([row,loc,lookup[0][1],i or '',len(blocks)-i if i else '',block]+[re.sub('<![^>]*>','',m[2]) for m in lookup])
