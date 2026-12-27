"""Usage: python both.py path_to_pack. Exact EVA or/y at starts on different pages.
Preserve all repeated locations in the table, one line per matched pair.
"""
import re,sys,csv,collections,hashlib,pathlib
pack=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
def inspect(s):
 pairs=collections.defaultdict(lambda:[[],[]])
 for line in s.splitlines():
    m=re.match(r'<(f\w+\.\d+),.P0>\s+(.*)',line)
    if not m: continue
    l,v=m.groups()
    a=v.strip().removeprefix('<%>').removesuffix('<$>').split('<->')[0].split('.')
    for n in [1,2]:
        if len(a)<n or not all(re.fullmatch('[a-z]+',x) for x in a[:n]):continue
        seq=''.join(a[:n])
        for i,suffix in enumerate(['or','y']):
            if seq.endswith(suffix):
                stem=seq[:-len(suffix)]
                if len(stem)>=5:pairs[stem][i].append((l,'.'.join(a[:n])))
 for stem,(rs,ys) in pairs.items():
    for l,u in rs:
        for r,v in ys:
            if l.split('.')[0]==r.split('.')[0]:continue
            yield (s.split()[0],stem,l,u,r,v,1+u.count('.'),1+v.count('.'))
with open('both.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('reading stem left or_form right y_form left_groups right_groups'.split())
 for i,s in enumerate(pack.decode().split('===== BEGIN SOURCE: ')[1:6]):
    if i==3:continue # non-EVA
    rows=list(inspect(s))
    print(s.split()[0],len(rows),collections.Counter(x[-2:] for x in rows))
    w.writerows(rows)
