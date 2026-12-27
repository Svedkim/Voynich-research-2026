"""Only this step compares the two settings vectors."""
import csv,collections
def read(f):return list(csv.DictReader(open(f+'.csv')))
sites={(r['locus'],r['GCmiddle']):int(r['order']) for r in read('order')}
h={int(r['order']):int(r['h']) for r in read('marks')}
g=collections.defaultdict(dict)
for r in read('widths'):
    setting=tuple(int(r[k]) for k in ('half','median','cutoff','n'))
    if r['gap']:g[int(r['order']),int(r['edge'])][setting]=int(r['gap'])
def passes(ga,gb,ha,hb):return ga*hb>=2*gb*ha and 2*(ga*hb-gb*ha)>=ha*hb
with open('comparisons.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('id orderA orderB GC edge cut minA maxA minB maxB valid24 A_wider B_wider A_stressed B_stressed'.split())
    for r in read('screen'):
        if r['decision']!='screen':continue
        s=r['GC'].split('.')[1]
        a,b=[sites[r[k],s] for k in ('A','B')]
        for j in range(len(s)+1):
            x,y=g[a,j],g[b,j]
            keys=x.keys()&y.keys()
            def count(delta):
                return [sum(passes(X[k],Y[k],ha+delta,hb-delta) for k in keys) for X,Y,ha,hb in ((x,y,h[a],h[b]),(y,x,h[b],h[a]))]
            cut=('left' if j==0 else 'right' if j==len(s) else s[:j]+'|'+s[j:])
            span=lambda x:[min(x.values(),default=None),max(x.values(),default=None)]
            w.writerow([r['id'],a,b,s,j,cut,*span(x),*span(y),len(keys),*count(0),*count(2)])
