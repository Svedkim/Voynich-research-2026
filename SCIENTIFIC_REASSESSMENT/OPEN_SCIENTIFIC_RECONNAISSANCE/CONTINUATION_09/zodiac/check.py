"""Manual polar observations, in 16 samples per degree. Python 3.10+, NumPy.
Optional TIFF directory argument for the photographic plate (Pillow, SciPy)."""
import csv, sys, hashlib
from pathlib import Path
import numpy as np
here = Path(__file__).resolve().parent
info = {
 'f70v1':(1665,1665,1200,1006201,'c0d46903f75956ce8b7c169c7e94bac19707f45ca6cb2cdee2a90545d505bfac'),
 'f73r':(1260,1735,1100,1006206,'46a4e357618044b88b715658ac3cb8572f50f455256f4141394b04e7ac0f1f70'),
 'f73v':(1680,1700,1100,1006207,'8331bc4ab4eacf6ece3652555be52ec238294c647198bceb69601e2c51a7ca49')}
with (here/'picks.csv').open() as fp:
    picks = list(csv.DictReader(fp))
def score(ref, target, valid):
    # Each row is a centre choice. Each column is one label.
    err = target-ref
    ind = np.where(valid)[0]
    out = np.full_like(err,np.nan)
    for i in ind:
        out[:,i] = err[:,i]-np.median(err[:,ind[ind!=i]],axis=1)
    return out
def stamp(folio):
    rows = [r for r in picks if r['folio']==folio]
    n = len(rows)
    def data(k):
        return np.array([float(r[k] or 'nan') for r in rows])
    grid = np.arange(-40,41,1)
    x,y = np.meshgrid(grid,grid)
    dx,dy = x.reshape(-1,1),y.reshape(-1,1)
    base = len(dx)//2
    def polar(k,yk):
        a = 90*data('strip')+data(k)/16
        r = info[folio][2]-data(yk)
        t = np.radians(a)
        return a + np.degrees(np.arctan2(-dx*np.cos(t)-dy*np.sin(t),
                                          r-dx*np.sin(t)+dy*np.cos(t)))
    def after(a):
        return np.column_stack([a[:,1:],a[:,0]+360])
    f,s,l,h = (polar(k,yk) for k,yk in [('face','face_y'),('star','star_y'),('left','ink_y'),('right','ink_y')])
    m = (l+h)/2
    g,b = (f+after(f))/2,(s+after(s))/2
    # Compare fitted offsets on the same rows. Direct, unfitted margins use
    # every face or star pair for which there are observations.
    valid = np.isfinite(s[base])
    print('\n',folio,'N, with star, crosses face split, before star split, total star pairs:',
          n,valid.sum(),((l<g)&(g<h))[base].sum(),(m<b)[base].sum(),np.isfinite(b[base]).sum())
    vals = dict(face=f,star=s,left=l,right=h,middle=m,face_split=g,star_split=b,
                left_after_star=l-s,mid_after_face_split=m-g,mid_after_star_split=m-b,
                worst_cross=np.minimum(g-l,h-g).min(axis=0),best_cross=np.minimum(g-l,h-g).max(axis=0),
                least_star_offset=(m-b).min(axis=0),most_star_offset=(m-b).max(axis=0))
    print('Median midpoint minus face split',np.median((m-g)[base]))
    print('Median left minus star',np.nanmedian((l-s)[base]))
    print('LOO mean absolute error (centre range), median absolute error')
    for k,target in [('left',l),('mid',m)]:
        for name,ref in [('star',s),('face',f),('split',g),('next',after(f)),('order',360*np.arange(n)/n)]:
            diff = score(ref,target,valid)
            vals[k+'_err_'+name] = diff
            e = np.nanmean(abs(diff),axis=1)
            print(k,name,'%.2f (%.2f-%.2f) %.2f'%(e[base],e.min(),e.max(),np.nanmedian(abs(diff[base]))))
    print('Secure crossing, secure miss, midpoints securely before face split',
          (vals['worst_cross']>1.5).sum(), (vals['best_cross']< -1.5).sum(), ((m-g).max(axis=0)< -1.5).sum())
    if folio=='f70v1':
        rest = data('id')!=6
        for key,ref in [('star',s),('face',f),('split',g)]:
            err = score(ref,l,rest)
            print('Excl .6 ref, mean left error',key,np.nanmean(abs(err[base])))
        for k in ['left_err_star','left_err_face','mid_after_face_split','mid_after_star_split']:
            d = vals[k][:,~rest]
            print('.6 range',k,d.min(),d.max())
        with (here/'second.csv').open() as fp:
            sec = list(csv.DictReader(fp))
        assert [r['id'] for r in sec] == [r['id'] for r in rows]
        alt = lambda k: 90*data('strip')+np.array([float(r[k]) for r in sec])[None,:]/16
        u,v = alt('star'),alt('face')
        print('Separate reader .6 left error from star, mid minus star split, mid minus face split',
              score(u,l,valid)[base,~rest],(m-(u+after(u))/2)[base,~rest],(m-(v+after(v))/2)[base,~rest])
    for i,r in enumerate(rows):
        result = dict(folio=folio,id=r['id'])
        for k,v in vals.items():
            value = v[base,i] if v.ndim==2 else v[i]
            result[k] = round(value,3) if np.isfinite(value) else ''
        yield result
