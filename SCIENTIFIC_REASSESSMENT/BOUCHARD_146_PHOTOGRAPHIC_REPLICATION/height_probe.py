from height import *
rows=list(csv.DictReader(open('work/anchors.csv')))
for d in (-5,5):
    moved=[dict(r,x=float(r['x'])+d,y=float(r['y'])+d) for r in rows[::5]]
    m=process(moved)
    prev={int(r['id']):r for r in csv.DictReader(open('results/height.csv'))}
    former=[i for i in m if prev[i]['bridge']!='']
    common=[i for i in former if m[i]['bridge']!='']
    changed=[i for i in m if m[i]['bridge']!='' and prev[i]['bridge']=='']
    diff=np.array([m[i]['bridge']-float(prev[i]['bridge']) for i in common])
    print(d,len(former),len(common),len(changed),np.percentile(abs(diff),[50,90,95,100]),(abs(diff)>2).sum(),diff.mean())
