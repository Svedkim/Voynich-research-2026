"""python recount.py /path/to/voynich_transliteration_corpus_pack_v1.txt"""
from collections import defaultdict, Counter
from hashlib import sha256
from pathlib import Path
import re, sys
raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest() == "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52"
print("Source\tP0\tDistinct keys\tRepeated keys\tOccurrence count\tDifferent divisions\tIncludes multi-group interior")
seen=[]
for part in raw.decode().split("===== BEGIN SOURCE: ")[1:6]:
    name=part.split()[0]
    hits=defaultdict(list)
    rows = re.findall(r"^<(f[^,\n]+),.P0>[ \t]+(.+)", part, re.M)
    for loc,s in rows:
        if loc in ('f75v.46','f75v.47','f75v.48','f84r.15','f84r.21','f84r.22','f81v.18','f108r.48','f108v.52','f84r.23','f84r.24'):
            seen.append((name,loc,s))
        for n,clause in enumerate(s.replace('<%>','').replace('<$>','').split('<->')):
            gs=clause.split('.')
            for left in range(len(gs)-2):
                for stop in range(left+3,len(gs)+1):
                    run=gs[left:stop]
                    if any(not re.fullmatch('[a-zA-Z0-9]+',t) for t in run): break
                    key=(run[0],''.join(run[1:-1]),run[-1])
                    hits[key].append((loc,n,left,'.'.join(run[1:-1])))
    repeats={k:v for k,v in hits.items() if len(set(t[:3] for t in v))>1}
    print(name,len(rows),len(hits),len(repeats),sum(map(len,repeats.values())),
          sum(len({t[-1] for t in v})>1 for v in repeats.values()),
          sum(any('.' in t[-1] for t in v) for v in repeats.values()),sep='\t')
    if name=='ZL3b-n.txt':
        with open('zl.tsv','w') as out:
            print('left','center','right','locus','clause0','group0',sep='\t',file=out)
            for (l,_,r),v in sorted(repeats.items()):
                for loc,n,i,m in v: print(l,m,r,loc,n,i,sep='\t',file=out)
        print([v for v in repeats.values() if '.' in v[0][-1]],file=sys.stderr)
with open('native.tsv','w') as out:
    print('file','location','reading',sep='\t',file=out)
    for row in seen: print(*row,sep='\t',file=out)
