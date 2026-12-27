"""python plate.py TIFF_DIRECTORY READER_IMAGES [path to picks.csv]"""
import csv,sys
from pathlib import Path
from statistics import mean
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from views import polar
D=Path(__file__).resolve().parent
source=Path(sys.argv[1])
masked=Path(sys.argv[2])
picks=Path(sys.argv[3]) if len(sys.argv)>3 else D.parents[1]/'CONTINUATION_09/zodiac/picks.csv'
def data(path):
    with path.open() as f:
        return list(csv.DictReader(f))
def span(k,r):
    return (int(r['strip'][1])-1)*1440+int(r[k])
def read(key, rows):
    return next(r for r in rows if r['strip']+'.'+r['figure']==key)
c=Image.new('RGB',(1240,1074),'#fcfaf5')
d=ImageDraw.Draw(c)
ink,green,blue,red,slate='#18323e','#006966','#264e99','#a8321c','#43595f'
def label(x,y,t,size,col=ink,bold=False):
    font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),t,fill=col,font=font)
def mark(x,y,col):
    d.polygon([(x-8,y-16),(x+8,y-16),(x,y)],fill=col)
def dot(x,y,col,r=5):
    d.ellipse((x-r,y-r,x+r,y+r),fill=col,outline='white',width=1)
label(34,18,'How far does the gap move?',35,ink,True)
label(36,76,'MASKED    /    Mean of the readers’ outlines',20,slate,True)
label(635,76,'REVEALED    /    Writing and body edges',20,slate,True)
mark(46,137,blue)
label(65,116,'Halfway between eyes',18,blue)
mark(339,137,green)
label(358,116,'Interpolated gap',18,green)
dot(643,129,red)
label(660,116,'Label midpoint',18,red)
dot(897,129,ink)
label(915,116,'Body at y = 360',18)
for j,(f,p,shift,low,btm) in enumerate([('f73v','B',85,418,438),('f73r','A',110,426,455)]):
    row=next(r for r in data(D/'results.csv') if r['folio']==f and r['id']=='11')
    pick=next(r for r in data(picks) if r['folio']==f and r['id']=='11')
    y=161+433*j
    start=round(float(row['eye'])*16)-306
    w=570
    top=165
    a=np.asarray(Image.open(masked/(p+'.jpg')))
    a=np.hstack(np.vsplit(a,4))[25:btm-140,(np.arange(w)+start+shift)%5760].copy()
    a[282-top:low-top]=[236,242,242]
    b=polar(source,p)[top:btm,(np.arange(w)+start)%5760]
    c.paste(Image.fromarray(a),(36,y))
    c.paste(Image.fromarray(b),(635,y))
    for key,side in [('figure','R'),('next_figure','L')]:
        o=read(row[key],data(D/'open.csv'))
        x=span(side,o)-shift-start
        dot(635+x,y+360-top,ink)
        ends=[]
        for k in ('upper','lower'):
            t=mean(span(k+side,read(row[key],data(D/('reader'+u+'_Z.csv')))) for u in 'AB')
            ends.append(round(36+t-shift-start))
        d.line((ends[0],y+281-top,ends[1],y+low-top),fill=green,width=3)
        for x,yy in zip(ends,[281,low]):
            dot(x,y+yy-top,green)
    x0,x1=[635+int(pick[k])+int(pick['strip'])*1440-start for k in ['left','right']]
    h=y+240
    d.line([(x0,h-9),(x0,h),(x1,h),(x1,h-9)],fill=red,width=3)
    dot(round((x0+x1)/2),h,red,7)
    for offset in [36,635]:
        for k,col,z in [('eye',blue,125),('p360',green,156)]:
            x=offset+round(float(row[k])*16)-start
            mark(x,y+z,col)
            d.line((x,y+z,x,y+161),fill=col,width=2)
    label(36,y+307,f+'.11',23,ink,True)
    label(190,y+308,'Midpoint error',21,slate)
    label(392,y+308,'Eyes  %+.2f°'%float(row['error_eye']),21,blue,True)
    label(638,y+308,'Interpolated  %+.2f°'%float(row['error_p360']),21,green,True)
    label(956,y+308,'Visible  %+.2f°'%float(row['error_visible']),21,ink,True)
    line=['The two triangles separate. The writing falls close to the interpolated position.',
          'The triangles nearly coincide. Both miss the bend toward the left.'][j]
    label(36,y+353,line,21)
    d.line((36,y+402,1205,y+402),fill='#b2c5c4',width=2)
label(36,1017,'Yale University Library    /    Beinecke MS 408    /    1006207 and 1006206    /    Clockwise from left to right',18,slate)
c.save(D/'gap.jpg',quality=91,subsampling=0)
