"""Small comparison of r-o on f101v. Run with Python 3.10+, Pillow and DejaVu Sans."""
import hashlib
import math
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw, ImageFont

# Identifier, line, Yale image, text, left x range (r), right x range (o), body band, top of full r.
# Ranges are half open. On connected edges, include the junction with the preceding o.
sites = [
    ('A',19,250,'cheopor.or', (932,969), (991,1024), (2265,2300),2222),
    ('B',19,250,'or,ody', (1026,1060), (1072,1107), (2263,2298),2222),
    ('C',19,251,'chor.or', (1058,1098), (1144,1186), (2394,2433),2349),
    ('D',19,251,'choror', (1330,1364), (1365,1396), (2394,2430),2349),
    ('E',19,251,'orolodain', (2567,2594), (2594,2619), (2371,2403),2340),
    ('F',20,250,'or.o', (729,770), (780,816), (2335,2371),2313),
    ('G',20,250,'or.odam', (858,894), (924,954), (2324,2358),2317),
    ('H',21,250,'ycheor.o', (630,661), (699,736), (2390,2422),2366),
    ('I',22,250,'or.ol', (1149,1180), (1215,1248), (2464,2499),2438),
    ('J',23,251,'cheor.okeey', (2326,2359), (2393,2428), (2689,2719),2661),
    ('K',26,250,'cheor.okeo', (2066,2099), (2141,2174), (2714,2748),2691),
]

def ink(im, xr, yr, cutoff):
    return {(x,y) for x in range(*xr) for y in range(*yr) if im.getpixel((x,y)) < cutoff}

def groups(p, size=6):
    # Ignore isolated dark specks. Keep every eight-connected component of at least size pixels.
    p=set(p)
    while p:
        q=[p.pop()]
        for x,y in q:
            for a in range(x-1,x+2):
                for b in range(y-1,y+2):
                    if (a,b) in p:
                        p.remove((a,b))
                        q.append((a,b))
        if len(q) >= size:
            yield q

def clean(p):
    return set().union(*groups(p))

def metrics(a,b):
    d, l, r = min(((x1-x2)**2+(y1-y2)**2,(x1,y1),(x2,y2)) for x1,y1 in a for x2,y2 in b)
    proj=min(x for x,y in b)-max(x for x,y in a)
    rows=min((x2-x1 for x1,y1 in a for x2,y2 in b if y1==y2),default=None)
    return (round(math.sqrt(d),1),proj,rows,l,r)

def span(points):
    u,v=zip(*points)
    return (max(u)-min(u)+1,max(v)-min(v)+1,min(u),min(v))

def move(points,dx,dy=0):
    return {(x+dx,y+dy) for x,y in points}

