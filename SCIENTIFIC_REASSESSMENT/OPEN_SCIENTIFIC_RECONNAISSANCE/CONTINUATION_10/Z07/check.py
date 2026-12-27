"""python check.py [path to Continuation 09 picks.csv] [--predict]
Predict and gate without reading the lettering columns into the calculation.
Then join the old endpoints and open analyst tracing. Standard library only.
"""
from pathlib import Path
import hashlib, csv, sys
from statistics import mean, median
D = Path(__file__).resolve().parent
panels = {'f73r': ('A', 110, 426), 'f73v': ('B', 85, 418)}
args = [v for v in sys.argv[1:] if v!='--predict']
picks = Path(args[0]) if args else D.parents[1]/'CONTINUATION_09/zodiac/picks.csv'
assert hashlib.sha256(picks.read_bytes()).hexdigest()=='a926939c64730ab2e58e6f670138d5503181b10e1cd326e3ea39df9243938679'
def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))
def save(name, rows):
    with (D/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:round(v,5) if isinstance(v,float) else v for k,v in row.items()})
def loc(row, col):
    return 90*int(row['strip'])+int(row[col])/16
def key(r):
    return r['strip']+'.'+r['figure']
def align(name):
    d=read(D/name)
    assert len(d)==32 and len(set(map(key,d)))==32
    return {key(r):r for r in d}
readers=[align(f'reader{a}_Z.csv') for a in 'AB']
def position(k, col, reader):
    # In reader images each strip starts a fixed distance before the 90-degree cut.
    r=reader[k]
    strip=r['strip']
    shift={'A':110,'B':85}[strip[0]]
    if r[col].strip():
        return 1440*(int(strip[1])-1)-shift+float(r[col])
def gap(i, keys, reader, preceding, following):
    a=position(keys[i],preceding,reader)
    b=position(keys[(i+1)%16],following,reader)
    return (a, b+5760 if i==15 and b is not None else b)
def projection(ends, y, low):
    t=(y-281)/(low-281)
    return tuple(((1-t)*a+t*b)/16 for a,b in zip(ends[:2],ends[2:]))
def screening(f):
    side,shift,low=panels[f]
    faces=[(r['id'],loc(r,'face')) for r in read(picks) if r['folio']==f]
    keys=sorted(k for k in readers[0] if k[0]==side)
    assert len(keys)==len(faces)==16
    for i,(idx,face) in enumerate(faces):
        assert int(keys[i][1])==int((face*16+shift)//1440)+1
        following=faces[(i+1)%16][1]+(360 if i==15 else 0)
        eye=(face+following)/2
        ends=[gap(i,keys,r,'upperR','upperL')+gap(i,keys,r,'lowerR','lowerL') for r in readers]
        missing=sum(x is None for e in ends for x in e)
        diff=None if missing else max(abs(x-y) for x,y in zip(*ends))
        ypred={k:None for k in ('p340','p360','p380','readerA','readerB','precedingR','followingL')}
        gate='missing' if missing else 'disagree'
        separated=None
        if diff is not None and diff<=50:
            sides={y:[projection(e,y,low) for e in ends] for y in (340,360,380)}
            if all(l<r for pairs in sides.values() for l,r in pairs):
                gate='primary' if diff<=25 else 'looser_only'
                for y,pairs in sides.items():
                    ypred['p'+str(y)]=mean(mean(p) for p in pairs)
                vals=list(map(mean,sides[360]))
                ypred.update(readerA=vals[0],readerB=vals[1],precedingR=mean(p[0] for p in sides[360]),
                             followingL=mean(p[1] for p in sides[360]))
                separated=int(max(vals)<eye-1.5 or min(vals)>eye+1.5)
            else:
                gate='closed'
        yield dict(folio=f,id=idx,figure=keys[i],next_figure=keys[(i+1)%16],missing=missing,
                   max_diff_px=diff,gate=gate,separated=separated,eye=eye,**ypred)
pred=[r for f in panels for r in screening(f)]
save('predictions.csv',pred)
if '--predict' in sys.argv:
    sys.exit()
# Follow-up diagnostic. Shift each eye split by the mean geometrical
# displacement in the OTHER primary gaps on its side, ignoring their writing.
for row in pred:
    others=[r['p360']-r['eye'] for r in pred if r is not row and
            r['gate']=='primary' and r['folio']==row['folio']]
    row['common_lean']=row['eye']+mean(others) if row['gate']=='primary' and others else None
prior={(r['folio'],r['id']):r for r in read(picks)}
direct=align('open.csv')
for row in pred:
    k,j=row['figure'],row['next_figure']
    assert row['id']==direct[k]['id']
    raw=prior[row['folio'],row['id']]
    mid=(loc(raw,'left')+loc(raw,'right'))/2
    row['ink_y']=int(raw['ink_y'])
    left,right=position(k,'R',direct),position(j,'L',direct)
    if j<k and right is not None:
        right+=5760
    op=None if None in (left,right) else (left+right)/32
    row.update(ink=mid,visible=op)
    for kind in ['eye','p360','visible']:
        row['error_'+kind]=mid-row[kind] if row[kind] is not None else None
    row['proxy_minus_visible']=row['p360']-op if op is not None and row['p360'] is not None else None
save('results.csv',pred)
def summary(rows, subset, f, ref):
    e=[r['ink']-r[ref] for r in rows]
    mae=mean(map(abs,e))
    held=None
    if f!='both' and len(rows)>=2 and ref!='common_lean':
        held=mean(abs(v-median(e[:i]+e[i+1:])) for i,v in enumerate(e))
    return dict(subset=subset,folio=f,n=len(e),reference=ref,mean_error=mean(e),median_error=median(e),
                mae=mae,closer_than_eye=sum(abs(a)<abs(r['error_eye']) for a,r in zip(e,rows)),
                loo_mae=held)
stats=[]
for scope in ['primary','looser','visible','paired','in_band']:
    cases=[r for r in pred if {
        'primary':r['gate']=='primary',
        'in_band':r['gate']=='primary' and 340<=r['ink_y']<=380,
        'looser':r['p360'] is not None,
        'visible':r['visible'] is not None,
        'paired':r['visible'] is not None and r['gate']=='primary'}[scope]]
    refs=['eye']
    if scope!='visible':
        refs+=['p360','p340','p380','readerA','readerB']
    if scope=='primary':
        refs.append('common_lean')
    if scope in ['visible','paired']:
        refs.append('visible')
    for f in ['both',*panels]:
        group=[r for r in cases if r['folio']==f or f=='both']
        if group:
            stats.extend(summary(group,scope,f,ref) for ref in refs)
        if scope in ('primary','looser','in_band'):
            group=[r for r in group if r['separated']]
            if group:
                stats.extend(summary(group,scope+'_separated',f,ref) for ref in refs)
save('metrics.csv',stats)
for r in stats:
    if r['reference'] in ['eye','p360','visible']:
        print(r['subset'],r['folio'],r['n'],r['reference'],*[round(r[k],3) for k in ('mean_error','median_error','mae')])
