import itertools,re,sys,collections
from pathlib import Path
pack=Path(sys.argv[1]).read_text()
blocks=re.split('===== BEGIN SOURCE: ',pack)[1:6]
def parse(b):
    locs=collections.defaultdict(list)
    for l in b.splitlines():
        if m:=re.match(r'<([^>.]+)>.*?\$Q=(\S+).*?\$B=(\S+)',l):
            sheet=m[2]+m[3]
        if m:=re.match(r'<([^,]+),.P0>\s+(.*)',l):
            r=m[2].replace('<%>','').replace('<$>','')
            for j,s in enumerate(r.split('<->')):
                for n in [3,4]:
                    ss=s.split('.')
                    for i in range(len(ss)+1-n):
                        v=ss[i:i+n]
                        if all(re.fullmatch('[a-zA-Z0-9]+',x) for x in v):
                            locs[tuple(v)].append((m[1],sheet,j,i,len(ss)-n-i))
    return locs
indexes=list(map(parse,blocks))
def matches(d):
    for key,rows in d.items():
        for a,b in itertools.combinations(rows,2):
            if a[1]!=b[1]: yield (a[0],b[0],len(key)),(key,a,b)
if __name__=='__main__':
 import csv
 w=csv.writer(sys.stdout,lineterminator='\n')
 w.writerow('rendering left right run sheetA clauseA precedingA followingA sheetB clauseB precedingB followingB'.split())
 for i,d in enumerate(indexes):
    for key,rows in d.items():
        if len(key)==4:
            for a,b in itertools.combinations(rows,2):
                if a[1]==b[1]: w.writerow([blocks[i].split()[0],a[0],b[0],'.'.join(key),*a[1:],*b[1:]])
    for k,(v,a,b) in matches(d):
        if i==0 or k[2]==4 or k[0]=='f21r.12':
            w.writerow([blocks[i].split()[0],k[0],k[1],'.'.join(v),*a[1:],*b[1:]])
    print(blocks[i].split()[0],collections.Counter(k[2] for k,_ in matches(d)),file=sys.stderr)
