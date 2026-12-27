import csv,sys,re,hashlib
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
with open('starts.csv','w') as f,open('readings.csv','w') as g,open('counts.csv','w') as h:
    write,other,count=[csv.writer(j,lineterminator='\n').writerow for j in (f,g,h)]
    write(['source','id','a','b','c','end','subsequent_P0_id','subsequent_last'])
    other(['source','id','text'])
    count(['source','triples','third_shy','a_t','a_t_c_shy','b_shor','b_shor_c_shy','a_t_b_shor','a_t_b_shor_c_shy'])
    for src in raw.decode().split('===== BEGIN SOURCE: ')[1:6]:
        name=src.split()[0]
        rows=[(m[1],m[2].strip().removeprefix('<%>').removesuffix('<$>')) for m in re.finditer(r'^<(f\w+\.\d+),.P0>[ \t]+(.+)',src,re.M)]
        ns=[0]*8
        for i,(p,v) in enumerate(rows):
            if p in ['f11r.5','f18r.5','f18v.1','f21v.1','f23r.6','f23v.6']:other([name,p,v])
            if 'GC' in name: continue
            tri=v.split('<->')[0].split('.')[:3]
            if len(tri)!=3 or not all(re.fullmatch('[a-z]+',j) for j in tri): continue
            a,b,c=tri
            T,B,Y=a.startswith('t'),b=='shor',c.endswith('shy')
            for j,ok in enumerate([True,Y,T,T and Y,B,B and Y,T and B,T and B and Y]):ns[j]+=ok
            if B or (T and Y):
                q,w=rows[i+1] if i+1<len(rows) else ('','')
                if q.split('.')[0]!=p.split('.')[0]:q=w=''
                write([name,p,a,b,c,v.split('.')[-1],q,w.split('.')[-1]])
        if sum(ns):count([name]+ns)
with open('rivals.csv','w') as f:
    write=csv.writer(f,lineterminator='\n').writerow
    write(['source','locus','first3','target','other_page_first','any_field_elsewhere_n'])
    for src in raw.decode().split('===== BEGIN SOURCE: ')[1:6]:
        name=src.split()[0]
        if 'GC' in name:continue
        lines={m[1]:re.split(r'<->|\.',m[2].strip().removeprefix('<%>').removesuffix('<$>')) for m in re.finditer(r'^<(f\w+\.\d+),.P0>[ \t]+(.+)',src,re.M)}
        for p,a,b,c in [r[1:5] for r in list(csv.reader(open('starts.csv')))[1:] if r[0]==name and r[2].startswith('t') and r[4].endswith('shy')]:
            target=a+'shy'
            others={l:t for l,t in lines.items() if l.split('.')[0]!=p.split('.')[0]}
            write([name,p,'.'.join([a,b,c]),target,' '.join(l for l,t in others.items() if t[0]==target),sum(t.count(target) for t in others.values())])
with open('paragraphs.csv','w') as f:
    write=csv.writer(f,lineterminator='\n').writerow
    write(['ZL_locus','first','second','third_raw','marked'])
    for m in re.finditer(r'^<(f\w+\.\d+),.P0>[ \t]+(.+)',raw.decode().split('===== BEGIN SOURCE: ')[1],re.M):
        v=m[2].strip()
        a=v.removeprefix('<%>').removesuffix('<$>').split('<->')[0].split('.')
        if len(a)>=2 and all(re.fullmatch('[a-z]+',x) for x in a[:2]) and (a[0].startswith('t') or a[1]=='shor'):
            write([m[1],*a[:2],a[2] if len(a)>2 else '',int(v.startswith('<%>'))])
