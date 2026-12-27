"""Post-screen check of the two exterior reversals and one threshold failure."""
from measure import *
import measure
measure.root=Path(sys.argv[1])
measure.sums={l.split()[1]:l.split()[0] for l in Path('TIFFS.sha256').read_text().splitlines()}
measure.names={f.split('_')[1].replace('f85r','f86'):f for f in measure.sums}
measure.zips={f:z for z in measure.root.glob('[0-9]*.zip') for f in zipfile.ZipFile(z).namelist() if f in measure.sums}
rows=list(csv.DictReader(open('marks.csv')))
lookup=list(csv.DictReader(open('order.csv')))
with open('stress.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow('order shift half median cutoff n left right first_inside'.split())
    for k in [7,25,22,35,3,24]:
        r=rows[k-1]
        y=int(r['cy'])
        splits=list(map(int,r['x_sequence'].split()))
        limits=[splits[0]-90,*splits,splits[-1]+90]
        im=source(lookup[k-1]['locus'].split('.')[0])
        for shift,half,med in itertools.product((-5,0,5),(10,15),(0,1)):
            crop=im.crop((limits[0],y+shift-half,limits[-1],y+shift+half+1))
            if med:crop=crop.filter(ImageFilter.MedianFilter(3))
            for cut,n in itertools.product((125,140,155),(2,3)):
                arr=[v[-1] for v in widths(apply(crop,cut,n)+limits[0],limits)]
                w.writerow([k,shift,half,med,cut,n,arr[0],arr[-1],arr[1]])
