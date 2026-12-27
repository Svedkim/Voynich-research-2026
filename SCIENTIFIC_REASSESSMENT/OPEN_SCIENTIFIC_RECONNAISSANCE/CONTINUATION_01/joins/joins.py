"""Rebuild the MS 408 comparisons. Run in the desired output folder.
python joins.py TIFF_DIRECTORY > measurements.txt
Inputs are the three Yale TIFFs named below. Coordinates are manual picks
or diagnostics of specified pieces of the photograph, never trained fits.
"""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter, map_coordinates

PAGES = {'Leo': (1006204, 2280, 1770), 'Libra': (1006205, 1645, 1695),
         'Scorpio': (1006206, 1264, 1716)}
# First and third points for the main pair from Zodiac.md. Alternate first
# point from sector.py. Remaining points selected on rotated photos.
LOOPS = {'Libra again': [(2198,641), (2265,676), (2345,731), (2386,765)],
         'Libra': [(551,1277), (587,1196), (622,1118), (659,1071)],
         'Scorpio': [(362,1358), (404,1278), (442,1208), (482,1154)]}
BG, INK, SUB, MARK = '#102637', '#FBF8F1', '#BDCED8', '#6FE5CD'


def page(name):
    n = PAGES[name][0]
    path = root / f'{n}.tif'
    if not path.exists():
        path, = root.glob(f'*_{n}.tif')
    return Image.open(path)


def label(d, xy, value, size=21, color=INK, bold=False, anchor='la'):
    f = ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', size)
    d.text(xy, value, fill=color, font=f, anchor=anchor)


def plate(w, h, title, subtitle):
    pic = Image.new('RGB', (w, h), BG)
    d = ImageDraw.Draw(pic)
    label(d, (36, 24), title, 34, bold=True)
    label(d, (36, 76), subtitle, 22, SUB)
    label(d, (36, h-44), 'Beinecke Rare Book and Manuscript Library, Yale University   ·   MS 408', 19, SUB)
    return pic, d


def xy(name, theta, radius):
    _, cx, cy = PAGES[name]
    return cx + radius*np.sin(np.radians(theta)), cy - radius*np.cos(np.radians(theta))


def polar(name, point):
    _, cx, cy = PAGES[name]
    x, y = point
    return np.degrees(np.arctan2(x-cx, cy-y)) % 360, np.hypot(x-cx, y-cy)


def sample(name, p, q):
    left, top = int(p.min())-4, int(q.min())-4
    with page(name) as im:
        data = np.asarray(im.crop((left,top,int(p.max())+4,int(q.max())+4)).convert('RGB'))
    rgb = np.stack([map_coordinates(a, [q-top, p-left], order=1)
                    for a in data.transpose(2,0,1)], axis=-1)
    return Image.fromarray(rgb)


def strip(name, start, end, reference, rmax, rmin):
    w = round(math.radians(end-start)*reference)
    theta = start+(end-start)*np.arange(w)/w
    radius = np.arange(rmax, rmin-1, -1)
    return sample(name, *xy(name, theta[None,:], radius[:,None])), theta, radius


def big(im, fac):
    return im.resize((round(im.width*fac), round(im.height*fac)), Image.Resampling.LANCZOS)


def native(name, left, top, w, h):
    print(f'{name} upright  x {left} y {top} width {w} height {h}')
    with page(name) as im:
        return im.crop((left,top,left+w,top+h)).convert('RGB')


def guide(pic, d, im, x, y, start, end, hi, ratio, step=2, highlights=()):
    detail = big(im, ratio)
    pic.paste(detail,(x,y))
    for t in range(start, end+1):
        tx = x+(t-start)*detail.width/(end-start)
        if t%step == 0:
            label(d, (tx,y-17), str(t%360)+'°', 17, SUB, anchor='mb')
        d.line((tx,y-11,tx,y-2),fill=SUB)
    for v in range(hi-im.height+1,hi+1):
        if v%20: continue
        ty = y+(hi-v+.5)*ratio
        label(d,(x-12,ty), str(v), 17, SUB, anchor='rm')
        d.line((x-9,ty,x-2,ty),fill=SUB)
    for lo,high in highlights:
        a,b = [x+(k-start)*detail.width/(end-start) for k in (lo, high)]
        d.line((a,y+detail.height+4,b,y+detail.height+4),fill=MARK,width=6)
    return detail.size


