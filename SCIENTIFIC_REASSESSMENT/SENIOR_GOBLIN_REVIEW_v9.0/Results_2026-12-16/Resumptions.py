
"""Python 3.10+. Run with positional arguments Step 4A JSONL, corpus pack v1, output folder.
Retrospective check. Keep Step 4A adjacency and same-paragraph criteria fixed.
The sensitivity pass is literal, uses aligned ZL lines only and does not convert alphabets."""
from pathlib import Path
from collections import Counter
import re,json,hashlib,csv,sys
p,q,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True,parents=True)
assert hashlib.sha256(p.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
assert hashlib.sha256(q.read_bytes()).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
rows=list(map(json.loads,p.read_text().splitlines()))
def key(r):return r['locus_id'].split(',')[0]
def after(r):return [(i+1,b['token_index_after_boundary']+1,r['tokens'][b['token_index_after_boundary']]) for i,b in enumerate(r['drawing_boundaries'])]
pack=q.read_text().split('===== BEGIN SOURCE: ')[1:6]
def lines(section):
    text=re.sub(r'/[ \t]*\n/[ \t]*','',section)
    return {k:t for k,t in re.findall(r'^<(f[^>,]+\.\d+),[^>]+>[ \t]*(.*)$',text,re.M)}
sources={section.split()[0]:lines(section) for section in pack}
assert len(sources['ZL3b-n.txt'])==5385
order={k:i for i,k in enumerate(sources['ZL3b-n.txt'])}
def raw_after(text,split):
    # first group after each explicit drawing marker only, no downstream realignment
    text=re.sub(r'<[!@][^>]*>|<[%$]>','',text)
    text=re.sub(r'\[([^:\]]+)(?::[^\]]*)?\]',r'\1',text).replace('{','').replace('}','')
    ans=[]
    for n,t in enumerate(text.split('<->')[1:],1):
        g=(t.replace(',','.' if split else '')).strip('. ').split('.')[0]
        if g and not any(c in g for c in '[]?<>'):ans.append((n,'',g))
    return ans
eligible=[(a,b) for a,b in zip(rows,rows[1:]) if a['page_id']==b['page_id'] and a['paragraph_index']==b['paragraph_index']]
def compare(view,func):
    pairs=hits=double=0
    for a,b in eligible:
        la,lb=key(a),key(b)
        x,y=func(a),func(b)
        if not x or not y:continue
        pairs+=1
        found=[(i,j,k,l,f) for i,j,f in x for k,l,g in y if f==g]
        hits+=bool(found)
        double+=any(i<ii and k<kk and f!=ff for i,j,k,l,f in found for ii,jj,kk,ll,ff in found)
        for i,j,k,l,f in found:w.writerow([view,la,lb,order[lb]-order[la],i,j,k,l,f])
    print(view,pairs,hits,double)
with (out/'Resumptions.csv').open('w') as file:
    w=csv.writer(file);w.writerow(['view','above','below','raw_locus_distance','break_above','group_above','break_below','group_below','form'])
    compare('Step4A',after)
    for name,src in sources.items():
        if 'GC' in name:continue
        for split in [False,True]:
            compare(name+(' split' if split else ' join'),lambda r:raw_after(src.get(key(r),''),split))
with (out/'Readings.csv').open('w') as file:
    w=csv.writer(file);w.writerow(['reading','locus','raw'])
    selected=['f90v1.3','f90v1.4','f90v1.5','f26r.7','f26r.8','f26r.9','f26r.10','f45v.6','f75r.13','f93v.4','f77v.33','f77v.39','f104r.34','f82r.5','f86v6.5']
    for f,a in [('f35v',16),('f84r',22),('f47v',11),('f78v',22),('f82r',3),('f84r',39),('f87r',13)]:
        selected.extend([f+'.'+str(a),f+'.'+str(a+1)])
    for k in selected:
        for name,src in sources.items():w.writerow([name,k,src.get(k)])
from itertools import combinations
z=[(a,b) for a,b in eligible if after(a) and after(b)]
print('retained/raw/raw with >=2 each/all with >=2 each',len(z),sum(order[key(b)]-order[key(a)]==1 for a,b in z),sum(order[key(b)]-order[key(a)]==1 and min(len(after(a)),len(after(b)))>=2 for a,b in z),sum(min(len(after(a)),len(after(b)))>=2 for a,b in z))
with (out/'Eligible.csv').open('w') as file:
    w=csv.writer(file);w.writerow(['top','bottom','raw_distance','top_resumptions','bottom_resumptions','distinct_shared'])
    for a,b in z:
        x,y=([f for _,_,f in after(r)] for r in (a,b))
        w.writerow([key(a),key(b),order[key(b)]-order[key(a)],' '.join(x),' '.join(y),len(set(x)&set(y))])
for scope in (['page_id','paragraph_index'],['page_id']):
    count=0
    for a,b in combinations([r for r in rows if len(after(r))>=2],2):
        if any(a[k]!=b[k] for k in scope):continue
        count+=1
        common=set(x[2] for x in after(a))&set(x[2] for x in after(b))
        if len(common)>1:print(key(a),key(b),sorted(common))
    print(scope,count)
for w in ['sy','olcheey']:
    print(w,sum(r['tokens'].count(w) for r in rows),[(key(r),j) for r in rows for i,j,f in after(r) if f==w])
