"""Run from this directory with the native v1 pack followed by Step 4a v0.6 JSONL."""
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path
import csv,json,re,sys
from plates import read,random,sha

def write(stem,rows):
    with open(stem+'.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def get_sites(pack,step):
    assert sha(Path(pack).read_bytes())=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
    assert sha(Path(step).read_bytes())=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
    gc=Path(pack).read_text().split('===== BEGIN SOURCE: GC2a-n.txt')[1].split('===== END SOURCE:')[0]
    pages=('f108v','f111r')
    for p in pages:
        r=next(z for z in map(json.loads,Path(step).read_text().splitlines()) if z['page_id']==p)
        assert r['physical_bifolio']=='T-6' and r['lfd_hand']=='3'
    counts=defaultdict(Counter)
    sites={}
    for row in gc.splitlines():
        if not (m:=re.match(r'<(f[^.>]+)\.([^,>]+),[^>]+>\s+(.+)',row)):continue
        p,line,text=m.groups()
        for t in re.finditer(r'h(C|cc)([78])9',text):
            c,d=t.groups()
            counts[p][c+d]+=1
            sites[p,d,c,str(counts[p][c+d])]=dict(line=line,offset=t.start(),chunk=text[:t.start()].split('.')[-1]+text[t.start():].split('.')[0])
    census=[]
    for p,n in counts.items():
        row={k:n[k] for k in ['C7','cc7','C8','cc8']}
        census.append(dict(page=p,**row,min_cell=min(row.values())))
    assert {r['page'] for r in census if r['min_cell']>=4}==set(pages)
    write('census',census)
    cases=read('centres')
    random.Random(1006208).shuffle(cases)
    assert len({(r['page'],r['context'],r['class'],r['rank']) for r in cases})==32
    rows=[]
    for i,r in enumerate(cases,1):
        assert r['page'] in pages and 1<=int(r['rank'])<=4
        t=sites[r['page'],r['context'],r['class'],r['rank']]
        rows.append(dict(tile=i,**r,**t,key='A' if r['class']=='C' else 'B'))
    write('key',rows)
    return rows

def tally(rows):
    vals=Counter()
    for r in rows:
        a,b,k=r['R1'],r['R2'],r['key']
        vals.update({'n':1,'agree':int(a.upper()==b.upper()!='?'),'both':int(a.upper()==b.upper()==k),'clear_both':int(a==b==k)})
        for i,x in enumerate([a,b],1):
            vals.update({f'right{i}':int(x.upper()==k),f'clear_right{i}':int(x==k),
                         f'tentative{i}':int(x.islower()),f'abstain{i}':int(x=='?')})
    return dict(vals)

def perm(rows):
    # Keep paired responses fixed. Enumerate all balanced GC keys on each page.
    distributions=[]
    for p in ('f108v','f111r'):
        group=[r for r in rows if r['page']==p]
        assert len(group)==8 and sum(r['key']=='A' for r in group)==4
        dist=[]
        for idx in combinations(range(8),4):
            dist.append(sum(r['R1'].upper()==r['R2'].upper()==('A' if i in idx else 'B')
                            for i,r in enumerate(group)))
        distributions.append(dist)
    obs=tally(rows)['both']
    return sum(x+y>=obs for x,y in product(*distributions))

def analyse(rows):
    for i,s in enumerate(Path('calls.txt').read_text().splitlines(),1):
        s=''.join(s.split())
        assert i<=2 and re.fullmatch('[ABab?]{32}',s)
        for r,a in zip(rows,s):r['R'+str(i)]=a
    assert i==2
    write('responses',rows)
    results=[]
    for d in ('7','8','all'):
        group=[r for r in rows if d=='all' or r['context']==d]
        for field,value in [('page','all'),('class','C'),('class','cc'),('page','f108v'),('page','f111r')]:
            subset=[r for r in group if value=='all' or r[field]==value]
            nperm=perm(subset) if value=='all' and d!='all' else ''
            results.append(dict(context=d,subset=value,**tally(subset),at_least_of_4900=nperm))
    write('counts',results)

if __name__=='__main__':
    rows=get_sites(*sys.argv[1:])
    if Path('calls.txt').exists():analyse(rows)