def thin_lines(name, sector, ranges):
    im, theta, radius = sector
    g = np.asarray(im)[:,:,1].astype(float)
    c = gaussian_filter(g, (.7,.8))
    contrast = np.clip((np.roll(c,4,axis=0)+np.roll(c,-4,axis=0))/2-c,-22,22)
    print('\n'+name+'  |  candidate radial tracks, strongest contrast per manual interval')
    print('degrees   search interval: peak (contrast)     dark-pixel median at G thresholds 145 155 165')
    for lo, hi, windows, body in ranges:
        idx = (theta>=lo)&(theta<hi)
        scores = contrast[:,idx].mean(axis=1)
        s = []
        for a,b in windows:
            i = np.argmax(np.where((radius>=a)&(radius<=b),scores,-np.inf))
            s.append(f'{a}-{b}: {radius[i]} ({scores[i]:.1f})')
        if body:
            # Restrict to script above the star tips and ruling. Same absolute
            # ceiling and 8 px buffer above each approximate ruled lower edge.
            smooth = gaussian_filter(g,.9)[:,idx]
            z = (radius[:,None] > body+8) & (radius[:,None] < 1040)
            m = [np.median(radius[np.where((smooth<th)&z)[0]]) for th in (145,155,165)]
            s.append(f'r > {body+8}: '+', '.join(f'{v:g}' for v in m))
        print(f'{lo}-{hi}   '+'   '.join(s))


def scorpio():
    s = strip('Scorpio',308,340,980,1055,925)
    thin_lines('Scorpio', s, [
        (312,317,[(941,948),(1008,1015)],945),
        (321.6,324,[(941,948),(962,977),(1008,1015)],None),
        (330,335,[(962,977),(1025,1033)],974),
        (333,337,[(962,977),(1025,1033)],974)])
    print('Scorpio marker points  |  approximate positions')
    for t,r in [(324.8,945),(324.8,966),(322.5,945),(322.5,966)]:
        print(f'{t} deg  r {r}  native {tuple(map(round,xy("Scorpio",t,r)))}')
    pic,d = plate(1500,1184,'Scorpio    /    Two levels of the writing band',
                  'f73r.5   ·   Yale 1006206   ·   The two green bars mark the short strokes compared either side of the step.')
    guide(pic,d,s[0],102,163,308,340,1055,2.45,2,[(312,317),(330,335)])
    label(d,(37,528),'A closer view of the two fine tracks',23,bold=True)
    label(d,(808,528),'Same site in the upright photograph',23,bold=True)
    detail = strip('Scorpio',317,330,980,1040,920)[0]
    guide(pic,d,detail,107,619,317,330,1040,2.95,2)
    # Mark r=945 and r=966 outside the image.
    for v in (945,966):
        yy = 619+(1040-v+.5)*2.95
        d.line((83,yy,105,yy),fill=MARK,width=4)
    pic.paste(big(native('Scorpio',534,804,322,207),2),(810,573))
    label(d,(37,1014),'The lower track at radius 945 ends in a dark point beneath the loop at about 325°.',22)
    label(d,(37,1051),'A fainter track at about 966 crosses the interval above it. Tick marks at left indicate both levels.',22)
    label(d,(37,1089),'Unrolled views show clockwise degrees from the top of the scan and radial distance in image pixels.',20,SUB)
    pic.save('scorpio.jpg',quality=96,subsampling=0)


