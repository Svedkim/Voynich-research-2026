"""python survey.py /path/to/voynich_transliteration_corpus_pack_v1.txt"""
from collections import defaultdict,Counter
from hashlib import sha256
from pathlib import Path
import sys,re,csv
pack=Path(sys.argv[1]).read_bytes()
assert sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
files=pack.decode().split('===== BEGIN SOURCE: ')[1:6]
maps={}
sources={}
for i,b in enumerate(files):
    name=b.split()[0]
    rows=sources[name]={}
    for l in b.splitlines():
        if i==0 and l.startswith('<f') and '$Q=' in l:
            m=dict(re.findall(r'\$(\w)=(\w)',l))
            maps[l[1:l.index('>')]]=m
        hit=re.match(r'^<(f[^,]+),.P0>\s+(.+)',l)
        if hit:
            rows[hit[1]]=re.sub(r'<(?!->)[^>]+>','',hit[2]).strip()
def write(file,keys,rows):
    with open(file,'w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(keys.split())
        w.writerows(rows)
summary=[]
examples=set(['f23v.8','f23r.6','f2v.5','f3r.2','f3r.4','f3r.5','f3r.6','f3r.7'])
for i,(name,rows) in enumerate(sources.items()):
    if i==3:continue # different alphabet
    sheets=defaultdict(list)
    for loc,row in rows.items():
        page=loc.split('.')[0]
        if i==0 and re.search(r'(?:^|[.,]|<->)daiin\.dam(?=[.,]|<->|$)',row):
            examples.add(loc)
        if not re.fullmatch('f[0-9]+[rv]',page) or int(page[1:-1])>56: continue
        meta=maps[page]
        sheet=meta['Q']+meta['B']
        s=re.sub(r'\[[^]]*\]','?',row)
        # A mark must have an ensuing full dot group within its uninterrupted run.
        inside=any(re.search('[mg]',part.rsplit('.',1)[0]) for part in s.split('<->') if '.' in part)
        sheets[sheet].append((loc,page,s,inside))
        if i==0 and sheet in {'A2','A3','C1','C2','C3','C4'} and re.search('[mg]',s):examples.add(loc)
    for key,v in sorted(sheets.items()):
        bypage=Counter(p for _,p,s,_ in v if s.endswith('m'))
        pages=dict.fromkeys(p for _,p,_,_ in v)
        summary.append([name,key,','.join(sorted(set(maps[p]['L']+maps[p]['H'] for p in pages))),len(v),sum(bypage.values()),sum(s.endswith('g') for _,_,s,_ in v),sum('m' in s or 'g' in s for _,_,s,_ in v),sum(x for *_,x in v),sum('m.' in s for _,_,s,_ in v),' '.join(p+'='+str(bypage[p]) for p in pages)])
write('sheets.tsv','file sheet CurrierHand P0 final_m final_g rows_m_or_g rows_m_or_g_before_dot_within_run rows_with_m_dot m_by_page',summary)
write('readings.tsv','locus '+' '.join(sources),[[loc]+[r.get(loc,'') for r in sources.values()] for loc in sorted(examples,key=lambda t:(int(re.match('f([0-9]+)',t)[1]),t.split('.')[0][-1],int(t.split('.')[1])))])
