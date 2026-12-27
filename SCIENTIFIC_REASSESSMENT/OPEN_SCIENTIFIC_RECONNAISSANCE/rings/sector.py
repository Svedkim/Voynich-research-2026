"""Reproduce the outer-band inventory and photographic bearing comparison.

python sector.py PACK [TIFF_FOLDER]
Tested with Python 3.11+. Only the optional figures need Pillow and DejaVu Sans.
x,y denote a hand-picked first sign in a *specific occurrence*, in original
pixels from upper left. All inferences are conditional on those locations.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from math import atan2, cos, degrees, radians, sin
from pathlib import Path
import re
import sys
OUTER = "f70v2.1 f70v1.1 f71r.1 f71v.1 f72r1.1 f72r2.6 f72r3.1 f72v3.1 f72v2.1 f72v1.1 f73r.5 f73v.5".split()
# scan, centre x and y, overview crop half-width, short name
pages = {
 "f70v2": (1006200,2015,1740,1510,'Pisces'),
 "f71v": (1006203,1425,1420,1035,'Light Taurus'),
 "f72r1":(1006203,3230,1380,1020,'Dark Taurus'),
 "f72r2":(1006203,5158,1400,1005,'Gemini'),
 "f72v3":(1006204,2280,1770,1395,'Leo'),
 "f72v2":(1006204,4620,1780,1280,'Virgo'),
 "f72v1":(1006205,1645,1695,1310,'Libra'),
 "f73r": (1006206,1264,1716,1115,'Scorpio')
}
# ZL groups, one based, commas joined. Sixth entry is the other Libra occurrence.
hits = [('f72r2.6',1,4380,970),('f72v3.1',5,1284,1054),('f72v2.1',3,3661,1189),
        ('f72v1.1',1,551,1277),('f73r.5',26,362,1358),('f72v1.1',12,2198,641)]
# Each pair of control rings has just ONE occurrence on each under this rule.
# This gives a *lower bound* on the arc spanning all panels with that group.
controls = {
   'al': [('f70v2.1',27,1826,3079),('f72r1.1',6,3456,519)],
   'aiin':[('f70v2.1',21,3067,2525),('f71v.1',26,1272,2324)],
   'oteody':[('f70v2.1',24,2573,2927),('f72v1.1',6,1006,706)]
}
inner = ('f72r1.18',8,3286,1649)
def bearing(item,dx=0,dy=0):
    label,_,x,y = item
    _,cx,cy,_,_ = pages[label.split('.')[0]]
    return degrees(atan2(x-cx-dx,cy+dy-y))%360
def arc(a):
    a=sorted(a)
    return 360-max(v-u for u,v in zip(a,a[1:]+[a[0]+360]))
def extract(data):
    rings={}
    for num,line in enumerate(data.splitlines(),1):
        m=re.match(r'^<([^,]+),.Cc>\s+(.*)',line)
        if m and m[1] in OUTER+[inner[0]]:
            rings[m[1]]=m[2]
    assert len(rings)==13
    return rings
def tokens(raw,split=False):
    raw=re.sub(r'<![^>]*>', '', raw).replace('<->','?')
    raw=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',raw)
    return raw.replace('{','').replace('}','').replace(',','.' if split else '').strip().split('.')
def groups(rings,split=False):
    d=defaultdict(dict)
    for k in OUTER:
        for i,t in enumerate(tokens(rings[k],split),1):
            if re.fullmatch('[a-z]+',t):
                d[t].setdefault(k,[]).append(i)
    return d
def run(path):
    data=path.read_bytes()
    assert sha256(data).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
    sources={s.split()[0]:extract(s) for s in data.decode().split('===== BEGIN SOURCE: ')[1:6]}
    zl=sources['ZL3b-n.txt']
    d=groups(zl)
    print('ZL outer band. Every cut is editorial. Positions count all groups, including unclear ones.')
    for a in OUTER:
        print(a,re.search(r'<!([^>]+)>',zl[a])[1],len(tokens(zl[a])),d['oteos'].get(a,[]))
    print('Panel count -> how many clean types',sorted(Counter(map(len,d.values())).items()))
    common={k: v for k,v in d.items() if len(v)>=5}
    for k,v in sorted(common.items()):print(k,v)
    assert set(common)==set(controls)|{'oteos'}
    assert {(k,i) for k,v in d['oteos'].items() for i in v}=={(k,i) for k,i,_,_ in hits}
    print('Coordinates, bearing, sensitivity to moving estimated centre 40 px per axis')
    for h in hits+[v for pair in controls.values() for v in pair]+[inner]:
        v=[bearing(h,x,y) for x,y in product([-40,40],repeat=2)]
        print(h, tokens(zl[h[0]])[h[1]-1],*(round(f,1) for f in (bearing(h),min(v),max(v))))
    print('Two choices of Libra in 5-panel comparison')
    for j in [3,5]:
        print(hits[j][1],round(arc([bearing(hits[i]) for i in [0,1,2,j,4]]),1))
    print('All six',round(arc([bearing(h) for h in hits]),1))
    for k,v in controls.items():
        for a,i,_,_ in v: assert d[k][a]==[i]
        print(k,'span at least',round(arc([bearing(row) for row in v]),1))
    print('Witness sensitivity. Numbers identify groups within each witness and gap rule.')
    for src,rings in sources.items():
        for split in [False,True]:
            g=groups(rings,split)
            for t in (['okcos','okccos'] if src.startswith('GC') else ['oteos','oteeos']):
                print(src,'split' if split else 'join',t,g.get(t,{}))
    print('All ZL groups containing the literal sequence, including longer forms')
    for k in OUTER:
        for j,t in enumerate(tokens(zl[k]),1):
            if 'oteos' in t or 'oteeos' in t:print(k,j,t)
    print('Inner check',inner[0],tokens(zl[inner[0]]))
    return zl
def plate(root, filename, rows, title, subhead, words):
    from PIL import Image,ImageDraw,ImageFont
    def font(n,bold=False):
        return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',n)
    blue='#07636D'
    ink='#192F3C'
    paper='#FAF8F3'
    h=242
    out=Image.new('RGB',(1540,178+h*len(rows)+70),paper)
    d=ImageDraw.Draw(out)
    d.text((44,25),title,fill=ink,font=font(45,True))
    d.text((46,95),subhead,fill=blue,font=font(26))
    for j,item in enumerate(rows):
        label,i,x,y=item
        oid,cx,cy,r,name=pages[label.split('.')[0]]
        theta=bearing(item)
        y0=158+j*h
        col=blue if j!=5 or rows!=hits else '#994112'
        d.line((40,y0,1500,y0),fill='#c3ccc7',width=2)
        file,=root.glob('*'+str(oid)+'.tif')
        with Image.open(file) as m:
            sz=206
            thumbnail=m.crop((cx-r,cy-r,cx+r,cy+r)).convert('RGB').resize((sz,sz),Image.Resampling.LANCZOS)
            out.paste(thumbnail,(44,y0+17))
            x2=44+sz//2+round((x-cx)*sz/(2*r))
            y2=y0+17+sz//2+round((y-cy)*sz/(2*r))
            d.line((44+sz//2,y0+17+sz//2,x2,y2),fill=col,width=3)
            d.ellipse((x2-7,y2-7,x2+7,y2+7),fill=col,outline=paper,width=2)
            # Rigid reorientation. The first sign is centred 100 px from the left before enlargement.
            phi=radians(theta + (24 if item==inner else 0))
            a,b=cos(phi),sin(phi)
            tile=m.transform((508,120),Image.Transform.AFFINE,(a,-b,x-100*a+70*b,b,a,y-100*b-70*a),
                             resample=Image.Resampling.BICUBIC)
            tile=tile.resize((914,216),Image.Resampling.LANCZOS)
            out.paste(tile,(575,y0+13))
            d.polygon([(745,y0+8),(765,y0+8),(755,y0+23)],fill=col)
            d.polygon([(745,y0+234),(765,y0+234),(755,y0+219)],fill=col)
        d.text((284,y0+28),name,font=font(30,True),fill=ink)
        d.text((285,y0+79),label+'   /   '+str(i),font=font(23),fill=blue)
        d.text((285,y0+121),words[j],font=font(24,True),fill=ink)
        d.text((285,y0+164),str(round(theta))+'°',font=font(27,True),fill=col)
    d.text((44,out.height-64),'Beinecke MS 408   /   Yale University Library     •     Overview upright. Details rotated and enlarged. No contrast adjustment.',fill=ink,font=font(21))
    out.save(filename,quality=94,subsampling=0)
if __name__=='__main__':
    zl=run(Path(sys.argv[1]))
    if len(sys.argv)>2:
        root=Path(sys.argv[2])
        plate(root,'sector.jpg',hits,'Where the outer rings repeat oteos',
          'Five opening loops cluster near ten o’clock. The last row shows the other occurrence on Libra.',
          ['oteos.aiin','oteos','oteos','oteos.alar','oteos.alar','oteos.alal'])
        rows=[x for pair in controls.values() for x in pair]+[inner]
        plate(root,'controls.jpg',rows,'How the comparison groups move',
          'Each pair shows two outer rings with only one copy each. The last row shows oteos.aiin on an inner ring.',
          [tokens(zl[k])[i-1] for k,i,x,y in rows[:-1]]+['oteos.aiin'])
