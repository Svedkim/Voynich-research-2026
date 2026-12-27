"""Run with the native pack filename as argument."""
import sys,re,itertools,csv,collections,random
from pathlib import Path
blocks=re.split('===== BEGIN SOURCE: ',Path(sys.argv[1]).read_text())[1:6]
def output(name,head,rows):
    with open(name,'w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)
def pairs(block):
    groups=collections.defaultdict(list)
    for l in block.splitlines():
        if m:=re.match(r'<([^>.]+)>.*?\$Q=(\S+).*?\$B=(\S+)',l): sheet=m[2]+m[3]
        if m:=re.match(r'<([^,]+),.P0>\s+(.*)',l):
            for c,s in enumerate(m[2].replace('<%>','').replace('<$>','').split('<->')):
                items=s.split('.')
                for i in range(len(items)-2):
                    triple='.'.join(items[i:i+3])
                    if re.fullmatch(r'[a-zA-Z0-9]+\.[a-zA-Z0-9]+\.[a-zA-Z0-9]+',triple):
                        groups[triple].append((m[1],sheet,c,i,len(items)-i-3))
    for g,rows in groups.items():
        for a,b in itertools.combinations(rows,2):
            if a[1]!=b[1]: yield [block.split()[0],g,*a,*b]
allrows=[list(pairs(b)) for b in blocks]
output('triples.csv','file triple rowA sheetA clauseA preA postA rowB sheetB clauseB preB postB',itertools.chain(*allrows))
exposed={6:'05 contexts',8:'05 contexts',9:'08 flanks',10:'08 flanks',13:'08 space same row',45:'f82r.21 T09 text',49:'f82r.21 T09 text',50:'f82r.21 T09 text',23:'08 quartet same row',24:'02 gaps and 08 middle',25:'08 middle one site',26:'08 middle one site',36:'08 quartet',57:'08 middle overlaps',58:'08 middle one row'}
# Keep repeated hits at the same row pair in reduced RF and IT
table=[]
for i,r in enumerate(allrows[0],1):
    a,b=r[2],r[7]
    v=['|'.join(t[1] for t in rows if (t[2],t[7])==(a,b)) for rows in allrows]
    status='discordant or absent' if not all(v) else 'already measured' if i in [9,10] else 'single unit' if len(v[3].split('.')[1])==1 else 'screen'
    table.append([i,a,b,*v,exposed.get(i,''),status])
output('screen.csv','id A B ZL RFexp RFred GC IT known_reuse decision',table)
sites=sorted(set((loc,r[6].split('.')[1]) for r in table if r[-1]=='screen' for loc in r[1:3]))
random.Random(410).shuffle(sites)
output('order.csv','order locus GCmiddle',([j,*s] for j,s in enumerate(sites,1)))