results = [x for folio in info for x in stamp(folio)]
with (here/'angles.csv').open('w',newline='') as fp:
    w = csv.DictWriter(fp,fieldnames=results[0])
    w.writeheader()
    w.writerows(results)

def plate(source):
    from PIL import Image,ImageDraw,ImageFont
    from scipy.ndimage import map_coordinates
    def font(size,bold=False):
        return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    canvas = Image.new('RGB',(1120,1042),'#faf9f4')
    draw = ImageDraw.Draw(canvas)
    ink = '#162c3c'
    red,teal = '#a53521','#005a61'
    def label(x,y,txt,size=19,color=ink,bold=False):
        draw.text((x,y),txt,font=font(size,bold),fill=color)
    def get(folio,start,width,top,height):
        cx,cy,radius,oid,sha = info[folio]
        fn, = source.glob(f'*{oid}.tif')
        assert hashlib.sha256(fn.read_bytes()).hexdigest()==sha
        im = np.asarray(Image.open(fn).convert('RGB'))
        theta = np.radians((np.arange(width)+start)/16)
        rad = radius-np.arange(top,top+height)[:,None]
        xy = [cy-rad*np.cos(theta),cx+rad*np.sin(theta)]
        return Image.fromarray(np.stack([map_coordinates(z,xy,order=1) for z in im.transpose(2,0,1)],axis=-1))
    def tick(x,y,color):
        draw.polygon([(x,y),(x-7,y+12),(x+7,y+12)],fill=color)
    def span(x1,x2,y,xmid):
        draw.line([(x1,y-8),(x1,y),(x2,y),(x2,y-8)],fill=red,width=3)
        tick(xmid,y+5,teal)
    label(40,22,'Two stars in one gap, none in the next',34,ink,True)
    label(40,76,'Dark Aries   /   f70v1.5–6     •     Clockwise runs left to right. Each strip uses 16 columns per degree.')
    canvas.paste(get('f70v1',1245,1040,72,350),(40,119))
    for x in [13,245]:
        label(235+x-18,126,'star',16,ink,True)
    for x1,x2,xmid,n in [(15,171,127,5),(502,643,562,6)]:
        span(x1+235,x2+235,369,xmid+235)
        label(235+(x1+x2)//2-14,393,f'.{n}',19,ink,True)
    label(40,483,'Red brackets mark the lettering.',20,red,True)
    label(447,483,'Triangles mark halfway between adjacent faces.',20,teal,True)
    label(40,527,'On .6 the star sits to the left of the face. The lettering stays on its right.',22,ink,True)
    for k,(folio,idx,start,title) in enumerate([('f73r',17,3320,'Scorpio   /   f73r.17'),('f73v',8,5491,'Sagittarius   /   f73v.8')]):
        x = 40+530*k
        row = next(r for r in results if r['folio']==folio and int(r['id'])==idx)
        label(x,603,title,22,ink,True)
        canvas.paste(get(folio,start,510,117,344),(x,647))
        left,right,split = [x+round(16*row[key])-start for key in ('left','right','face_split')]
        span(left,right,944,split)
    label(40,1001,'Yale University Library  ·  Beinecke MS 408  ·  1006201, 1006206, 1006207  ·  Polar projections',17)
    canvas.save(here/'gap.jpg',quality=92,subsampling=0)
if len(sys.argv)>1:
    plate(Path(sys.argv[1]))