def replay(cutoff):
    print(f'\nPillow L < {cutoff}. Distances in native pixels. Sites A–K on f101v.')
    print('site  row  ZL            Yale      nearest   proj   same-y   tall-r   raw    nearest pair (x,y)')
    edges={}
    for code,row,n,text,rx,ox,yb,yr in sites:
        m=grays[n]
        a,b=ink(m,rx,yb,cutoff),ink(m,ox,yb,cutoff)
        r,o=clean(a),clean(b)
        tall=clean(ink(m,rx,(yr,yb[1]),cutoff))
        d,h,s,l,u=metrics(r,o)
        print(f'{code:4} {row:4}  {text:13} 1006{n}   {d:5.1f} {h:6} {s:8} {metrics(tall,o)[0]:8.1f} {metrics(a,b)[0]:6.1f}   {l} {u}')
        edges[code]=r,o
    print('nearest = minimum Euclidean distance in body boxes after removing specks (<6 pixels, 8-connected)')
    print('proj = difference of extreme x coordinates, same-y = least x difference at a shared y')
    print('tall-r = nearest with r box extended upward, raw = nearest before removing specks')
    m=grays[251]
    def field(x,y):
        return clean(ink(m,x,y,cutoff))
    y=(2394,2430)
    # Body geometry, including body contacts between the first and second glyph of each or.
    starts=[min(x for x,v in field(xr,y)) for xr in
            [(952,1026),(1026,1098),(1144,1210),(1220,1304),(1304,1364),(1364,1440)]]
    print('Left edges of ch,o,o then ch,o,o =',starts)
    print('ch to o, then o to o =',[(starts[i+1]-starts[i],starts[i+2]-starts[i+1]) for i in (0,3)])
    print('r heights at C and D =',[span(field(rx,(2353,2435)))[1] for rx in [(1058,1098),(1330,1364)]])
    print('Isolated o widths =',[span(field(xr,y))[0] for xr in [(1026,1058),(1365,1395)]])
    bridges=[]
    for xr,xo,xr_body in [((1026,1098),1041,1074),((1144,1210),1163,1192),
                           ((1304,1364),1317,1350),((1364,1440),1379,1411)]:
        bridges.append(any(min(x for x,v in z)<=xo and max(x for x,v in z)>=xr_body
                           for z in groups(ink(m,xr,y,cutoff))))
    print('Connected o to r in each of the four or bodies =',bridges)
    # Analytical translations of pixel sets only. No change to source photographs.
    between=metrics(field((1144,1210),(2394,2433)),field((1220,1304),(2394,2433)))
    ac,bc=edges['C']
    ad,bd=edges['D']
    print('Between copies, nearest/proj/same-y, then pixel pair =',between)
    print('Move or.chor left 30. Three nearest distances =',metrics(ac,move(bc,-30))[0],between[0],metrics(move(ad,-30),bd)[0])
    mid=move(field((1140,1365),(2353,2436)),-30)
    def clearance(yband):
        obstacle=field((1080,1395),yband)
        return round(math.sqrt(min((x-u)**2+(v-w)**2 for x,v in mid for u,w in obstacle)),1)
    print('Clearance above and below moved block in checked boxes =',clearance((2280,2353)),clearance((2436,2489)))
    root=field((1550,1670),(2352,2445))
    tail=field((1501,1549),(2360,2455))
    print('Move final or.sy right. New D distance at +24 and +60 =',*[metrics(ad,move(bd,i))[0] for i in (24,60)])
    for dy in (0,-5,5):
        overlap=[len(root & move(tail,i,dy)) for i in range(61)]
        print(f'y offset {dy:+d}, first dx with y/root overlap =',next(i for i,c in enumerate(overlap) if c),
              ', shared pixels at +60 =',overlap[60])
    return edges

def witnesses(pack):
    print('\nNative pack rows with literal ZL r[.,]?o in f101v P0. Numbering starts at 1.')
    focus={}
    for i,line in enumerate(pack.splitlines(),1):
        if line.startswith('===== BEGIN SOURCE: '):
            source=line.split()[3]
        if not re.match(r'^<f101v\.\d+,[^>]*P0>',line):
            continue
        row=int(line.split('.')[1].split(',')[0])
        if source=='ZL3b-n.txt':
            hits=re.findall(r'r[.,]?o',line.split('>',1)[1])
            if hits:
                focus[row]=hits
        if row in focus:
            print(i,source,line)
    print('\nZL hits by row',focus)
    assert list(focus.values())==[['r.o','r,o','r.o','ro','ro'],['r.o','r.o'],['r.o'],['r.o'],['r.o'],['r.o']]

def label(d,x,y,s,size=24,colour='#183344',bold=False,anchor='lt'):
    font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),s,font=font,fill=colour,anchor=anchor)

def crop(dest,n,box,x,y,scale):
    im=photos[n].crop(box).convert('RGB')
    dest.paste(im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS),(x,y))

