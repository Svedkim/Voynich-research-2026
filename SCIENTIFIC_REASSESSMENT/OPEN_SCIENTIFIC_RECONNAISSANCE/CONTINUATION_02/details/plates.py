"""Run python plates.py TIFF_DIR PACK from this directory. Coordinates are left/top in original TIFF. Equal scale within each plate."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import sys,csv,re
import numpy as np
folder=Path(sys.argv[1])
def source(i):return Image.open(folder/f'1006{i:03}.tif')
def plate(name,rows,n,w,h,scale=1):
    wide=w*scale+24
    high=h*scale+53
    canvas=Image.new('RGB',(wide*n,high*((len(rows)+n-1)//n)),'#f8f7ef')
    d=ImageDraw.Draw(canvas)
    for j,(label,i,x,y) in enumerate(rows):
        u,v=(j%n)*wide+12,(j//n)*high
        d.text((u,v+10),label,fill='#153842',font=ImageFont.truetype('DejaVuSans.ttf',19))
        p=source(i).crop((x,y,x+w,y+h))
        if scale!=1:p=p.resize((w*scale,h*scale),Image.Resampling.LANCZOS)
        canvas.paste(p,(u,v+39))
    canvas.save(name+'.jpg',quality=94,subsampling=0)
r=[('f18r.11     chor.g',108,1010,1134),('f20v.11     chory',113,1260,1385),
   ('f21r.4       tolchory',114,1650,970),('f23r.11     dalory',118,459,1083),
   ('f19r.5       daiin.@243;',110,880,747),('f20r.5       shosaiin.@243;',112,1698,904),
   ('f20v.4      sho.or.aiin',113,822,849),('f20v.8      daiin.d.s',113,1630,1200),
   ('f20v.9      qoty.d@244;',113,1675,1274),('f18r.3      ytcharg',108,1958,582)]
plate('tails',r,2,315,124,2)
c=[('f75v.14     sheckhy.qokedy.qokedy',209,625,759),('f75v.46',209,836,2426),
   ('f77r.11     qoteedy.qokaiin.shedy',212,427,660),('f77r.14',212,1038,843),
   ('f77v.16     shedy.qokedy.qokain',213,1290,1408),('f77v.38',213,997,2762),
   ('f80r.19     qokal.chcthy.qokain',218,1280,898),('f80r.30',218,616,1495)]
plate('triples',c,1,732,107)
blocks=Path(sys.argv[2]).read_text().split('===== BEGIN SOURCE: ')[1:6]
with open('passages.tsv','w') as out:
    t=csv.writer(out,delimiter='\t')
    t.writerow(['line','TIFF','x','y']+[b.split()[0] for b in blocks])
    for label,i,x,y in r+c:
        k=label.split()[0]
        t.writerow([k,1006000+i,x,y]+[re.search('^<'+re.escape(k)+',.P0>[ \t]+(.+)',b,re.M)[1] for b in blocks])
plate('units',[('f23r    Left component',118,320,2800),('f23r    Right component',118,1275,2800),
               ('f102r2    213 and the edge of the parchment',251,6800,2790)],1,1180,570)
a=np.asarray(source(251).convert('L'))
for y in (2960,3000,3050,3100,3150):
    print('y, right edge, span from x 6850',y,edge:=int(np.where(a[y,:]>90)[0][-1]),edge-6850)
# Empty columns between q and o, measured across the baseline zone only.
a=np.asarray(source(218).convert('L'))
for name,x,y,u,v in [('f80r.19',1670,935,1712,961),('f80r.30',1030,1538,1070,1562)]:
    for cut in (115,125,135):
        pix=(a[y:v,x:u]<cut).any(0)
        spans=[(x+m.start(),x+m.end()-1,len(m[0])) for m in re.finditer('0+', ''.join('1' if v else '0' for v in pix))]
        print(name,cut,'empty column runs',spans)
plate('touch',[
 ('f75v.14     RF  @152;     GC  7',209,855,707),
 ('f75v.46     RF  d            GC  8',209,1030,2362),
 ('f77v.16     RF  d            GC  8',213,1440,1360),
 ('f77v.38     RF  @152;     GC  7',213,1190,2706)],2,327,204,2)
from scipy.ndimage import label as cc
for i,(x,y,u,v),p,q in [(209,(1000,763,1104,851),(1062,780),(1033,808)),(213,(1340,2780,1440,2870),(1385,2826),(1359,2855))]:
    gray=np.asarray(source(i).crop((x,y,u,v)).convert('L'))
    for cut in range(65,211):
        a,_=cc(gray<cut,structure=np.ones((3,3)))
        k=a[p[1]-y,p[0]-x]
        if k and k==a[q[1]-y,q[0]-x]:
            print(i,p,q,'first connected at grayscale <',cut)
            break
plate('controls',[
 ('f75v.13     Right of the drawing    |    tedy   otedy   tedy',209,1752,699),
 ('f77v.38     Later on the same line    |    dolcheedy   rolchedy   qokedy',213,1660,2730),
 ('f84r.22     qokedy   qokeedy   qokeedy   chedy',226,1015,1315),
 ('f108r.48    qokedy   qokeedy   qokeedy   lchdy',264,1470,2930),
 ('f108v.52    cheol   qokeedy   qokeedy   chedy',265,768,3077)
],1,860,158)
from collections import defaultdict
rows=defaultdict(list)
for k,s in re.findall(r'^<(f[^,\n]+),.P0>[ \t]+(.+)',blocks[1],re.M):
    for part in re.sub(r'<!.*?>|<%>|<\$>','',s).split('<->'):
        w=part.split('.')
        for a,b,c in zip(w,w[1:],w[2:]):
            if re.search('[,?<>\\[\\]]',a+b+c): continue
            if 'd' in b or '@152;' in b:rows[a,b.replace('@152;','d'),c].append((k,b))
with open('variants.tsv','w') as out:
    t=csv.writer(out,delimiter='\t')
    t.writerow(['RF_left','comparison_only','RF_right','locations_and_RF_center'])
    for key,v in rows.items():
        if len({m for k,m in v})>1:t.writerow([*key,' '.join(k+'='+m for k,m in v)])
with open('later.tsv','w') as out:
    t=csv.writer(out,delimiter='\t')
    t.writerow(['line']+[b.split()[0] for b in blocks])
    for k in ['f75v.13','f77v.39','f84r.22','f108r.48','f108v.52']:
        t.writerow([k]+[re.search('^<'+re.escape(k)+',.P0>[ \t]+(.+)',b,re.M)[1] for b in blocks])
