"""Optional derivation of the anonymous, unordered inventory inputs from Step 4A.
Usage: python3 extract.py /path/to/step4a.jsonl output_directory
"""
from pathlib import Path
import hashlib, json, csv, sys
from collections import defaultdict,Counter

src,out=Path(sys.argv[1]),Path(sys.argv[2])
out.mkdir(exist_ok=True,parents=True)
assert hashlib.sha256(src.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
# Surviving positions from Table 5, ordinary gatherings 1–7 and 13.
# B-4 is a single remaining leaf. M-1 and all of T are outside the analysis.
starts=dict(zip("ABCDEFGM",(1,9,17,25,33,41,49,75)))
layout={}
for q,start in starts.items():
    n=5 if q=='M' else 4
    for j in range(n):
        if q=='M' and j==0:continue
        layout[f'{q}-{j+1}']=(start+j,start+2*n-1-j)
lines=defaultdict(list)
for row in map(json.loads,src.read_text(encoding='utf8').splitlines()):
    q,b=row['quire_code'],row['physical_bifolio']
    if q=='T' or b=='M-1' or q not in starts:continue
    assert b in layout and b[0]==q
    assert row['page_id'] not in ('f75r','f75v','f84r','f84v','f108r','f108v') and not b.startswith('T-')
    lines[b].append(row)
assert lines.keys()==layout.keys()
def fieldgroup(row):
    return (row['illustration_code'],row['currier_language'],row['lfd_hand'])
# Build the comparison blocks from metadata alone.
members=defaultdict(list)
frame={}
for b,(x,y) in layout.items():
    pages=['f'+str(z)+side for z in (x,y) for side in 'rv']
    records=lines[b]
    have={r['page_id'] for r in records}
    assert have<=set(pages)
    strata=sorted({fieldgroup(r) for r in records})
    block=b[0]+'_'+''.join(strata[0]) if len(strata)==1 else ''
    why='incomplete' if len(have)<4 else 'mixed illustration class' if not block else ''
    if not why:members[block].append(b)
    frame[b]=[b,x,y,' '.join(p for p in pages if p in have),' '.join(''.join(t) for t in strata),block,why,pages]
with (out/'eligibility.csv').open('w',newline='',encoding='utf8') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['sheet','early','late','pages','illustration_currier_hand','block','decision'])
    for b,(sheet,x,y,pages,codes,block,why,_) in frame.items():
        w.writerow([b,x,y,pages,codes,block,why or ('used' if len(members[block])>=2 else 'no matched sheet')])
# Use a distinct namespace in each block. No word strings, positions or line order are stored.
with (out/'inventories.csv').open('w',newline='',encoding='utf8') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['block','sheet','early','late','page','position','groups','types','counts','interior','p0'])
    for block,sheets in sorted(members.items()):
        if len(sheets)<2:continue
        ids={}
        def dump(words):
            cnt=Counter(ids.setdefault(k,len(ids)+1) for k in words)
            return ' '.join(f'{n}:{cnt[n]}' for n in sorted(cnt))
        for b in sheets:
            for j,p in enumerate(frame[b][-1],start=1):
                rows=[r for r in lines[b] if r['page_id']==p]
                full=[w for r in rows for w in r['tokens']]
                inner=[w for r in rows for w in r['tokens'][1:-1]]
                p0=[w for r in rows if r['locus_type']=='P0' for w in r['tokens']]
                assert len(full)==sum(r['token_count'] for r in rows)
                w.writerow([block,b,*layout[b],p,j,len(full),len(set(full)),dump(full),dump(inner),dump(p0)])

# Worked example in README, selected after scoring. This only verifies
# the transcriptions already used for the first three matched sheets.
for b,n in zip(('A-2','A-3','A-4'),(2,6,1)):
    words=[Counter(w for r in lines[b] if r['page_id']==p for w in r['tokens']) for p in frame[b][-1]]
    common=set.intersection(*(set(d) for d in words))
    assert len(common)==n
    if b=='A-3':
        assert common=={'chol','chor','cthy','daiin','or','s'}
        print(b,[(z,[d[z] for d in words]) for z in sorted(common)])