def leo():
    s = strip('Leo',245,277,1220,1306,1110)
    thin_lines('Leo', s, [
        (249,253,[(1192,1210),(1267,1280)],None),
        (258,261,[(1188,1206)],None),
        (264,268,[(1188,1206)],None)])
    print('Leo approximate blank interval at r=1220, 258-264 deg',
          round(1220*np.radians(6)),'pixels')
    pic,d = plate(1600,1330,'Leo    /    How far does a star interrupt the text?',
                  'f72v3.1   ·   Yale 1006204   ·   The bar spans the apparent break between chokary and soees.')
    guide(pic,d,s[0],107,167,245,277,1306,2.1,2,[(258,264)])
    label(d,(35,626),'Three successive stars across the top of the same circle',26,bold=True)
    label(d,(35,672),'Upright details at one enlargement. Compare the left stem of the tall sign with the ray below.',22,SUB)
    for k,(cx,cy,title) in enumerate([(2144,475,'shedykeal  ·  ~353°'),(2506,488,'okoleeolar  ·  ~11°'),(2831,588,'okeey  ·  ~24°')]):
        x=36+k*515
        label(d,(x,729),title,23,MARK,bold=True)
        pic.paste(big(native('Leo',cx-150,cy-115,300,230),1.65),(x,779))
    label(d,(35,1194),'Visible separation in the middle. At both ends a ray and a pen stroke almost merge.',22)
    label(d,(35,1233),'The unrolled strip uses scan degrees and image pixels. The three headings locate the tall sign.',20,SUB)
    pic.save('leo.jpg',quality=96,subsampling=0)


def pair():
    thin_lines('Libra',strip('Libra',280,304,1180,1280,1100),[
        (285,289,[(1140,1157),(1223,1244)],None),
        (292,296,[(1140,1157),(1223,1244)],None)])
    pic,d = plate(1450,1740,'Libra and Scorpio    /    Compare the spacing',
                  'Each passage is rotated onto the chord from the first o to the first a. All three use the same enlargement.')
    for k,(title,locus) in enumerate([('Libra','f72v1.1'),('Scorpio','f73r.5'),
                                       ('Libra again','f72v1.1   ·   oteos.alal')]):
        name=title.split()[0]
        pts=np.array(LOOPS[title])
        offsets=pts-pts[0]
        dx,dy=offsets[2]/np.linalg.norm(offsets[2])
        tx=np.arange(425)-55
        ty=np.arange(126)[:,None]-69
        im=sample(name,pts[0,0]+tx*dx-ty*dy,pts[0,1]+tx*dy+ty*dx)
        x,y=45,195+k*513
        label(d,(x,y-66),f'{title}   ·   {locus}   ·   Yale {PAGES[name][0]}',23,bold=True)
        pic.paste(big(im,3.2),(x,y))
        spans=[]
        for ox in [-40,0,40]:
            for oy in [-40,0,40]:
                # Moving the centre is equivalent to counter-moving both marks.
                t1,t2=[polar(name,p-(ox,oy))[0] for p in pts[[0,3]]]
                spans.append((t2-t1)%360)
        print(f'\n{title}   o1 to a2 span {spans[4]:.2f} degrees, '
              f'centre perturbation {min(spans):.2f} to {max(spans):.2f}')
        print('\n'+name+'  |  manual point, native x y, bearing, radius, chord from first o, projected along chord to first a')
        for sign,p,(ox,oy) in zip(['o1','o2','a1','a2'],pts,offsets):
            t,r=polar(name,p)
            u=ox*dx+oy*dy
            print(f'{sign}  {p[0]} {p[1]}  {t:.2f}  {r:.1f}  {math.hypot(ox,oy):.1f}  {u:.1f}')
            xp=x+(55.5+u)*3.2
            d.line((xp,y-16,xp,y-2),fill=MARK,width=4)
            label(d,(xp,y-18),sign,17,MARK,anchor='mb')
    label(d,(44,1640),'Ticks locate the four loop centres along the chord. The first Libra reading remains uncertain.',22,SUB)
    pic.save('pair.jpg',quality=96,subsampling=0)


if __name__=='__main__':
    root=Path(sys.argv[1])
    print('Yale TIFF IDs, followed by the approximate x and y used as the polar centre')
    for name,datum in PAGES.items(): print(name,*datum)
    scorpio()
    leo()
    pair()
