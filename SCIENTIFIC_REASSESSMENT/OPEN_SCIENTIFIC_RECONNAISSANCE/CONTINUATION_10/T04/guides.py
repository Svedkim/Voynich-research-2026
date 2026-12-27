"""Post-screen placement check. Keep the cut identity fixed."""
import measure
from measure import *
import compare
from compare import h,passes,read
measure.root=Path(sys.argv[1])
measure.sums={l.split()[1]:l.split()[0] for l in Path('TIFFS.sha256').read_text().splitlines()}
measure.names={f.split('_')[1].replace('f85r','f86'):f for f in measure.sums}
measure.zips={f:z for z in measure.root.glob('[0-9]*.zip') for f in zipfile.ZipFile(z).namelist() if f in measure.sums}
g={}
for r,o in zip(read('marks'),read('order')):
    k=int(r['order'])
    y=int(r['cy'])
    splits=list(map(int,r['x_sequence'].split()))
    limits=[splits[0]-90,*splits,splits[-1]+90]
    im=source(o['locus'].split('.')[0].replace('f86v6','f86').replace('f89v1','f89v'))
    for half,med in itertools.product((10,15),(0,1)):
        crop=im.crop((limits[0],y-half,limits[-1],y+half+1))
        if med:crop=crop.filter(ImageFilter.MedianFilter(3))
        for cut,n in itertools.product((125,140,155),(2,3)):
            xs=apply(crop,cut,n)+limits[0]
            for j in range(1,len(splits)-1):
                v=[]
                for adj in range(-8,9):
                    ll=[splits[j-1],splits[j]+adj,splits[j+1]]
                    v.append(next(widths(xs,ll))[-1])
                g.setdefault((k,j),[]).append(v)
with open('adjusted.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('id orderA orderB edge cut guideA guideB minA maxA minB maxB valid24 A_wider B_wider A_stressed B_stressed'.split())
    for r in read('comparisons'):
        if '|' not in r['cut']:continue
        a,b,j=map(int,(r['orderA'],r['orderB'],r['edge']))
        def adjust(k):
            # Use a single guide across settings, chosen for the largest minimum
            # gap among available values at cutoff 155. Prefer complete coverage,
            # then smaller movement away from the original guide.
            def score(i):
                v=[s[i] for m,s in enumerate(g[k,j]) if m%6>=4 and s[i]!=None]
                return len(v),min(v,default=-1),-abs(i-8)
            i=max(range(17),key=score)
            return i-8,[s[i] for s in g[k,j]]
        u,x=adjust(a)
        v,y=adjust(b)
        keys=[i for i in range(24) if x[i]!=None and y[i]!=None]
        def count(delta):
            return [sum(passes(X[k],Y[k],ha+delta,hb-delta) for k in keys) for X,Y,ha,hb in ((x,y,h[a],h[b]),(y,x,h[b],h[a]))]
        def span(z):
            zs=[m for m in z if m!=None]
            return min(zs,default=None),max(zs,default=None)
        w.writerow([r['id'],a,b,j,r['cut'],u,v,*span(x),*span(y),len(keys),*count(0),*count(2)])