def figures(edges,out):
    teal='#006561'
    red='#A03712'
    page='#FAFAF7'
    # Photograph and one clearly identified synthetic threshold diagram.
    im=Image.new('RGB',(1450,1219),page)
    d=ImageDraw.Draw(im)
    label(d,35,28,'f101v.19   /   How much room was there before the root?',37,bold=True)
    label(d,35,89,'Yale 1006251   ·   Writing across the drawing, from the fold side toward the right',24)
    crop(im,251,(480,2100,2780,2620),35,128,0.6)
    d.rectangle((35+(940-480)*0.6,128+230*0.6,35+(1630-480)*0.6,128+360*0.6),outline=teal,width=3)
    label(d,35,471,'Photograph   /   chor.or.choror.sy',27,teal,True)
    crop(im,251,(940,2330,1630,2460),35,518,2)
    for x,t in [(1117,'66.3'),(1218,'37.1'),(1364,'7.8')]:
        tx=35+2*(x-940)
        d.line((tx,732,tx,778),fill=teal,width=3)
        label(d,tx,791,t+' px',23,teal,True,'mt')
    label(d,35,849,'Geometric check only   /   Teal marks moved 30 pixels left, both ends held fixed',26,teal,True)
    # Keep all original dark pixels except the marked block. That block moves as a unit.
    b=Image.new('RGB',(690,130),'#F5EFE3')
    g=grays[251]
    main=clean(ink(g,(940,1630),(2330,2460),125))
    mid={(x,y) for x,y in main if 1140<=x<1365 and 2353<=y<2436}
    for pts,colour in [(main-mid,'#59463C'),(move(mid,-30),teal)]:
        for x,y in pts:
            b.putpixel((x-940,y-2330),tuple(bytes.fromhex(colour[1:])))
    im.paste(b.resize((1380,260),Image.Resampling.NEAREST),(35,891))
    for x,t in [(1102,'36.5'),(1188,'37.1'),(1349,'36.3')]:
        tx=35+2*(x-940)
        d.line((tx,1105,tx,1151),fill=teal,width=3)
        label(d,tx,1164,t+' px',23,teal,True,'mt')
    im.save(out/'layout.jpg',quality=96,subsampling=0)
    # All local comparison boxes are shown at one magnification with an edge marker below.
    im=Image.new('RGB',(1410,1290),page)
    d=ImageDraw.Draw(im)
    label(d,30,26,'f101v   /   Eleven r–o sites in the text below the plants',34,bold=True)
    label(d,30,81,'Literal ZL readings   ·   Each crop spans 214 × 100 source pixels   ·   Nearest body distances',23)
    for j,(code,row,n,text,rx,ox,yb,yr) in enumerate(sites):
        x=30+455*(j%3)
        y=134+282*(j//3)
        a,b=edges[code]
        val,_,_,l,r=metrics(a,b)
        center=(l[0]+r[0])//2
        colour=red if code in 'CD' else teal
        label(d,x,y,f'{code}   .{row}   {text}',23,colour,True)
        label(d,x+428,y,f'{val:.1f} px',22,colour,True,'rt')
        crop(im,n,(center-107,yb[1]-85,center+107,yb[1]+15),x,y+38,2)
        d.polygon([(x+214,y+229),(x+205,y+249),(x+223,y+249)],fill=colour)
    label(d,944,1034,'Beinecke Library, MS 408',23,bold=True)
    label(d,944,1079,'Yale 1006250 and 1006251',21)
    label(d,944,1133,'The markers sit below the',22)
    label(d,944,1166,'compared edges. G has a',22)
    label(d,944,1199,'disputed sign before the gap.',22)
    im.save(out/'comparisons.jpg',quality=96,subsampling=0)

def check(path,sha):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha, path
    print(sha)
    return path

if __name__=='__main__':
    tiff=Path(sys.argv[1])
    pack=Path(sys.argv[2])
    out=Path(sys.argv[3]) if len(sys.argv)>3 else Path.cwd()
    out.mkdir(parents=True,exist_ok=True)
    hashes={250:'e888eac1492a118bfa096f4d4449cba5f4f9f1928192629a58b030a00b022e86',
            251:'da5cddbda9eb2c0b5356ad1ffb1bec1aaeb58f0397da7f56a6166af668409df5'}
    print('Verified inputs')
    photos={n:Image.open(check(next(tiff.glob(f'*1006{n}.tif')),h)) for n,h in hashes.items()}
    grays={n:im.convert('L') for n,im in photos.items()}
    check(pack,'8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')
    for k in (125,120,135):
        result=replay(k)
        if k==125:
            figures(result,out)
    witnesses(pack.read_text(encoding='utf-8'))
